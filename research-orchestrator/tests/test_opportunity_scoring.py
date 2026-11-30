"""Tests for weighted research opportunity scoring."""

from orchestrator.research.opportunity_scoring import ScoringWeights, compute_opportunity_score
from orchestrator.schemas import OpportunityScoreBreakdown


def test_opportunity_scoring_bounds_and_ordering() -> None:
    high = OpportunityScoreBreakdown(
        impact=9.0,
        novelty=8.5,
        feasibility=8.5,
        validation_potential=9.0,
        data_availability=8.0,
        computational_cost=2.0,
        uncertainty_risk=2.0,
    )
    low = OpportunityScoreBreakdown(
        impact=4.0,
        novelty=4.0,
        feasibility=3.0,
        validation_potential=3.0,
        data_availability=2.0,
        computational_cost=9.0,
        uncertainty_risk=9.0,
    )
    s_high = compute_opportunity_score(high, ScoringWeights())
    s_low = compute_opportunity_score(low, ScoringWeights())
    assert 0.0 <= s_low < s_high <= 100.0
