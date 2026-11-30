"""FastAPI application exposing dashboard, research submission, controls, approvals, and graph APIs."""

from __future__ import annotations

from datetime import datetime, timezone
from pathlib import Path
from typing import Any

from fastapi import FastAPI, HTTPException
from fastapi.responses import HTMLResponse
from pydantic import BaseModel
from sqlalchemy import func, select

from orchestrator.config import OrchestratorSettings
from orchestrator.knowledge.graph import KnowledgeGraph
from orchestrator.research.opportunity_scoring import ScoringWeights, compute_opportunity_score
from orchestrator.research.workflows import ResearchPipelineRunner
from orchestrator.schemas import OpportunityScoreBreakdown
from orchestrator.storage.database import DatabaseManager
from orchestrator.storage.models import (
    AgentRun,
    ApprovalRequestRecord,
    ArtifactRecord,
    DatasetRecord,
    ExperimentRecord,
    HypothesisRecord,
    RelationshipRecord,
    ResearchGapRecord,
    ResearchProject,
    ResearchQuestion,
    SourceRecord,
    SwarmRun,
    TaskRecord,
)


class SubmitQuestionRequest(BaseModel):
    domain: str
    question_text: str
    project_title: str | None = None
    run_immediately: bool = True


class RecomputeScoringRequest(BaseModel):
    impact: float = 0.25
    novelty: float = 0.18
    feasibility: float = 0.18
    validation_potential: float = 0.20
    data_availability: float = 0.19
    computational_cost: float = 0.12
    uncertainty_risk: float = 0.10


def create_app(settings: OrchestratorSettings | None = None) -> FastAPI:
    cfg = settings or OrchestratorSettings()
    db = DatabaseManager(cfg.database_url)
    db.init_schema()
    runner = ResearchPipelineRunner(cfg, db)
    graph = KnowledgeGraph()

    app = FastAPI(title="Frontier Computational Research Orchestrator", version="0.1.0")
    app.state.db = db
    app.state.runner = runner

    dashboard_path = Path(__file__).resolve().parents[1] / "dashboard" / "index.html"

    @app.get("/", response_class=HTMLResponse)
    def serve_dashboard() -> str:
        return dashboard_path.read_text(encoding="utf-8")

    @app.get("/api/dashboard")
    def get_dashboard() -> dict[str, Any]:
        with db.session() as session:
            projects = session.scalars(select(ResearchProject).order_by(ResearchProject.created_at.desc())).all()
            questions = session.scalars(select(ResearchQuestion).order_by(ResearchQuestion.created_at.desc())).all()
            swarm_runs = session.scalars(select(SwarmRun).order_by(SwarmRun.started_at.desc())).all()
            agent_runs = session.scalars(select(AgentRun).order_by(AgentRun.created_at.desc()).limit(50)).all()
            tasks = session.scalars(select(TaskRecord).order_by(TaskRecord.created_at.desc())).all()
            datasets = session.scalars(select(DatasetRecord).order_by(DatasetRecord.created_at.desc())).all()
            sources = session.scalars(select(SourceRecord).order_by(SourceRecord.created_at.desc())).all()
            hypotheses = session.scalars(select(HypothesisRecord).order_by(HypothesisRecord.created_at.desc())).all()
            experiments = session.scalars(select(ExperimentRecord).order_by(ExperimentRecord.created_at.desc())).all()
            gaps = session.scalars(select(ResearchGapRecord).order_by(ResearchGapRecord.created_at.desc())).all()
            approvals = session.scalars(select(ApprovalRequestRecord).order_by(ApprovalRequestRecord.created_at.desc())).all()
            rel_count = int(session.scalar(select(func.count(RelationshipRecord.id))) or 0)
            storage_bytes = int(session.scalar(select(func.coalesce(func.sum(ArtifactRecord.size_bytes), 0))) or 0)

            return {
                "controls": {
                    "paused": runner.scheduler.paused,
                    "cancelled": runner.scheduler.cancelled,
                    "emergency_stop": runner.budget_manager.emergency_stop,
                    "provider": runner.provider.name,
                },
                "budget": {
                    "global_limit_usd": runner.budget_manager.global_budget_usd,
                    "global_spend_usd": runner.budget_manager.get_global_spend(session),
                    "total_tokens": runner.budget_manager.get_total_tokens(session),
                },
                "storage": {
                    "backend": runner.object_store.backend_name,
                    "total_bytes": storage_bytes,
                    "relationship_edges": rel_count,
                },
                "projects": [{"id": p.id, "title": p.title, "domain": p.domain, "status": p.status} for p in projects],
                "questions": [
                    {
                        "id": q.id,
                        "project_id": q.project_id,
                        "domain": q.domain,
                        "question_text": q.question_text,
                        "status": q.status,
                        "opportunity_score": q.opportunity_score,
                        "score_breakdown": q.score_breakdown_json,
                    }
                    for q in questions
                ],
                "swarm_runs": [
                    {
                        "id": s.id,
                        "swarm_name": s.swarm_name,
                        "swarm_type": s.swarm_type,
                        "provider": s.provider,
                        "status": s.status,
                        "total_tokens": s.total_tokens,
                        "cost_usd": s.cost_usd,
                    }
                    for s in swarm_runs
                ],
                "agent_runs": [
                    {
                        "id": a.id,
                        "agent_name": a.agent_name,
                        "model_name": a.model_name,
                        "status": a.status,
                        "tokens": a.prompt_tokens + a.completion_tokens,
                    }
                    for a in agent_runs
                ],
                "tasks": [
                    {"id": t.id, "stage": t.stage, "status": t.status, "depends_on": t.depends_on_json}
                    for t in tasks
                ],
                "datasets": [
                    {"id": d.id, "name": d.name, "domain": d.domain, "license": d.license, "size_mb": d.estimated_size_mb}
                    for d in datasets
                ],
                "sources": [{"id": s.id, "title": s.title, "url": s.url, "status": s.verification_status} for s in sources],
                "hypotheses": [
                    {
                        "id": h.id,
                        "title": h.title,
                        "epistemic_status": h.epistemic_status,
                        "verification_status": h.verification_status,
                        "confidence": h.confidence,
                    }
                    for h in hypotheses
                ],
                "experiments": [
                    {
                        "id": e.id,
                        "title": e.title,
                        "status": e.status,
                        "execution_approved": e.execution_approved,
                        "estimated_cost_usd": e.estimated_cost_usd,
                    }
                    for e in experiments
                ],
                "research_gaps": [
                    {"id": g.id, "title": g.title, "eig": g.expected_information_gain, "status": g.status}
                    for g in gaps
                ],
                "approvals": [
                    {
                        "id": a.id,
                        "action_type": a.action_type,
                        "target_id": a.target_id,
                        "summary": a.summary,
                        "status": a.status,
                        "estimated_cost_usd": a.estimated_cost_usd,
                    }
                    for a in approvals
                ],
            }

    @app.post("/api/questions")
    async def submit_question(req: SubmitQuestionRequest) -> dict[str, Any]:
        try:
            project_id, question_id = runner.submit_question(req.domain, req.question_text, req.project_title)
        except PermissionError as exc:
            raise HTTPException(status_code=403, detail=str(exc)) from exc
        result: dict[str, Any] = {"project_id": project_id, "question_id": question_id}
        if req.run_immediately:
            run_res = await runner.run_question(question_id)
            result["pipeline"] = run_res
        return result

    @app.post("/api/control/{action}")
    def control_orchestrator(action: str) -> dict[str, Any]:
        if action == "pause":
            runner.scheduler.pause()
        elif action == "resume":
            runner.scheduler.resume()
            runner.scheduler.cancelled = False
            runner.budget_manager.clear_emergency_stop()
        elif action == "cancel":
            runner.scheduler.cancel_all()
        elif action == "emergency_stop":
            runner.scheduler.emergency_stop()
        else:
            raise HTTPException(status_code=400, detail=f"Unknown control action: {action}")
        return {
            "paused": runner.scheduler.paused,
            "cancelled": runner.scheduler.cancelled,
            "emergency_stop": runner.budget_manager.emergency_stop,
        }

    @app.post("/api/approvals/{approval_id}/{decision}")
    def decide_approval(approval_id: str, decision: str) -> dict[str, Any]:
        if decision not in ("approve", "reject"):
            raise HTTPException(status_code=400, detail="Decision must be approve or reject")
        with db.session() as session:
            req = session.get(ApprovalRequestRecord, approval_id)
            if req is None:
                raise HTTPException(status_code=404, detail="Approval request not found")
            req.status = "approved" if decision == "approve" else "rejected"
            req.reviewed_at = datetime.now(timezone.utc)
            if req.action_type == "execute_experiment":
                exp = session.get(ExperimentRecord, req.target_id)
                if exp is not None:
                    exp.execution_approved = decision == "approve"
            return {"id": req.id, "status": req.status}

    @app.get("/api/graph/{entity_id}")
    def traverse_graph(entity_id: str, depth: int = 2) -> dict[str, Any]:
        with db.session() as session:
            return graph.traverse(session, entity_id, max_depth=depth)

    @app.post("/api/scoring/recompute")
    def recompute_scores(weights: RecomputeScoringRequest) -> dict[str, Any]:
        w = ScoringWeights(**weights.model_dump())
        ranked: list[dict[str, Any]] = []
        with db.session() as session:
            questions = session.scalars(select(ResearchQuestion)).all()
            for q in questions:
                if q.score_breakdown_json:
                    bd = OpportunityScoreBreakdown.model_validate(q.score_breakdown_json)
                    score = compute_opportunity_score(bd, w)
                    ranked.append({"question_id": q.id, "domain": q.domain, "question_text": q.question_text, "score": score})
        ranked.sort(key=lambda x: x["score"], reverse=True)
        return {"ranked": ranked}

    return app
