"""OpenRouter REST API adapter (https://openrouter.ai/api/v1)."""

from __future__ import annotations

from typing import Any
from uuid import uuid4

import httpx

from orchestrator.providers.base import (
    AgentResult,
    ProviderCapabilities,
    ProviderRequest,
    ProviderResponse,
    ResearchProvider,
    with_exponential_backoff,
)


class OpenRouterProvider(ResearchProvider):
    name = "openrouter"

    def __init__(self, api_key: str, base_url: str = "https://openrouter.ai/api/v1", timeout: float = 90.0) -> None:
        self.api_key = api_key
        self.base_url = base_url.rstrip("/")
        self.timeout = timeout

    @property
    def capabilities(self) -> ProviderCapabilities:
        return ProviderCapabilities(
            supports_async_polling=False,
            supports_cancellation=False,
            supports_structured_outputs=True,
            supports_swarm_workflows=False,
        )

    def _headers(self) -> dict[str, str]:
        return {"Authorization": f"Bearer {self.api_key}", "Content-Type": "application/json"}

    async def discover_models(self) -> list[dict[str, Any]]:
        async def _call() -> list[dict[str, Any]]:
            async with httpx.AsyncClient(timeout=self.timeout) as client:
                resp = await client.get(f"{self.base_url}/models", headers=self._headers())
                resp.raise_for_status()
                return resp.json().get("data", [])

        return await with_exponential_backoff(_call, timeout_seconds=self.timeout)

    async def submit_task(self, request: ProviderRequest) -> ProviderResponse:
        if not self.api_key:
            raise ValueError("OPENROUTER_API_KEY is required for OpenRouterProvider")

        agent_results: list[AgentResult] = []
        total_tokens = 0
        total_cost = 0.0

        for ag in request.agents:
            payload = {
                "model": ag.model_name,
                "messages": [
                    {"role": "system", "content": ag.system_prompt},
                    {"role": "user", "content": request.task},
                ],
                "response_format": {"type": "json_object"},
            }

            async def _call(body: dict[str, Any] = payload) -> dict[str, Any]:
                async with httpx.AsyncClient(timeout=self.timeout) as client:
                    resp = await client.post(
                        f"{self.base_url}/chat/completions",
                        headers=self._headers(),
                        json=body,
                    )
                    resp.raise_for_status()
                    return resp.json()

            data = await with_exponential_backoff(_call, timeout_seconds=self.timeout)
            content = data["choices"][0]["message"]["content"]
            usage = data.get("usage", {})
            pt = int(usage.get("prompt_tokens", 0))
            ct = int(usage.get("completion_tokens", 0))
            cost = float(usage.get("cost", 0.0) or 0.0)
            total_tokens += pt + ct
            total_cost += cost
            agent_results.append(
                AgentResult(
                    agent_name=ag.agent_name,
                    model_name=ag.model_name,
                    role_tier=ag.role_tier,
                    raw_output=content,
                    prompt_tokens=pt,
                    completion_tokens=ct,
                    cost_usd=cost,
                )
            )

        return ProviderResponse(
            provider=self.name,
            provider_run_id=f"or_{uuid4().hex[:10]}",
            status="completed",
            agent_results=agent_results,
            total_tokens=total_tokens,
            cost_usd=total_cost,
        )

    async def get_status(self, provider_run_id: str) -> str:
        return "completed"

    async def get_result(self, provider_run_id: str) -> ProviderResponse:
        raise NotImplementedError("OpenRouter chat completions are synchronous.")

    async def cancel(self, provider_run_id: str) -> bool:
        return False
