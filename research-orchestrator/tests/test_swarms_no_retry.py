import asyncio

import httpx
import pytest

from orchestrator.providers import swarms_cloud
from orchestrator.providers.base import AgentSpec, ProviderRequest


def _req():
    return ProviderRequest(
        swarm_name="t", stage="s", domain="d", swarm_type="SequentialWorkflow", task="x", max_loops=1,
        agents=[AgentSpec(agent_name="a", system_prompt="p", model_name="m", max_loops=1, role_tier="cheap")],
    )


def _provider(handler, timeout=0.2):
    p = swarms_cloud.SwarmsCloudProvider(api_key="k", timeout=timeout)
    real = httpx.AsyncClient
    swarms_cloud.httpx.AsyncClient = lambda **kw: real(transport=httpx.MockTransport(handler), **kw)
    return p, lambda: setattr(swarms_cloud.httpx, "AsyncClient", real)


def test_timeout_is_not_retried():
    calls = []

    async def slow(request):
        calls.append(1)
        await asyncio.sleep(1)
        return httpx.Response(200, json={})

    p, restore = _provider(slow)
    try:
        with pytest.raises(Exception):
            asyncio.run(p.submit_task(_req()))
    finally:
        restore()
    assert len(calls) == 1


def test_5xx_is_not_retried():
    calls = []

    def err(request):
        calls.append(1)
        return httpx.Response(500)

    p, restore = _provider(err)
    try:
        with pytest.raises(httpx.HTTPStatusError):
            asyncio.run(p.submit_task(_req()))
    finally:
        restore()
    assert len(calls) == 1


def test_upstream_error_in_200_body_raises():
    def ok_but_error(request):
        return httpx.Response(200, json={
            "status": "success", "job_id": "j",
            "output": [{"role": "a", "content": "Error: Agent 'a': model 'm' failed: litellm.RateLimitError: no credits remaining"}],
            "usage": {"total_tokens": 0, "total_cost": 0.01},
        })

    p, restore = _provider(ok_but_error, timeout=5)
    try:
        with pytest.raises(swarms_cloud.SwarmsRunError):
            asyncio.run(p.submit_task(_req()))
    finally:
        restore()


def test_normal_output_still_completes():
    def good(request):
        return httpx.Response(200, json={
            "status": "success", "job_id": "j", "output": [{"role": "a", "content": "{\"ok\": true}"}],
            "usage": {"total_tokens": 5, "total_cost": 0.01},
        })

    p, restore = _provider(good, timeout=5)
    try:
        resp = asyncio.run(p.submit_task(_req()))
    finally:
        restore()
    assert resp.status == "completed" and resp.cost_usd == 0.01
