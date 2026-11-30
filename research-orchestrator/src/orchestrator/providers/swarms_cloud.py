"""Swarms Cloud REST API adapter (https://api.swarms.world)."""

from __future__ import annotations

from typing import Any
from uuid import uuid4

import asyncio
import dataclasses
import json

import httpx

from orchestrator.providers.base import (
    AgentResult,
    ProviderCapabilities,
    ProviderRequest,
    ProviderResponse,
    ResearchProvider,
    with_exponential_backoff,
)



_COMPACT_SUFFIX = (
    "\n\nOUTPUT LIMIT: respond with ONE compact JSON object, no markdown fences, no commentary. "
    "Prefer a few high-quality items (at most 3 per list) and terse strings so the whole reply fits "
    "in well under 1000 tokens."
)


class SwarmsRunError(RuntimeError):
    """The swarm call returned HTTP 200 but produced no usable agent output."""

    def __init__(self, message: str, cost_usd: float = 0.0) -> None:
        super().__init__(message)
        self.cost_usd = cost_usd


_ERROR_MARKERS = ("litellm.", "RateLimitError", "no credits remaining", "AuthenticationError")


def _is_upstream_error(text: str) -> bool:
    t = (text or "").strip()
    return not t or (t.startswith("Error:") and any(m in t for m in _ERROR_MARKERS + ("failed:",))) or any(
        m in t[:400] for m in _ERROR_MARKERS
    )



async def _collect_stream(resp: httpx.Response) -> dict[str, Any]:
    """Fold a Swarms SSE stream into the same dict shape as the non-streamed response."""
    event = ""
    job_id = None
    status = "success"
    texts: dict[str, list[str]] = {}
    order: list[str] = []
    usage: dict[str, Any] = {}
    error: str | None = None
    async for line in resp.aiter_lines():
        if line.startswith("event:"):
            event = line[6:].strip()
            continue
        if not line.startswith("data:"):
            continue
        try:
            data = json.loads(line[5:].strip())
        except ValueError:
            continue
        if event == "metadata":
            job_id = data.get("job_id")
        elif event == "chunk" and isinstance(data.get("output"), list):
            # ConcurrentWorkflow sends the finished outputs of all agents in one chunk.
            for item in data["output"]:
                if isinstance(item, dict):
                    agent = str(item.get("role", "agent"))
                    if agent not in texts:
                        texts[agent] = []
                        order.append(agent)
                    texts[agent].append(str(item.get("content", "")))
        elif event == "chunk":
            agent = str(data.get("agent", "agent"))
            if agent not in texts:
                texts[agent] = []
                order.append(agent)
            texts[agent].append(str(data.get("content", "")))
        elif event == "usage":
            usage = data
        elif event == "end":
            status = str(data.get("status", "success"))
        elif event == "error":
            error = str(data.get("message") or data)[:500]
    if error:
        raise SwarmsRunError(f"Swarm stream error: {error}", cost_usd=float(usage.get("total_cost", 0.0) or 0.0))
    return {
        "job_id": job_id,
        "status": status,
        "output": [{"role": a, "content": "".join(texts[a])} for a in order],
        "usage": usage,
    }

class SwarmsCloudProvider(ResearchProvider):
    name = "swarms_cloud"

    def __init__(self, api_key: str, base_url: str = "https://api.swarms.world", timeout: float = 600.0) -> None:
        self.api_key = api_key
        self.base_url = base_url.rstrip("/")
        self.timeout = timeout
        self.latency_token_budget = 1800  # tokens per swarm that finish in <~25s on Haiku

    @property
    def capabilities(self) -> ProviderCapabilities:
        return ProviderCapabilities(
            supports_async_polling=False,
            supports_cancellation=False,
            supports_structured_outputs=True,
            supports_swarm_workflows=True,
        )

    def _headers(self) -> dict[str, str]:
        return {"x-api-key": self.api_key, "Content-Type": "application/json"}

    async def discover_models(self) -> list[dict[str, Any]]:
        async def _call() -> list[dict[str, Any]]:
            async with httpx.AsyncClient(timeout=self.timeout) as client:
                resp = await client.get(f"{self.base_url}/v1/models/available", headers=self._headers())
                resp.raise_for_status()
                data = resp.json()
                return data if isinstance(data, list) else data.get("models", data.get("data", []))

        return await with_exponential_backoff(_call, timeout_seconds=self.timeout)

    async def get_model_pricing(self, model_name: str) -> dict[str, Any]:
        async with httpx.AsyncClient(timeout=self.timeout) as client:
            resp = await client.get(
                f"{self.base_url}/v1/models/pricing",
                params={"model_name": model_name},
                headers=self._headers(),
            )
            resp.raise_for_status()
            return resp.json()

    async def submit_task(self, request: ProviderRequest) -> ProviderResponse:
        """Split multi-agent sequential swarms into one request per agent: the gateway cuts any
        request at ~30s, so agents' run times must not add up inside a single call."""
        if request.swarm_type != "SequentialWorkflow" or len(request.agents) < 2:
            return await self._submit_one(request)
        results: list[AgentResult] = []
        total_tokens, total_cost, run_ids = 0, 0.0, []
        previous = ""
        for ag in request.agents:
            task = request.task
            if previous:
                task += "\n\nOutput of the previous agent (build on it, do not repeat it):\n" + previous[:3500]
            sub = dataclasses.replace(request, task=task, agents=[ag])
            try:
                resp = await self._submit_one(sub)
            except SwarmsRunError:
                if results:  # keep what earlier agents produced
                    break
                raise
            results.extend(resp.agent_results)
            total_tokens += resp.total_tokens
            total_cost += resp.cost_usd
            run_ids.append(resp.provider_run_id)
            previous = resp.agent_results[0].raw_output if resp.agent_results else ""
        return ProviderResponse(
            provider=self.name,
            provider_run_id=",".join(run_ids),
            status="completed",
            agent_results=results,
            total_tokens=total_tokens,
            cost_usd=round(total_cost, 6),
            raw_metadata={"split_sequential": True, "job_ids": run_ids},
        )

    async def _submit_one(self, request: ProviderRequest) -> ProviderResponse:
        if not self.api_key:
            raise ValueError("SWARMS_API_KEY is required for SwarmsCloudProvider")

        # Swarms' gateway returns 503 for any request that runs past ~30s (streamed or not), and the
        # work may still be billed. Bound latency by capping output tokens per agent: Haiku emits
        # ~75 tok/s, other Claude models are slower, and sequential-style swarms add agents' times.
        n_agents = max(1, len(request.agents))
        serial = request.swarm_type != "ConcurrentWorkflow"
        base_budget = self.latency_token_budget // (n_agents if serial else 1)

        def _max_tokens(model: str) -> int:
            scale = 1.0 if "haiku" in model else 0.55
            return max(200, int(base_budget * scale))

        payload = {
            "name": request.swarm_name,
            "swarm_type": request.swarm_type,
            "task": request.task + _COMPACT_SUFFIX,
            "max_loops": request.max_loops,
            "stream": True,  # keeps the connection alive; non-streamed calls >~30s return 503
            "agents": [
                {
                    "agent_name": ag.agent_name,
                    "system_prompt": ag.system_prompt,
                    "model_name": ag.model_name,
                    "max_loops": ag.max_loops,
                    "max_tokens": _max_tokens(ag.model_name),
                }
                for ag in request.agents
            ],
        }

        async def _call() -> dict[str, Any]:
            async with httpx.AsyncClient(timeout=self.timeout) as client:
                async with client.stream(
                    "POST",
                    f"{self.base_url}/v1/swarm/completions",
                    headers=self._headers(),
                    json=payload,
                ) as resp:
                    if resp.status_code >= 400:
                        await resp.aread()
                        resp.raise_for_status()
                    return await _collect_stream(resp)

        # Paid POST: never retry on timeout or 5xx. The server may still be processing (and
        # billing) the abandoned request, so a retry can double-charge for discarded output.
        # Only HTTP 429 (rejected before processing) is retried, a bounded number of times.
        data = None
        for attempt in range(3):
            try:
                data = await asyncio.wait_for(_call(), timeout=self.timeout)
                break
            except httpx.HTTPStatusError as exc:
                # Only 429 (documented rate limit; honor Retry-After). Swarms docs warn that a 5xx
                # "is not proof of non-execution", so 5xx and timeouts are never retried.
                if exc.response.status_code == 429 and attempt < 2:
                    await asyncio.sleep(min(float(exc.response.headers.get("retry-after", 10 * (attempt + 1))), 60))
                    continue
                raise
        assert data is not None
        run_id = str(data.get("job_id") or data.get("id") or f"swarms_{uuid4().hex[:10]}")
        outputs = data.get("output") or data.get("outputs") or []
        usage = data.get("usage") or {}
        total_tokens = int(usage.get("total_tokens", 0))
        billing = usage.get("billing_info") or {}
        raw_cost = usage.get("total_cost", billing.get("total_cost", usage.get("cost_usd", data.get("cost"))))
        if raw_cost is None:
            # Never treat missing billing as zero: assume a conservative per-agent fee.
            raw_cost = 0.05 * max(1, len(request.agents))
        cost_usd = float(raw_cost)

        if str(data.get("status", "success")).lower() not in {"success", "completed"}:
            raise SwarmsRunError(f"Swarm status {data.get('status')!r}", cost_usd=cost_usd)
        texts = [
            (it.get("content", "") if isinstance(it, dict) else str(it))
            for it in (outputs if isinstance(outputs, list) else [outputs])
        ]
        bad = [t for t in texts if _is_upstream_error(t)]
        if bad and len(bad) == len(texts):
            # The API returns HTTP 200 with the upstream error text as the "output".
            raise SwarmsRunError(f"Upstream model error: {str(bad[0])[:300]}", cost_usd=cost_usd)

        agent_results: list[AgentResult] = []
        if isinstance(outputs, list):
            for idx, item in enumerate(outputs):
                ag = request.agents[min(idx, len(request.agents) - 1)]
                content = item.get("content", item) if isinstance(item, dict) else str(item)
                agent_results.append(
                    AgentResult(
                        agent_name=ag.agent_name,
                        model_name=ag.model_name,
                        role_tier=ag.role_tier,
                        raw_output=content if isinstance(content, str) else str(content),
                    )
                )
        else:
            ag = request.agents[0]
            agent_results.append(
                AgentResult(
                    agent_name=ag.agent_name,
                    model_name=ag.model_name,
                    role_tier=ag.role_tier,
                    raw_output=str(outputs),
                    prompt_tokens=int(usage.get("prompt_tokens", usage.get("input_tokens", 0))),
                    completion_tokens=int(usage.get("completion_tokens", usage.get("output_tokens", 0))),
                    cost_usd=cost_usd,
                )
            )

        # Swarms bills per swarm, not per agent: split the real cost so the budget ledger is exact.
        if agent_results:
            share = round(cost_usd / len(agent_results), 6)
            for ar in agent_results:
                if not ar.cost_usd:
                    ar.cost_usd = share

        return ProviderResponse(
            provider=self.name,
            provider_run_id=run_id,
            status="completed",
            agent_results=agent_results,
            total_tokens=total_tokens,
            cost_usd=cost_usd,
            raw_metadata=data,
        )

    async def get_status(self, provider_run_id: str) -> str:
        return "completed"

    async def get_result(self, provider_run_id: str) -> ProviderResponse:
        raise NotImplementedError("SwarmsCloud /v1/swarm/completions returns synchronously.")

    async def cancel(self, provider_run_id: str) -> bool:
        return False
