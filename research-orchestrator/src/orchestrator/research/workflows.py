"""End-to-end 6-stage scientific research pipeline using persistent DAG tasks."""

from __future__ import annotations

import json
from datetime import datetime, timezone
from typing import Any

from sqlalchemy import select

from orchestrator.config import OrchestratorSettings
from orchestrator.core.budget_manager import BudgetManager
from orchestrator.core.registry_loader import RegistryLoader
from orchestrator.core.scheduler import OrchestratorScheduler
from orchestrator.core.task_graph import TaskGraph
from orchestrator.ingestion.pipeline import IngestionPipeline
from orchestrator.policies.execution_policy import validate_domain_safety, validate_swarm_limits
from orchestrator.providers.base import AgentSpec, ProviderRequest, ResearchProvider
from orchestrator.providers.mock_provider import MockProvider
from orchestrator.providers.openrouter import OpenRouterProvider
from orchestrator.providers.swarms_cloud import SwarmsCloudProvider
from orchestrator.research.opportunity_scoring import compute_opportunity_score
from orchestrator.schemas import OpportunityScoreBreakdown
from orchestrator.storage.database import DatabaseManager
from orchestrator.storage.models import (
    AgentRun,
    ResearchProject,
    ResearchQuestion,
    SwarmRun,
    TaskRecord,
)
from orchestrator.storage.object_storage import build_object_store


STAGE_JSON_CONTRACTS: dict[str, str] = {
    "discovery": 'Include "formal_problem_definition" (str), "sources" ([{title, url, source_type, year, doi_or_id, verification_status, epistemic_status}]), and "datasets" ([{name, domain, url, license, access_method, estimated_size_mb, sample_count, limitations, features: [{feature_name, dtype, unit, role, valid_range, missing_rate, description}]}]).',
    "optimal_dataset": 'Include "optimal_dataset_spec" ({problem_summary, required_input_variables, required_target_variables, latent_variables, physical_or_math_constraints, units_and_ranges, necessary_correlations, missing_information, measurement_uncertainty, sampling_requirements, rare_edge_cases, evaluation_distribution, synthetic_generation_strategy}) and "research_gaps" ([{title, description, missing_variables, expected_information_gain}]).',
    "hypothesis": 'Include "hypotheses" ([{title, statement, falsifiable_prediction, epistemic_status, confidence, math_model: {name, latex_formulation, assumptions, variables}}]) and "claims" ([{statement, epistemic_status, confidence}]).',
    "verification": 'Include "verifications" ([{target_type, target_title, verdict, epistemic_status, confidence, rationale, identified_limitations}]) and "evidence" ([{summary, stance, strength, source_url, epistemic_status}]).',
    "experiment_design": 'Include "experiments" ([{experiment_id, research_domain, title, hypothesis, independent_variables, dependent_variables, baseline, experimental_groups, validation, requirements, estimated_cost_usd, estimated_storage_mb, status: "proposed", execution_approved: false}]).',
    "opportunity_scoring": 'Include "opportunity_assessment" ({impact, novelty, feasibility, validation_potential, data_availability, computational_cost, uncertainty_risk, evidence_notes}) where scores are 0-10.',
}


def build_agent_system_prompt(
    agent_name: str,
    agent_cfg: dict[str, Any],
    domain: str,
    domain_cfg: dict[str, Any],
    stage: str,
    source_urls: list[str],
) -> str:
    """Build a schema-enforced, safety-bounded system prompt for live LLM execution."""
    safety = domain_cfg.get("safety_policy", "Follow strict scientific integrity and safety boundaries.")
    contract = STAGE_JSON_CONTRACTS.get(stage, "Include structured fields matching AgentContributionEnvelope.")
    sources_str = ", ".join(source_urls[:6]) if source_urls else "openalex, zenodo, huggingface"
    return (
        f"You are {agent_name}. Purpose: {agent_cfg['purpose']} "
        f"Evaluation criteria: {agent_cfg['evaluation_criteria']}\n"
        f"Domain ({domain}) safety policy: {safety}\n"
        f"Starting reputable sources: {sources_str}.\n"
        f"CRITICAL RULES: Never invent citations, URLs, datasets, pricing, or experimental results. "
        f"Distinguish verified observations from hypotheses. "
        f"Return ONLY valid raw JSON (no markdown fences, no prose) matching AgentContributionEnvelope with "
        f'"agent_name": "{agent_name}", "stage": "{stage}". {contract}'
    )


def build_provider(settings: OrchestratorSettings, provider_name: str | None = None) -> ResearchProvider:
    target = (provider_name or settings.default_provider).lower()
    if target == "swarms_cloud":
        return SwarmsCloudProvider(
            api_key=settings.swarms_api_key,
            base_url=settings.swarms_base_url,
            timeout=settings.request_timeout_seconds,
        )
    if target == "openrouter":
        return OpenRouterProvider(
            api_key=settings.openrouter_api_key,
            base_url=settings.openrouter_base_url,
            timeout=settings.request_timeout_seconds,
        )
    return MockProvider()


class ResearchPipelineRunner:
    """Coordinates the 6-stage vertical-slice scientific workflow for a research question."""

    def __init__(
        self,
        settings: OrchestratorSettings,
        db: DatabaseManager,
        provider: ResearchProvider | None = None,
    ) -> None:
        self.settings = settings
        self.db = db
        self.registry = RegistryLoader(settings.registries_dir)
        self.object_store = build_object_store(settings)
        self.ingestion = IngestionPipeline(self.object_store)
        self.budget_manager = BudgetManager(
            global_budget_usd=settings.global_budget_usd,
            emergency_stop=settings.emergency_stop,
        )
        self.scheduler = OrchestratorScheduler(
            db=db,
            budget_manager=self.budget_manager,
            max_concurrency=settings.max_concurrency,
        )
        self.provider = provider or build_provider(settings)

    def submit_question(
        self,
        domain: str,
        question_text: str,
        project_title: str | None = None,
    ) -> tuple[str, str]:
        """Validate domain safety, create project + question + 6-stage DAG tasks."""
        validate_domain_safety(domain, question_text)
        task_graph = TaskGraph()

        with self.db.session() as session:
            project = ResearchProject(
                title=project_title or f"{domain}: {question_text[:60]}",
                domain=domain,
                objective=question_text,
                budget_limit_usd=self.settings.default_project_budget_usd,
            )
            session.add(project)
            session.flush()

            question = ResearchQuestion(
                project_id=project.id,
                domain=domain,
                question_text=question_text,
                status="queued",
            )
            session.add(question)
            session.flush()

            t1 = task_graph.add_task(
                session,
                project.id,
                question.id,
                stage="discovery",
                task_type="parallel_research_discovery",
                idempotency_key=f"{question.id}:discovery",
                depends_on=[],
                payload={"swarm_key": "parallel_research_discovery"},
            )
            t2 = task_graph.add_task(
                session,
                project.id,
                question.id,
                stage="optimal_dataset",
                task_type="optimal_dataset_theory",
                idempotency_key=f"{question.id}:optimal_dataset",
                depends_on=[t1.id],
                payload={"swarm_key": "optimal_dataset_theory"},
            )
            t3 = task_graph.add_task(
                session,
                project.id,
                question.id,
                stage="hypothesis",
                task_type="scientific_hypothesis_generation",
                idempotency_key=f"{question.id}:hypothesis",
                depends_on=[t2.id],
                payload={"swarm_key": "scientific_hypothesis_generation"},
            )
            t4 = task_graph.add_task(
                session,
                project.id,
                question.id,
                stage="verification",
                task_type="hypothesis_criticism",
                idempotency_key=f"{question.id}:verification",
                depends_on=[t3.id],
                payload={"swarm_key": "hypothesis_criticism"},
            )
            t5 = task_graph.add_task(
                session,
                project.id,
                question.id,
                stage="experiment_design",
                task_type="experimental_design",
                idempotency_key=f"{question.id}:experiment_design",
                depends_on=[t4.id],
                payload={"swarm_key": "experimental_design"},
            )
            task_graph.add_task(
                session,
                project.id,
                question.id,
                stage="opportunity_scoring",
                task_type="research_opportunity_prioritization",
                idempotency_key=f"{question.id}:opportunity_scoring",
                depends_on=[t5.id],
                payload={"swarm_key": "research_opportunity_prioritization"},
            )

            return project.id, question.id

    async def run_question(self, question_id: str) -> dict[str, Any]:
        """Execute all pending DAG stages for a question."""
        available_models = await self.provider.discover_models()
        agents_reg = self.registry.agents()
        swarms_reg = self.registry.swarms()

        with self.db.session() as session:
            q = session.get(ResearchQuestion, question_id)
            if q is None:
                raise KeyError(f"Question {question_id} not found")
            q.status = "running"

        async def _handle_task(task: TaskRecord) -> dict[str, Any]:
            swarm_key = task.payload_json.get("swarm_key", "parallel_research_discovery")
            swarm_cfg = swarms_reg[swarm_key]
            agent_names: list[str] = swarm_cfg["agents"]
            validate_swarm_limits(len(agent_names), depth=1)

            with self.db.session() as session:
                q_row = session.get(ResearchQuestion, task.question_id)
                assert q_row is not None
                question_text = q_row.question_text
                domain = q_row.domain
                sw_run = SwarmRun(
                    project_id=task.project_id,
                    question_id=task.question_id,
                    swarm_name=swarm_key,
                    swarm_type=swarm_cfg["swarm_type"],
                    provider=self.provider.name,
                    status="running",
                    started_at=datetime.now(timezone.utc),
                )
                session.add(sw_run)
                session.flush()
                sw_run_id = sw_run.id

            domains_reg = self.registry.domains()
            sources_reg = self.registry.data_sources()
            domain_cfg = domains_reg.get(domain, {})
            default_src_urls = [
                sources_reg[s]["url"] for s in domain_cfg.get("default_sources", []) if s in sources_reg
            ]

            agent_specs: list[AgentSpec] = []
            for name in agent_names:
                acfg = agents_reg[name]
                tier = acfg.get("model_tier", "medium")
                model_name = self.registry.resolve_model_for_tier(tier, available_models)
                sys_prompt = build_agent_system_prompt(
                    agent_name=name,
                    agent_cfg=acfg,
                    domain=domain,
                    domain_cfg=domain_cfg,
                    stage=task.stage,
                    source_urls=default_src_urls,
                )
                agent_specs.append(
                    AgentSpec(
                        agent_name=name,
                        system_prompt=sys_prompt,
                        model_name=model_name,
                        role_tier=tier,
                        max_loops=int(acfg.get("max_loops", 1)),
                    )
                )

            req = ProviderRequest(
                swarm_name=swarm_key,
                swarm_type=swarm_cfg["swarm_type"],
                task=question_text,
                stage=task.stage,
                domain=domain,
                agents=agent_specs,
                max_loops=int(swarm_cfg.get("max_loops", 1)),
            )

            resp = await self.provider.submit_task(req)

            ingested_summaries: list[dict[str, Any]] = []
            with self.db.session() as session:
                sw_run = session.get(SwarmRun, sw_run_id)
                assert sw_run is not None
                sw_run.provider_run_id = resp.provider_run_id
                sw_run.status = resp.status
                sw_run.total_tokens = resp.total_tokens
                sw_run.cost_usd = resp.cost_usd
                sw_run.completed_at = datetime.now(timezone.utc)

                for res in resp.agent_results:
                    ing = self.ingestion.ingest_agent_output(
                        session=session,
                        project_id=task.project_id,
                        question_id=task.question_id or "",
                        swarm_run_id=sw_run_id,
                        agent_name=res.agent_name,
                        raw_output=res.raw_output,
                    )
                    ingested_summaries.append(ing)
                    session.add(
                        AgentRun(
                            swarm_run_id=sw_run_id,
                            agent_name=res.agent_name,
                            model_name=res.model_name,
                            role_tier=res.role_tier,
                            status="completed" if ing["status"] == "ingested" else "quarantined",
                            prompt_tokens=res.prompt_tokens,
                            completion_tokens=res.completion_tokens,
                            cost_usd=res.cost_usd,
                            output_artifact_id=ing.get("artifact_id", ""),
                        )
                    )
                    self.budget_manager.record_usage(
                        session=session,
                        project_id=task.project_id,
                        swarm_run_id=sw_run_id,
                        provider=self.provider.name,
                        model_name=res.model_name,
                        prompt_tokens=res.prompt_tokens,
                        completion_tokens=res.completion_tokens,
                        cost_usd=res.cost_usd,
                    )

                    if task.stage == "discovery" and ing.get("envelope", {}).get("formal_problem_definition"):
                        q_row = session.get(ResearchQuestion, task.question_id)
                        if q_row and not q_row.formal_definition:
                            q_row.formal_definition = ing["envelope"]["formal_problem_definition"]

                    if task.stage == "opportunity_scoring":
                        opp = ing.get("envelope", {}).get("opportunity_assessment")
                        if opp:
                            breakdown = OpportunityScoreBreakdown.model_validate(opp)
                            score = compute_opportunity_score(breakdown)
                            q_row = session.get(ResearchQuestion, task.question_id)
                            if q_row:
                                q_row.opportunity_score = score
                                q_row.score_breakdown_json = breakdown.model_dump()

            return {"swarm_run_id": sw_run_id, "ingested": len(ingested_summaries)}

        summary = await self.scheduler.run_until_complete(_handle_task, question_id=question_id)

        with self.db.session() as session:
            q_row = session.get(ResearchQuestion, question_id)
            if q_row is not None:
                tasks = session.scalars(select(TaskRecord).where(TaskRecord.question_id == question_id)).all()
                if all(t.status == "completed" for t in tasks):
                    q_row.status = "completed"
                elif any(t.status == "failed" for t in tasks):
                    q_row.status = "failed"

        return {"question_id": question_id, **summary}
