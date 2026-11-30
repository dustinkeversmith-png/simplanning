"""3-Track Overnight Campaign Runner and MORNING_REPORT.md Compiler."""

from __future__ import annotations

import asyncio
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

import yaml
from sqlalchemy import func, select

from orchestrator.config import OrchestratorSettings
from orchestrator.research.workflows import ResearchPipelineRunner
from orchestrator.storage.database import DatabaseManager
from orchestrator.storage.models import (
    ApprovalRequestRecord,
    ArtifactRecord,
    DatasetRecord,
    ExperimentRecord,
    HypothesisRecord,
    QuarantineRecord,
    RelationshipRecord,
    ResearchGapRecord,
    ResearchQuestion,
    SourceRecord,
    SwarmRun,
)


def load_campaign_tracks(registries_dir: Path) -> dict[str, Any]:
    path = Path(registries_dir) / "overnight_campaign.yaml"
    data = yaml.safe_load(path.read_text(encoding="utf-8")) or {}
    return data.get("tracks", {})


def compile_morning_report(
    db: DatabaseManager,
    settings: OrchestratorSettings,
    output_path: Path,
) -> str:
    """Compile a ranked Markdown morning report from persisted database state."""
    tracks = load_campaign_tracks(settings.registries_dir)
    domain_to_track: dict[str, str] = {}
    for t_key, t_cfg in tracks.items():
        for dom in t_cfg.get("domains", []):
            domain_to_track[dom] = t_cfg.get("title", t_key)

    with db.session() as session:
        questions = list(
            session.scalars(
                select(ResearchQuestion).order_by(ResearchQuestion.opportunity_score.desc().nullslast())
            ).all()
        )
        swarm_runs = list(session.scalars(select(SwarmRun)).all())
        datasets = list(session.scalars(select(DatasetRecord)).all())
        sources = list(session.scalars(select(SourceRecord)).all())
        hypotheses = list(session.scalars(select(HypothesisRecord)).all())
        experiments = list(session.scalars(select(ExperimentRecord)).all())
        gaps = list(session.scalars(select(ResearchGapRecord)).all())
        approvals = list(session.scalars(select(ApprovalRequestRecord).where(ApprovalRequestRecord.status == "pending")).all())
        quarantined = int(session.scalar(select(func.count(QuarantineRecord.id))) or 0)
        rel_count = int(session.scalar(select(func.count(RelationshipRecord.id))) or 0)
        storage_bytes = int(session.scalar(select(func.coalesce(func.sum(ArtifactRecord.size_bytes), 0))) or 0)
        total_tokens = sum(s.total_tokens for s in swarm_runs)
        total_cost = sum(s.cost_usd for s in swarm_runs)

    lines: list[str] = [
        "# Frontier Computational Research — Morning Report",
        f"Generated: {datetime.now(timezone.utc).isoformat()}",
        "",
        "## Executive Summary",
        f"- **Questions Processed:** {len(questions)} ({sum(1 for q in questions if q.status == 'completed')} completed)",
        f"- **Swarm Runs:** {len(swarm_runs)} | **Total Tokens:** {total_tokens:,} | **Reported Cost:** ${total_cost:.4f} / ${settings.global_budget_usd:.2f}",
        f"- **Knowledge Graph:** {len(sources)} sources, {len(datasets)} datasets, {len(hypotheses)} hypotheses, {len(experiments)} proposed experiments, {len(gaps)} research gaps, {rel_count} relationship edges",
        f"- **Object Storage:** {storage_bytes / 1024:.1f} KB | **Quarantined Outputs:** {quarantined} | **Pending Approvals:** {len(approvals)}",
        "",
        "## Ranked Research Opportunities",
        "| Rank | Track | Domain | Score | Status | Question |",
        "| :---: | :--- | :--- | :---: | :---: | :--- |",
    ]

    for idx, q in enumerate(questions, 1):
        track_name = domain_to_track.get(q.domain, q.domain)
        score_str = f"{q.opportunity_score:.2f}" if q.opportunity_score is not None else "-"
        q_short = q.question_text[:90] + ("..." if len(q.question_text) > 90 else "")
        lines.append(f"| {idx} | {track_name} | `{q.domain}` | **{score_str}** | {q.status} | {q_short} |")

    lines.extend(["", "## Discovered Datasets & Verified Sources"])
    for ds in datasets:
        lines.append(f"- **Dataset `{ds.name}`** (`{ds.domain}`, License: `{ds.license}`, ~{ds.estimated_size_mb} MB) — {ds.url}")
    for src in sources[:12]:
        lines.append(f"- **Source:** [{src.title}]({src.url}) (`{src.verification_status}`)")

    lines.extend(["", "## Falsifiable Hypotheses & Proposed Experiments (Awaiting Approval)"])
    for h in hypotheses:
        lines.append(f"- **Hypothesis:** {h.title} (`{h.epistemic_status}`, verdict: `{h.verification_status}`, confidence: {h.confidence:.2f})")
        lines.append(f"  - *Prediction:* {h.falsifiable_prediction}")
    for exp in experiments:
        lines.append(f"- **Proposed Experiment:** {exp.title} (`status={exp.status}`, `approved={exp.execution_approved}`, est. ${exp.estimated_cost_usd:.2f}, {exp.estimated_storage_mb:.0f} MB)")

    lines.extend(["", "## Identified Research Gaps"])
    for g in gaps:
        lines.append(f"- **{g.title}** (EIG: {g.expected_information_gain:.2f}) — {g.description}")

    report_text = "\n".join(lines) + "\n"
    output_path.write_text(report_text, encoding="utf-8")
    return report_text


async def run_overnight_campaign(
    settings: OrchestratorSettings,
    db: DatabaseManager,
    tracks: tuple[str, ...] = ("track_1", "track_2", "track_3"),
    max_per_track: int = 2,
    pace_seconds: float = 0.5,
    output_report_path: Path | None = None,
) -> dict[str, Any]:
    """Run a bounded 3-track campaign with a Wave-0 gate check and Morning Report export."""
    all_tracks = load_campaign_tracks(settings.registries_dir)
    runner = ResearchPipelineRunner(settings, db)

    queue: list[tuple[str, dict[str, Any]]] = []
    for t_key in tracks:
        t_cfg = all_tracks.get(t_key)
        if not t_cfg:
            continue
        for q_item in t_cfg.get("questions", [])[:max_per_track]:
            queue.append((t_key, q_item))

    results: list[dict[str, Any]] = []
    for idx, (t_key, q_item) in enumerate(queue):
        if runner.budget_manager.emergency_stop or runner.scheduler.cancelled:
            break
        proj_id, q_id = runner.submit_question(
            domain=q_item["domain"],
            question_text=q_item["question"],
            project_title=f"{t_key}: {q_item['title']}",
        )
        res = await runner.run_question(q_id)
        results.append({"track": t_key, "project_id": proj_id, **res})

        # Wave-0 safety gate: abort if the very first question fails completely
        if idx == 0 and res.get("completed", 0) == 0:
            break
        if pace_seconds > 0 and idx + 1 < len(queue):
            await asyncio.sleep(pace_seconds)

    report_path = output_report_path or (settings.base_dir / "MORNING_REPORT.md")
    compile_morning_report(db, settings, report_path)
    return {
        "questions_run": len(results),
        "completed_tasks": sum(r.get("completed", 0) for r in results),
        "failed_tasks": sum(r.get("failed", 0) for r in results),
        "report_path": str(report_path),
        "results": results,
    }
