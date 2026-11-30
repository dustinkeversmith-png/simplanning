"""Unified provider interface, capabilities, and retry/backoff helper."""

from __future__ import annotations

import asyncio
from abc import ABC, abstractmethod
from dataclasses import dataclass, field
from typing import Any


@dataclass(frozen=True)
class ProviderCapabilities:
    supports_async_polling: bool = False
    supports_cancellation: bool = False
    supports_structured_outputs: bool = True
    supports_swarm_workflows: bool = False


@dataclass
class AgentSpec:
    agent_name: str
    system_prompt: str
    model_name: str
    role_tier: str = "medium"
    max_loops: int = 1


@dataclass
class ProviderRequest:
    swarm_name: str
    swarm_type: str
    task: str
    stage: str
    domain: str
    agents: list[AgentSpec]
    context: dict[str, Any] = field(default_factory=dict)
    max_loops: int = 1


@dataclass
class AgentResult:
    agent_name: str
    model_name: str
    role_tier: str
    raw_output: str
    prompt_tokens: int = 0
    completion_tokens: int = 0
    cost_usd: float = 0.0


@dataclass
class ProviderResponse:
    provider: str
    provider_run_id: str
    status: str  # completed | running | failed | cancelled
    agent_results: list[AgentResult] = field(default_factory=list)
    total_tokens: int = 0
    cost_usd: float = 0.0
    raw_metadata: dict[str, Any] = field(default_factory=dict)


class ResearchProvider(ABC):
    name: str

    @property
    @abstractmethod
    def capabilities(self) -> ProviderCapabilities:
        """Return documented provider capabilities."""

    @abstractmethod
    async def submit_task(self, request: ProviderRequest) -> ProviderResponse:
        """Submit a swarm or agent task."""

    @abstractmethod
    async def get_status(self, provider_run_id: str) -> str:
        """Retrieve execution status when supported."""

    @abstractmethod
    async def get_result(self, provider_run_id: str) -> ProviderResponse:
        """Retrieve completed execution result."""

    @abstractmethod
    async def cancel(self, provider_run_id: str) -> bool:
        """Cancel an active execution when supported."""

    @abstractmethod
    async def discover_models(self) -> list[dict[str, Any]]:
        """Discover available models and pricing/capabilities."""


async def with_exponential_backoff(
    coro_factory: Any,
    max_retries: int = 3,
    base_delay: float = 0.5,
    timeout_seconds: float = 90.0,
) -> Any:
    """Execute an async call with timeout and exponential backoff."""
    last_exc: Exception | None = None
    for attempt in range(max_retries):
        try:
            return await asyncio.wait_for(coro_factory(), timeout=timeout_seconds)
        except Exception as exc:  # noqa: BLE001
            last_exc = exc
            if attempt + 1 < max_retries:
                await asyncio.sleep(base_delay * (2**attempt))
    assert last_exc is not None
    raise last_exc
