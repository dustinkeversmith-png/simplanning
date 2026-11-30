"""End-to-end vertical-slice tests covering all acceptance criteria, restart persistence, and FastAPI."""

import asyncio
from pathlib import Path
from fastapi.testclient import TestClient

from orchestrator.api.app import create_app
from orchestrator.config import OrchestratorSettings
from orchestrator.research.workflows import ResearchPipelineRunner
from orchestrator.storage.database import DatabaseManager
from orchestrator.storage.models import (
    ApprovalRequestRecord,
    ArtifactRecord,
    DatasetRecord,
    ExperimentRecord,
    HypothesisRecord,
    RelationshipRecord,
    ResearchGapRecord,
    ResearchQuestion,
    SourceRecord,
    SwarmRun,
)


def test_e2e_pipeline_restart_persistence_and_api(tmp_path: Path) -> None:
    db_url = f"sqlite:///{tmp_path / 'e2e.db'}"
    settings = OrchestratorSettings(
        database_url=db_url,
        local_object_store_dir=str(tmp_path / "objects"),
        default_provider="mock",
    )
    db = DatabaseManager(db_url)
    db.init_schema()
    runner = ResearchPipelineRunner(settings, db)

    proj_id, q_id = runner.submit_question(
        domain="materials_science",
        question_text="Predict inorganic crystal synthesizability using precursor feasibility.",
    )
    res = asyncio.run(runner.run_question(q_id))
    assert res["completed"] == 6
    assert res["failed"] == 0
    db.close()

    # Reopen DB from scratch to prove restart persistence
    db2 = DatabaseManager(db_url)
    with db2.session() as s:
        q = s.get(ResearchQuestion, q_id)
        assert q is not None
        assert q.status == "completed"
        assert q.opportunity_score is not None and q.opportunity_score > 0
        assert s.query(SwarmRun).count() == 6
        assert s.query(SourceRecord).count() >= 2
        assert s.query(DatasetRecord).count() >= 1
        assert s.query(ResearchGapRecord).count() >= 1
        assert s.query(HypothesisRecord).count() >= 1
        exp = s.query(ExperimentRecord).first()
        assert exp is not None
        assert exp.status == "proposed"
        assert exp.execution_approved is False
        assert s.query(RelationshipRecord).count() >= 4
        assert s.query(ArtifactRecord).count() >= 6
        assert s.query(ApprovalRequestRecord).filter_by(status="pending").count() >= 1
    db2.close()

    # Verify FastAPI dashboard & endpoints
    app = create_app(settings)
    client = TestClient(app)
    html = client.get("/")
    assert html.status_code == 200
    assert "Frontier Computational Research Orchestrator" in html.text

    dash = client.get("/api/dashboard")
    assert dash.status_code == 200
    data = dash.json()
    assert len(data["questions"]) == 1
    assert len(data["approvals"]) >= 1

    appr_id = data["approvals"][0]["id"]
    dec = client.post(f"/api/approvals/{appr_id}/approve")
    assert dec.status_code == 200
    assert dec.json()["status"] == "approved"

    ctrl = client.post("/api/control/pause")
    assert ctrl.status_code == 200
    assert ctrl.json()["paused"] is True
    client.post("/api/control/resume")
