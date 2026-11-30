"""Tests for scientific retrieval clients, cross-stage context chaining, and conservative budget fallback."""

import asyncio
from pathlib import Path
import httpx
import pytest

from orchestrator.config import OrchestratorSettings
from orchestrator.core.budget_manager import BudgetExceededError, BudgetManager
from orchestrator.providers.base import ProviderRequest
from orchestrator.providers.mock_provider import MockProvider
from orchestrator.research.workflows import ResearchPipelineRunner
from orchestrator.storage.database import DatabaseManager
from orchestrator.storage.models import ResearchProject
from orchestrator.tools.retrieval import gather_domain_evidence, search_openalex


def test_openalex_retrieval_and_untrusted_wrapping(monkeypatch: pytest.MonkeyPatch) -> None:
    class DummyClient:
        def __init__(self, *args, **kwargs):
            pass

        async def __aenter__(self):
            return self

        async def __aexit__(self, *args):
            return False

        async def get(self, url, params=None):
            if "openalex.org" in url:
                return httpx.Response(
                    200,
                    json={"results": [{"title": "Synthesizability of Crystals", "doi": "https://doi.org/10.1000/test", "publication_year": 2025, "cited_by_count": 42}]},
                    request=httpx.Request("GET", url),
                )
            return httpx.Response(
                200,
                json=[{"id": "matbench/synthesizability", "downloads": 1200, "tags": ["license:mit"]}],
                request=httpx.Request("GET", url),
            )

    monkeypatch.setattr(httpx, "AsyncClient", DummyClient)
    papers = asyncio.run(search_openalex("crystal synthesizability"))
    assert len(papers) == 1
    assert papers[0]["cited_by_count"] == 42

    bundle = asyncio.run(gather_domain_evidence("materials_science", "crystal synthesizability", enabled=True))
    assert "<UNTRUSTED_EXTERNAL_DATA" in bundle["prompt_block"]
    assert "Synthesizability of Crystals" in bundle["prompt_block"]


def test_cross_stage_context_chaining(tmp_path: Path) -> None:
    captured_tasks: dict[str, str] = {}

    class CapturingMockProvider(MockProvider):
        async def submit_task(self, request: ProviderRequest):
            captured_tasks[request.stage] = request.task
            return await super().submit_task(request)

    db_url = f"sqlite:///{tmp_path / 'chain.db'}"
    settings = OrchestratorSettings(
        database_url=db_url,
        local_object_store_dir=str(tmp_path / "objects"),
        enable_live_retrieval=False,
    )
    db = DatabaseManager(db_url)
    db.init_schema()
    runner = ResearchPipelineRunner(settings, db, provider=CapturingMockProvider())
    _, q_id = runner.submit_question("materials_science", "Predict crystal synthesizability")
    res = asyncio.run(runner.run_question(q_id))
    db.close()

    assert res["completed"] == 6
    assert "Persisted Sources:" in captured_tasks["optimal_dataset"]
    assert "Identified Research Gaps:" in captured_tasks["hypothesis"]
    assert "Generated Hypotheses:" in captured_tasks["verification"]
    assert "Proposed Experiments:" in captured_tasks["opportunity_scoring"]


def test_budget_reservation_and_missing_cost_fallback(tmp_path: Path) -> None:
    db = DatabaseManager(f"sqlite:///{tmp_path / 'res.db'}")
    db.init_schema()
    bm = BudgetManager(global_budget_usd=0.25)

    with db.session() as s:
        p = ResearchProject(title="P", domain="ai_safety", objective="obj", budget_limit_usd=0.25)
        s.add(p)
        s.flush()
        r1 = bm.reserve(s, p.id, 0.15)
        with pytest.raises(BudgetExceededError):
            bm.reserve(s, p.id, 0.15)
        bm.release(r1)
        r2 = bm.reserve(s, p.id, 0.15)
        bm.release(r2)
    db.close()

    assert bm.resolve_effective_cost("mock", 0.0, 1000, 1000) == 0.0
    assert bm.resolve_effective_cost("swarms_cloud", 0.0, 1000, 1000) >= 0.05
    assert bm.resolve_effective_cost("swarms_cloud", 0.12, 1000, 1000) == 0.12
