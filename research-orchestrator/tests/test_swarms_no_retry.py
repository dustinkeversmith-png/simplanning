import asyncio
import json

import httpx
import pytest

from orchestrator.providers import swarms_cloud
from orchestrator.providers.base import AgentSpec, ProviderRequest


def _sse(content, tokens):
    return (
        'event: metadata\ndata: {"job_id": "j"}\n\n'
        "event: chunk\ndata: " + json.dumps({"agent": "a", "content": content}) + "\n\n"
        "event: usage\ndata: " + json.dumps({"total_tokens": tokens, "total_cost": 0.01}) + "\n\n"
        'event: end\ndata: {"status": "success"}\n\n'
    )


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
        return httpx.Response(200, text=_sse("Error: Agent 'a': model 'm' failed: litellm.RateLimitError: no credits remaining", 0))

    p, restore = _provider(ok_but_error, timeout=5)
    try:
        with pytest.raises(swarms_cloud.SwarmsRunError):
            asyncio.run(p.submit_task(_req()))
    finally:
        restore()


def test_normal_output_still_completes():
    def good(request):
        return httpx.Response(200, text=_sse('{"ok": true}', 5))

    p, restore = _provider(good, timeout=5)
    try:
        resp = asyncio.run(p.submit_task(_req()))
    finally:
        restore()
    assert resp.status == "completed" and resp.cost_usd == 0.01


def test_concurrent_chunk_with_output_list_is_parsed():
    def good(request):
        sse = (
            'event: metadata\ndata: {"job_id": "j"}\n\n'
            'event: chunk\ndata: ' + json.dumps({"output": [{"role": "a", "content": "{\"x\": 1}"}, {"role": "b", "content": "{\"y\": 2}"}]}) + '\n\n'
            'event: usage\ndata: {"total_tokens": 8, "total_cost": 0.02}\n\n'
            'event: end\ndata: {"status": "success"}\n\n'
        )
        return httpx.Response(200, text=sse)

    p, restore = _provider(good, timeout=5)
    try:
        resp = asyncio.run(p.submit_task(_req()))
    finally:
        restore()
    assert [r.raw_output for r in resp.agent_results][:2] == ['{"x": 1}', '{"y": 2}']


def test_sequential_swarm_is_split_into_one_request_per_agent():
    calls = []

    def good(request):
        calls.append(json.loads(request.content)["agents"][0]["agent_name"])
        return httpx.Response(200, text=_sse('{"ok": true}', 5))

    p, restore = _provider(good, timeout=5)
    req = _req()
    req.agents.append(AgentSpec(agent_name="b", system_prompt="p", model_name="m", max_loops=1, role_tier="cheap"))
    try:
        resp = asyncio.run(p.submit_task(req))
    finally:
        restore()
    assert calls == ["a", "b"] and len(resp.agent_results) == 2
