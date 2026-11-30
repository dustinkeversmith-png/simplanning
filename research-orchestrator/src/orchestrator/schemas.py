"""Strict Pydantic v2 schemas for structured agent contributions and research entities."""

from __future__ import annotations

from enum import Enum
from typing import Any
from pydantic import BaseModel, Field


class EpistemicStatus(str, Enum):
    VERIFIED_OBSERVATION = "verified_observation"
    MODEL_HYPOTHESIS = "model_hypothesis"
    PREDICTION = "prediction"
    UNVERIFIED_CLAIM = "unverified_claim"


class ExperimentStatus(str, Enum):
    PROPOSED = "proposed"
    IMPLEMENTED = "implemented"
    EXECUTED = "executed"
    REPRODUCED = "reproduced"
    INDEPENDENTLY_VALIDATED = "independently_validated"


class RelationshipPredicate(str, Enum):
    SUPPORTS = "supports"
    CONTRADICTS = "contradicts"
    REQUIRES = "requires"
    DERIVED_FROM = "derived_from"
    EVALUATED_BY = "evaluated_by"
    PREDICTS = "predicts"
    CONSTRAINED_BY = "constrained_by"
    IMPROVES_UPON = "improves_upon"
    MEASURED_BY = "measured_by"
    DUPLICATES = "duplicates"
    GENERALIZES = "generalizes"
    DEPENDS_ON = "depends_on"


class SourcePayload(BaseModel):
    title: str
    url: str
    source_type: str = "paper"
    authors: list[str] = Field(default_factory=list)
    year: int | None = None
    doi_or_id: str = ""
    verification_status: str = "cataloged"
    epistemic_status: EpistemicStatus = EpistemicStatus.VERIFIED_OBSERVATION


class DatasetFeaturePayload(BaseModel):
    feature_name: str
    dtype: str
    unit: str = ""
    role: str = "input"  # input | target | latent | metadata
    valid_range: str = ""
    missing_rate: float = 0.0
    description: str = ""


class DatasetPayload(BaseModel):
    name: str
    domain: str
    url: str
    license: str
    access_method: str
    estimated_size_mb: float = 0.0
    sample_count: int | None = None
    limitations: str = ""
    features: list[DatasetFeaturePayload] = Field(default_factory=list)
    epistemic_status: EpistemicStatus = EpistemicStatus.VERIFIED_OBSERVATION


class OptimalDatasetSpec(BaseModel):
    problem_summary: str
    required_input_variables: list[str]
    required_target_variables: list[str]
    latent_variables: list[str] = Field(default_factory=list)
    physical_or_math_constraints: list[str] = Field(default_factory=list)
    units_and_ranges: dict[str, str] = Field(default_factory=dict)
    necessary_correlations: list[str] = Field(default_factory=list)
    missing_information: list[str] = Field(default_factory=list)
    measurement_uncertainty: str = ""
    sampling_requirements: str = ""
    rare_edge_cases: list[str] = Field(default_factory=list)
    evaluation_distribution: str = ""
    synthetic_generation_strategy: str = ""


class ClaimPayload(BaseModel):
    statement: str
    epistemic_status: EpistemicStatus = EpistemicStatus.UNVERIFIED_CLAIM
    confidence: float = Field(default=0.5, ge=0.0, le=1.0)


class EvidencePayload(BaseModel):
    summary: str
    stance: str = "supports"  # supports | contradicts | neutral
    strength: float = Field(default=0.6, ge=0.0, le=1.0)
    source_url: str = ""
    epistemic_status: EpistemicStatus = EpistemicStatus.VERIFIED_OBSERVATION


class MathModelPayload(BaseModel):
    name: str
    latex_formulation: str
    assumptions: list[str] = Field(default_factory=list)
    variables: dict[str, str] = Field(default_factory=dict)


class HypothesisPayload(BaseModel):
    title: str
    statement: str
    falsifiable_prediction: str
    epistemic_status: EpistemicStatus = EpistemicStatus.MODEL_HYPOTHESIS
    confidence: float = Field(default=0.6, ge=0.0, le=1.0)
    math_model: MathModelPayload | None = None


class ExperimentSpec(BaseModel):
    experiment_id: str
    research_domain: str
    title: str
    hypothesis: str
    independent_variables: list[str]
    dependent_variables: list[str]
    baseline: dict[str, Any]
    experimental_groups: list[str]
    validation: dict[str, Any]
    requirements: dict[str, Any] = Field(default_factory=dict)
    estimated_cost_usd: float = 0.0
    estimated_storage_mb: float = 100.0
    status: ExperimentStatus = ExperimentStatus.PROPOSED
    execution_approved: bool = False


class VerificationAssessment(BaseModel):
    target_type: str
    target_title: str
    verdict: str  # verified | partially_supported | refuted | insufficient_evidence
    epistemic_status: EpistemicStatus = EpistemicStatus.VERIFIED_OBSERVATION
    confidence: float = Field(default=0.7, ge=0.0, le=1.0)
    rationale: str
    identified_limitations: list[str] = Field(default_factory=list)


class ResearchGapPayload(BaseModel):
    title: str
    description: str
    missing_variables: list[str] = Field(default_factory=list)
    expected_information_gain: float = Field(default=0.7, ge=0.0, le=1.0)


class RelationshipPayload(BaseModel):
    subject_id: str
    subject_type: str
    predicate: RelationshipPredicate
    object_id: str
    object_type: str
    confidence: float = Field(default=0.8, ge=0.0, le=1.0)
    evidence_ids: list[str] = Field(default_factory=list)


class OpportunityScoreBreakdown(BaseModel):
    impact: float = Field(ge=0.0, le=10.0)
    novelty: float = Field(ge=0.0, le=10.0)
    feasibility: float = Field(ge=0.0, le=10.0)
    validation_potential: float = Field(ge=0.0, le=10.0)
    data_availability: float = Field(ge=0.0, le=10.0)
    computational_cost: float = Field(ge=0.0, le=10.0)
    uncertainty_risk: float = Field(ge=0.0, le=10.0)
    evidence_notes: dict[str, str] = Field(default_factory=dict)


class AgentContributionEnvelope(BaseModel):
    """Canonical structured JSON output emitted by every research agent."""

    agent_name: str
    stage: str
    formal_problem_definition: str = ""
    sources: list[SourcePayload] = Field(default_factory=list)
    datasets: list[DatasetPayload] = Field(default_factory=list)
    optimal_dataset_spec: OptimalDatasetSpec | None = None
    claims: list[ClaimPayload] = Field(default_factory=list)
    evidence: list[EvidencePayload] = Field(default_factory=list)
    hypotheses: list[HypothesisPayload] = Field(default_factory=list)
    experiments: list[ExperimentSpec] = Field(default_factory=list)
    verifications: list[VerificationAssessment] = Field(default_factory=list)
    research_gaps: list[ResearchGapPayload] = Field(default_factory=list)
    relationships: list[RelationshipPayload] = Field(default_factory=list)
    opportunity_assessment: OpportunityScoreBreakdown | None = None
    notes: str = ""
