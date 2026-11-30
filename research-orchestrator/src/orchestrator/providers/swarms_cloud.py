"""Swarms Cloud REST API adapter (https://api.swarms.world)."""

from __future__ import annotations

from typing import Any
from uuid import uuid4

import asyncio

import httpx

from orchestrator.providers.base import (
    AgentResult,
    ProviderCapabilities,
    ProviderRequest,
    ProviderResponse,
    ResearchProvider,
    with_exponential_backoff,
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


class SwarmsCloudProvider(ResearchProvider):
    name = "swarms_cloud"

    def __init__(self, api_key: str, base_url: str = "https://api.swarms.world", timeout: float = 300.0) -> None:
        self.api_key = api_key
        self.base_url = base_url.rstrip("/")
        self.timeout = timeout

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
        if not self.api_key:
            raise ValueError("SWARMS_API_KEY is required for SwarmsCloudProvider")

        payload = {
            "name": request.swarm_name,
            "swarm_type": request.swarm_type,
            "task": request.task,
            "max_loops": request.max_loops,
            "agents": [
                {
                    "agent_name": ag.agent_name,
                    "system_prompt": ag.system_prompt,
                    "model_name": ag.model_name,
                    "max_loops": ag.max_loops,
                }
                for ag in request.agents
            ],
        }

        async def _call() -> dict[str, Any]:
            async with httpx.AsyncClient(timeout=self.timeout) as client:
                resp = await client.post(
                    f"{self.base_url}/v1/swarm/completions",
                    headers=self._headers(),
                    json=payload,
                )
                resp.raise_for_status()
                return resp.json()

        # Paid POST: never retry on timeout or 5xx. The server may still be processing (and
        # billing) the abandoned request, so a retry can double-charge for discarded output.
        # Only HTTP 429 (rejected before processing) is retried, a bounded number of times.
        data = None
        for attempt in range(3):
            try:
                data = await asyncio.wait_for(_call(), timeout=self.timeout)
                break
            except httpx.HTTPStatusError as exc:
                # 429 and 503 are rejected before processing, so retrying cannot double-bill.
                if exc.response.status_code in (429, 503) and attempt < 2:
                    await asyncio.sleep(min(float(exc.response.headers.get("retry-after", 10 * (attempt + 1))), 30))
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
