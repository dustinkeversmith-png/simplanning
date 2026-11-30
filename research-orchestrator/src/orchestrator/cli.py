"""CLI entrypoint for init-db, run-pilot, status, and serve."""

from __future__ import annotations

import argparse
import asyncio
import json

from pathlib import Path

import uvicorn
from sqlalchemy import func, select

from orchestrator.api.app import create_app
from orchestrator.config import OrchestratorSettings
from orchestrator.research.campaign import compile_morning_report, run_overnight_campaign
from orchestrator.research.workflows import ResearchPipelineRunner
from orchestrator.storage.database import DatabaseManager
from orchestrator.storage.models import (
    ApprovalRequestRecord,
    DatasetRecord,
    ExperimentRecord,
    HypothesisRecord,
    RelationshipRecord,
    ResearchGapRecord,
    ResearchQuestion,
    SourceRecord,
    SwarmRun,
)


def main() -> None:
    parser = argparse.ArgumentParser(description="Frontier Computational Research Orchestrator CLI")
    sub = parser.add_subparsers(dest="command", required=True)

    sub.add_parser("init-db", help="Initialize database schema")

    pilot = sub.add_parser("run-pilot", help="Run a bounded 6-stage research pipeline pilot")
    pilot.add_argument("--domain", default="materials_science")
    pilot.add_argument(
        "--question",
        default="Predict inorganic crystal synthesizability using precursor feasibility and competing-phase thermodynamics.",
    )
    pilot.add_argument("--provider", default=None)

    sub.add_parser("status", help="Inspect persisted research state and budget")

    serve = sub.add_parser("serve", help="Start FastAPI dashboard & API server")
    serve.add_argument("--host", default="127.0.0.1")
    serve.add_argument("--port", type=int, default=8080)

    camp = sub.add_parser("run-campaign", help="Run 3-track overnight research campaign and compile MORNING_REPORT.md")
    camp.add_argument("--tracks", default="track_1,track_2,track_3")
    camp.add_argument("--max-per-track", type=int, default=2)
    camp.add_argument("--provider", default=None)
    camp.add_argument("--pace", type=float, default=0.5)
    camp.add_argument("--report", default="MORNING_REPORT.md")

    rep = sub.add_parser("compile-report", help="Compile MORNING_REPORT.md from persisted database state")
    rep.add_argument("--output", default="MORNING_REPORT.md")

    sub.add_parser("verify-sources", help="Check cited sources against arXiv/Crossref/HTTP (no LLM, no cost)")

    args = parser.parse_args()
    settings = OrchestratorSettings()
    db = DatabaseManager(settings.database_url)

    if args.command == "init-db":
        db.init_schema()
        print(json.dumps({"status": "initialized", "database_url": settings.database_url}))
    elif args.command == "run-pilot":
        db.init_schema()
        if args.provider:
            settings.default_provider = args.provider
        runner = ResearchPipelineRunner(settings, db)
        proj_id, q_id = runner.submit_question(args.domain, args.question)
        result = asyncio.run(runner.run_question(q_id))
        print(json.dumps({"project_id": proj_id, **result}, indent=2))
    elif args.command == "status":
        db.init_schema()
        with db.session() as session:
            questions = session.scalars(select(ResearchQuestion)).all()
            payload = {
                "questions": [
                    {
                        "id": q.id,
                        "domain": q.domain,
                        "status": q.status,
                        "opportunity_score": q.opportunity_score,
                    }
                    for q in questions
                ],
                "counts": {
                    "swarm_runs": int(session.scalar(select(func.count(SwarmRun.id))) or 0),
                    "sources": int(session.scalar(select(func.count(SourceRecord.id))) or 0),
                    "datasets": int(session.scalar(select(func.count(DatasetRecord.id))) or 0),
                    "hypotheses": int(session.scalar(select(func.count(HypothesisRecord.id))) or 0),
                    "experiments": int(session.scalar(select(func.count(ExperimentRecord.id))) or 0),
                    "research_gaps": int(session.scalar(select(func.count(ResearchGapRecord.id))) or 0),
                    "relationships": int(session.scalar(select(func.count(RelationshipRecord.id))) or 0),
                    "pending_approvals": int(
                        session.scalar(
                            select(func.count(ApprovalRequestRecord.id)).where(
                                ApprovalRequestRecord.status == "pending"
                            )
                        )
                        or 0
                    ),
                },
            }
            print(json.dumps(payload, indent=2))
    elif args.command == "serve":
        app = create_app(settings)
        uvicorn.run(app, host=args.host, port=args.port)
    elif args.command == "run-campaign":
        db.init_schema()
        if args.provider:
            settings.default_provider = args.provider
        tracks = tuple(t.strip() for t in args.tracks.split(",") if t.strip())
        out_path = Path(args.report)
        if not out_path.is_absolute():
            out_path = settings.base_dir / out_path
        result = asyncio.run(
            run_overnight_campaign(
                settings=settings,
                db=db,
                tracks=tracks,
                max_per_track=args.max_per_track,
                pace_seconds=args.pace,
                output_report_path=out_path,
            )
        )
        print(json.dumps(result, indent=2))
    elif args.command == "verify-sources":
        from orchestrator.tools.verify_sources import verify_all_sources

        with db.session() as session:
            print(json.dumps(asyncio.run(verify_all_sources(session)), indent=2))
    elif args.command == "compile-report":
        db.init_schema()
        out_path = Path(args.output)
        if not out_path.is_absolute():
            out_path = settings.base_dir / out_path
        compile_morning_report(db, settings, out_path)
        print(json.dumps({"status": "compiled", "report_path": str(out_path)}))


if __name__ == "__main__":
    main()
