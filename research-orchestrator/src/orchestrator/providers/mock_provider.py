"""Deterministic domain-aware MockProvider for zero-cost development and testing."""

from __future__ import annotations

import json
from typing import Any
from uuid import uuid4

from orchestrator.providers.base import (
    AgentResult,
    ProviderCapabilities,
    ProviderRequest,
    ProviderResponse,
    ResearchProvider,
)


class MockProvider(ResearchProvider):
    name = "mock"

    def __init__(self) -> None:
        self._runs: dict[str, ProviderResponse] = {}

    @property
    def capabilities(self) -> ProviderCapabilities:
        return ProviderCapabilities(
            supports_async_polling=True,
            supports_cancellation=True,
            supports_structured_outputs=True,
            supports_swarm_workflows=True,
        )

    async def discover_models(self) -> list[dict[str, Any]]:
        return [
            {"id": "mock/cheap-fast", "structured_outputs": True, "input_cost_per_1m": 0.0},
            {"id": "mock/medium", "structured_outputs": True, "input_cost_per_1m": 0.0},
            {"id": "mock/strong-reasoning", "structured_outputs": True, "input_cost_per_1m": 0.0},
        ]

    async def submit_task(self, request: ProviderRequest) -> ProviderResponse:
        run_id = f"mock_run_{uuid4().hex[:10]}"
        agent_results: list[AgentResult] = []
        for idx, ag in enumerate(request.agents):
            envelope = self._build_stage_envelope(request, ag.agent_name, idx)
            raw = json.dumps(envelope, indent=2)
            agent_results.append(
                AgentResult(
                    agent_name=ag.agent_name,
                    model_name=ag.model_name or "mock/strong-reasoning",
                    role_tier=ag.role_tier,
                    raw_output=raw,
                    prompt_tokens=320,
                    completion_tokens=480,
                    cost_usd=0.0,
                )
            )
        total_tok = sum(r.prompt_tokens + r.completion_tokens for r in agent_results)
        resp = ProviderResponse(
            provider=self.name,
            provider_run_id=run_id,
            status="completed",
            agent_results=agent_results,
            total_tokens=total_tok,
            cost_usd=0.0,
            raw_metadata={"swarm_type": request.swarm_type, "stage": request.stage},
        )
        self._runs[run_id] = resp
        return resp

    async def get_status(self, provider_run_id: str) -> str:
        run = self._runs.get(provider_run_id)
        return run.status if run else "unknown"

    async def get_result(self, provider_run_id: str) -> ProviderResponse:
        return self._runs[provider_run_id]

    async def cancel(self, provider_run_id: str) -> bool:
        if provider_run_id in self._runs:
            self._runs[provider_run_id].status = "cancelled"
            return True
        return False

    def _build_stage_envelope(self, req: ProviderRequest, agent_name: str, idx: int) -> dict[str, Any]:
        stage = req.stage
        domain = req.domain
        q = req.task

        base: dict[str, Any] = {
            "agent_name": agent_name,
            "stage": stage,
            "formal_problem_definition": f"Formalize '{q}' within {domain} under explicit physical/computational constraints.",
            "notes": f"Deterministic mock output for {agent_name} at stage {stage}.",
        }

        if stage == "discovery":
            base["sources"] = [
                {
                    "title": f"OpenAlex Benchmark Survey for {domain}",
                    "url": f"https://openalex.org/works?search={domain}",
                    "source_type": "literature_index",
                    "authors": ["OpenAlex Catalog"],
                    "year": 2025,
                    "doi_or_id": f"openalex:{domain}:001",
                    "verification_status": "verified",
                    "epistemic_status": "verified_observation",
                },
                {
                    "title": f"Primary Domain Reference Repository ({domain})",
                    "url": f"https://zenodo.org/search?q={domain}",
                    "source_type": "repository",
                    "authors": ["Zenodo Archive"],
                    "year": 2025,
                    "doi_or_id": f"zenodo:{domain}:002",
                    "verification_status": "verified",
                    "epistemic_status": "verified_observation",
                },
            ]
            base["datasets"] = [
                {
                    "name": f"{domain}_reference_benchmark_v1",
                    "domain": domain,
                    "url": f"https://huggingface.co/datasets?search={domain}",
                    "license": "CC-BY-4.0",
                    "access_method": "huggingface_hub streaming",
                    "estimated_size_mb": 145.0,
                    "sample_count": 25000,
                    "limitations": "Observational selection bias; missing failed/negative trials.",
                    "epistemic_status": "verified_observation",
                    "features": [
                        {
                            "feature_name": "primary_descriptor",
                            "dtype": "float64",
                            "unit": "dimensionless",
                            "role": "input",
                            "valid_range": "[0.0, 100.0]",
                            "missing_rate": 0.02,
                            "description": "Primary domain-specific physical or structural descriptor.",
                        },
                        {
                            "feature_name": "target_outcome",
                            "dtype": "float64",
                            "unit": "binary_or_continuous",
                            "role": "target",
                            "valid_range": "[0.0, 1.0]",
                            "missing_rate": 0.0,
                            "description": "Target measurable outcome under controlled validation.",
                        },
                    ],
                }
            ]
        elif stage == "optimal_dataset":
            base["optimal_dataset_spec"] = {
                "problem_summary": f"Optimal dataset specification for {q}",
                "required_input_variables": ["structural_descriptor", "precursor_or_context_cost", "boundary_conditions"],
                "required_target_variables": ["validated_success_probability", "uncertainty_interval"],
                "latent_variables": ["unobserved_kinetic_barrier", "measurement_noise"],
                "physical_or_math_constraints": ["conservation_invariant >= 0", "no_future_data_leakage"],
                "units_and_ranges": {"structural_descriptor": "[0, 100] dimensionless"},
                "necessary_correlations": ["boundary_conditions <-> validated_success_probability"],
                "missing_information": ["negative_or_failed_experimental_records", "kinetic_pathway_barriers"],
                "measurement_uncertainty": "Heteroscedastic epistemic + aleatoric uncertainty",
                "sampling_requirements": "Out-of-distribution family holdout stratification",
                "rare_edge_cases": ["metastable_boundary_regimes", "low_data_tail_classes"],
                "evaluation_distribution": "Family-grouped temporal/chemical holdout",
                "synthetic_generation_strategy": "Physics-constrained simulator + calibrated surrogate sampling",
            }
            base["research_gaps"] = [
                {
                    "title": f"Missing negative/failed outcome records in {domain}",
                    "description": "Public benchmarks under-report failed runs, biasing classifiers toward over-optimistic predictions.",
                    "missing_variables": ["failed_trial_flag", "kinetic_barrier_estimate"],
                    "expected_information_gain": 0.86,
                }
            ]
        elif stage == "hypothesis":
            base["hypotheses"] = [
                {
                    "title": f"Constraint-Coupled Surrogate Hypothesis ({domain})",
                    "statement": "Incorporating domain-invariant physical/structural constraints with negative-sampling calibration improves out-of-distribution generalization.",
                    "falsifiable_prediction": "On an out-of-distribution holdout split, PR-AUC increases by >= 0.06 and ECE decreases by >= 20% compared to unconstrained baselines.",
                    "epistemic_status": "model_hypothesis",
                    "confidence": 0.74,
                    "math_model": {
                        "name": "Constrained Risk-Calibrated Objective",
                        "latex_formulation": r"\min_{\theta} \mathcal{L}_{\text{task}}(f_\theta(x), y) + \lambda \mathbb{E}[\Phi_{\text{phys}}(f_\theta(x))]",
                        "assumptions": ["Lipschitz continuity on domain manifold", "Group-independent holdout"],
                        "variables": {"x": "input descriptors", "y": "target observation", "lambda": "constraint penalty"},
                    },
                }
            ]
            base["claims"] = [
                {
                    "statement": f"Constraint regularization reduces OOD calibration error in {domain}.",
                    "epistemic_status": "model_hypothesis",
                    "confidence": 0.72,
                }
            ]
        elif stage == "verification":
            verdict = "partially_supported" if idx % 2 == 0 else "verified"
            base["verifications"] = [
                {
                    "target_type": "hypothesis",
                    "target_title": f"Constraint-Coupled Surrogate Hypothesis ({domain})",
                    "verdict": verdict,
                    "epistemic_status": "verified_observation",
                    "confidence": 0.78,
                    "rationale": "Consistent with documented benchmark limitations; requires family-grouped holdout to rule out leakage.",
                    "identified_limitations": [
                        "Synthetic negative samples may introduce distributional shift if constraints are misspecified.",
                    ],
                }
            ]
            base["evidence"] = [
                {
                    "summary": "Independent review confirms leakage risk if random splits are used instead of family-grouped splits.",
                    "stance": "supports",
                    "strength": 0.81,
                    "source_url": f"https://openalex.org/works?search={domain}",
                    "epistemic_status": "verified_observation",
                }
            ]
        elif stage == "experiment_design":
            base["experiments"] = [
                {
                    "experiment_id": f"exp_{domain[:6]}_001",
                    "research_domain": domain,
                    "title": f"Family-Holdout Ablation for {domain}",
                    "hypothesis": f"Constraint-Coupled Surrogate Hypothesis ({domain})",
                    "independent_variables": ["feature_set", "training_data_source", "constraint_weight"],
                    "dependent_variables": ["pr_auc", "expected_calibration_error", "ood_accuracy"],
                    "baseline": {"model": "gradient_boosted_trees", "features": ["primary_descriptor"]},
                    "experimental_groups": ["real_only", "synthetic_only", "hybrid_unconstrained", "hybrid_constrained"],
                    "validation": {"split": "family_holdout", "random_seeds": 5, "external_test_set": True},
                    "requirements": {"gpu_required": False, "estimated_storage_mb": 180},
                    "estimated_cost_usd": 0.25,
                    "estimated_storage_mb": 180.0,
                    "status": "proposed",
                    "execution_approved": False,
                }
            ]
        elif stage == "opportunity_scoring":
            base["opportunity_assessment"] = {
                "impact": 8.6,
                "novelty": 7.9,
                "feasibility": 8.4,
                "validation_potential": 8.8,
                "data_availability": 7.7,
                "computational_cost": 2.4,
                "uncertainty_risk": 3.5,
                "evidence_notes": {
                    "impact": "High scientific leverage if OOD generalization holds.",
                    "feasibility": "CPU-feasible baseline + 180 MB storage.",
                    "data_availability": "Public CC-BY-4.0 benchmark available.",
                },
            }
        return base
