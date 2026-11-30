"""Tests for schema-enforced live prompts, 3-track campaign runner, and MORNING_REPORT.md compiler."""

import asyncio
from pathlib import Path

from orchestrator.config import OrchestratorSettings
from orchestrator.core.registry_loader import RegistryLoader
from orchestrator.research.campaign import run_overnight_campaign
from orchestrator.research.workflows import build_agent_system_prompt
from orchestrator.storage.database import DatabaseManager


def test_schema_enforced_prompt_contains_safety_and_json_contract() -> None:
    settings = OrchestratorSettings()
    reg = RegistryLoader(settings.registries_dir)
    prompt = build_agent_system_prompt(
        agent_name="DatasetDiscovery",
        agent_cfg=reg.agents()["DatasetDiscovery"],
        domain="defensive_cybersecurity",
        domain_cfg=reg.domains()["defensive_cybersecurity"],
        stage="discovery",
        source_urls=["https://nvd.nist.gov/", "https://osv.dev/"],
    )
    assert "authorized local sandboxes" in prompt
    assert "Return ONLY valid raw JSON" in prompt
    assert "AgentContributionEnvelope" in prompt


def test_3_track_campaign_and_morning_report(tmp_path: Path) -> None:
    db_url = f"sqlite:///{tmp_path / 'camp.db'}"
    report_path = tmp_path / "MORNING_REPORT.md"
    settings = OrchestratorSettings(
        database_url=db_url,
        local_object_store_dir=str(tmp_path / "objects"),
        default_provider="mock",
    )
    db = DatabaseManager(db_url)
    db.init_schema()

    summary = asyncio.run(
        run_overnight_campaign(
            settings=settings,
            db=db,
            tracks=("track_1", "track_2", "track_3"),
            max_per_track=1,
            pace_seconds=0.0,
            output_report_path=report_path,
        )
    )
    db.close()

    assert summary["questions_run"] == 3
    assert summary["completed_tasks"] == 18
    assert summary["failed_tasks"] == 0
    assert report_path.exists()

    text = report_path.read_text(encoding="utf-8")
    assert "Track 1: Systems, Security & AI Reliability" in text
    assert "Track 2: Physical, Materials & Quantum Discovery" in text
    assert "Track 3: Computational Biology & Distributed Research Infra" in text
    assert "Ranked Research Opportunities" in text
    assert "Proposed Experiment:" in text
