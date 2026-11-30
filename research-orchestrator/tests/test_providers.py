"""Tests for MockProvider, SwarmsCloudProvider, and OpenRouterProvider (mocked HTTP)."""

import asyncio
import httpx
import pytest

from orchestrator.providers.base import AgentSpec, ProviderRequest
from orchestrator.providers.mock_provider import MockProvider
from orchestrator.providers.openrouter import OpenRouterProvider
from orchestrator.providers.swarms_cloud import SwarmsCloudProvider


def test_mock_provider_returns_valid_envelope() -> None:
    provider = MockProvider()
    req = ProviderRequest(
        swarm_name="parallel_research_discovery",
        swarm_type="ConcurrentWorkflow",
        task="Test crystal synthesizability",
        stage="discovery",
        domain="materials_science",
        agents=[AgentSpec("SourceDiscovery", "prompt", "mock/cheap-fast", "cheap_fast")],
    )
    resp = asyncio.run(provider.submit_task(req))
    assert resp.status == "completed"
    assert len(resp.agent_results) == 1
    assert "OpenAlex" in resp.agent_results[0].raw_output


class _StreamCtx:
    def __init__(self, sse, url):
        self.resp = httpx.Response(200, text=sse, request=httpx.Request("POST", url))

    async def __aenter__(self):
        return self.resp

    async def __aexit__(self, *args):
        return False


def test_swarms_cloud_adapter_request_format(monkeypatch: pytest.MonkeyPatch) -> None:
    captured: dict = {}

    class DummyClient:
        def __init__(self, *args, **kwargs):
            pass

        async def __aenter__(self):
            return self

        async def __aexit__(self, *args):
            return False

        def stream(self, method, url, headers=None, json=None):
            captured["url"] = url
            captured["headers"] = headers
            captured["json"] = json
            sse = (
                'event: metadata\ndata: {"job_id": "job_123"}\n\n'
                'event: chunk\ndata: {"agent": "DatasetDiscovery", "content": "{\\"agent_name\\":\\"A\\",\\"stage\\":\\"discovery\\"}"}\n\n'
                'event: usage\ndata: {"total_tokens": 50, "total_cost": 0.01}\n\n'
                'event: end\ndata: {"status": "success"}\n\n'
            )
            return _StreamCtx(sse, url)

    monkeypatch.setattr(httpx, "AsyncClient", DummyClient)
    provider = SwarmsCloudProvider(api_key="test_key")
    req = ProviderRequest(
        swarm_name="TestSwarm",
        swarm_type="ConcurrentWorkflow",
        task="Find datasets",
        stage="discovery",
        domain="materials_science",
        agents=[AgentSpec("DatasetDiscovery", "sys", "gpt-4o-mini", "cheap_fast")],
    )
    resp = asyncio.run(provider.submit_task(req))
    assert captured["url"] == "https://api.swarms.world/v1/swarm/completions"
    assert captured["headers"]["x-api-key"] == "test_key"
    assert resp.provider_run_id == "job_123"
    assert resp.total_tokens == 50


def test_openrouter_adapter_request_format(monkeypatch: pytest.MonkeyPatch) -> None:
    captured: dict = {}

    class DummyClient:
        def __init__(self, *args, **kwargs):
            pass

        async def __aenter__(self):
            return self

        async def __aexit__(self, *args):
            return False

        async def post(self, url, headers=None, json=None):
            captured["url"] = url
            captured["headers"] = headers
            captured["json"] = json
            return httpx.Response(
                200,
                json={"choices": [{"message": {"content": "{\"ok\":true}"}}], "usage": {"prompt_tokens": 10, "completion_tokens": 20}},
                request=httpx.Request("POST", url),
            )

    monkeypatch.setattr(httpx, "AsyncClient", DummyClient)
    provider = OpenRouterProvider(api_key="or_key")
    req = ProviderRequest(
        swarm_name="TestOR",
        swarm_type="SequentialWorkflow",
        task="Summarize",
        stage="discovery",
        domain="ai_safety",
        agents=[AgentSpec("SourceDiscovery", "sys", "openai/gpt-4o-mini", "cheap_fast")],
    )
    resp = asyncio.run(provider.submit_task(req))
    assert captured["url"] == "https://openrouter.ai/api/v1/chat/completions"
    assert captured["headers"]["Authorization"] == "Bearer or_key"
    assert resp.total_tokens == 30
