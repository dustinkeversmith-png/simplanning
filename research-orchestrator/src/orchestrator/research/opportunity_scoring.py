"""Configurable weighted research opportunity scoring function."""

from __future__ import annotations

from dataclasses import dataclass

from orchestrator.schemas import OpportunityScoreBreakdown


@dataclass(frozen=True)
class ScoringWeights:
    impact: float = 0.25
    novelty: float = 0.18
    feasibility: float = 0.18
    validation_potential: float = 0.20
    data_availability: float = 0.19
    computational_cost: float = 0.12
    uncertainty_risk: float = 0.10


def compute_opportunity_score(
    breakdown: OpportunityScoreBreakdown,
    weights: ScoringWeights | None = None,
) -> float:
    """Compute S = w_I*I + w_N*N + w_F*F + w_V*V + w_D*D - w_C*C - w_R*R, normalized to [0, 100]."""
    w = weights or ScoringWeights()
    pos_max = (w.impact + w.novelty + w.feasibility + w.validation_potential + w.data_availability) * 10.0
    raw = (
        w.impact * breakdown.impact
        + w.novelty * breakdown.novelty
        + w.feasibility * breakdown.feasibility
        + w.validation_potential * breakdown.validation_potential
        + w.data_availability * breakdown.data_availability
        - w.computational_cost * breakdown.computational_cost
        - w.uncertainty_risk * breakdown.uncertainty_risk
    )
    if pos_max <= 0:
        return 0.0
    normalized = max(0.0, min(100.0, (raw / pos_max) * 100.0))
    return round(normalized, 2)
