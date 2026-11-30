"""Global and per-project budget tracking and emergency stop enforcement."""

from __future__ import annotations

from sqlalchemy import func, select
from sqlalchemy.orm import Session

from orchestrator.storage.models import BudgetLedgerRecord, ResearchProject


class BudgetExceededError(RuntimeError):
    """Raised when global/project budget or emergency stop prevents execution."""


class BudgetManager:
    def __init__(self, global_budget_usd: float, emergency_stop: bool = False) -> None:
        self.global_budget_usd = global_budget_usd
        self.emergency_stop = emergency_stop
        self._reserved_usd: float = 0.0

    def trigger_emergency_stop(self) -> None:
        self.emergency_stop = True

    def clear_emergency_stop(self) -> None:
        self.emergency_stop = False

    def get_global_spend(self, session: Session) -> float:
        val = session.scalar(select(func.coalesce(func.sum(BudgetLedgerRecord.cost_usd), 0.0)))
        return float(val or 0.0)

    def get_project_spend(self, session: Session, project_id: str) -> float:
        val = session.scalar(
            select(func.coalesce(func.sum(BudgetLedgerRecord.cost_usd), 0.0)).where(
                BudgetLedgerRecord.project_id == project_id
            )
        )
        return float(val or 0.0)

    def get_total_tokens(self, session: Session, project_id: str | None = None) -> int:
        stmt = select(
            func.coalesce(func.sum(BudgetLedgerRecord.prompt_tokens + BudgetLedgerRecord.completion_tokens), 0)
        )
        if project_id:
            stmt = stmt.where(BudgetLedgerRecord.project_id == project_id)
        return int(session.scalar(stmt) or 0)

    def check_can_spend(self, session: Session, project_id: str, estimated_cost_usd: float = 0.0) -> None:
        if self.emergency_stop:
            raise BudgetExceededError("Emergency stop is active; execution halted.")
        global_spend = self.get_global_spend(session) + self._reserved_usd
        if global_spend + estimated_cost_usd > self.global_budget_usd:
            raise BudgetExceededError(
                f"Global budget exceeded: {global_spend:.4f} + {estimated_cost_usd:.4f} > {self.global_budget_usd:.4f}"
            )
        proj = session.get(ResearchProject, project_id)
        if proj is not None:
            proj_spend = self.get_project_spend(session, project_id) + self._reserved_usd
            if proj_spend + estimated_cost_usd > proj.budget_limit_usd:
                raise BudgetExceededError(
                    f"Project {project_id} budget exceeded: {proj_spend:.4f} + {estimated_cost_usd:.4f} > {proj.budget_limit_usd:.4f}"
                )

    def reserve(self, session: Session, project_id: str, estimated_cost_usd: float) -> float:
        """Reserve estimated cost for an in-flight task to prevent concurrent overspend."""
        self.check_can_spend(session, project_id, estimated_cost_usd)
        self._reserved_usd += max(0.0, estimated_cost_usd)
        return estimated_cost_usd

    def release(self, reserved_usd: float) -> None:
        self._reserved_usd = max(0.0, self._reserved_usd - max(0.0, reserved_usd))

    @staticmethod
    def resolve_effective_cost(
        provider_name: str,
        reported_cost_usd: float,
        prompt_tokens: int,
        completion_tokens: int,
        fallback_per_1m_usd: float = 5.0,
        min_unknown_live_usd: float = 0.05,
    ) -> float:
        """Never treat missing live-provider cost metadata as $0.00."""
        if provider_name == "mock":
            return 0.0
        if reported_cost_usd > 0.0:
            return float(reported_cost_usd)
        total_tokens = max(0, prompt_tokens) + max(0, completion_tokens)
        token_est = (total_tokens / 1_000_000.0) * fallback_per_1m_usd
        return round(max(min_unknown_live_usd, token_est), 6)

    def record_usage(
        self,
        session: Session,
        project_id: str,
        swarm_run_id: str | None,
        provider: str,
        model_name: str,
        prompt_tokens: int,
        completion_tokens: int,
        cost_usd: float,
        entry_type: str = "inference",
    ) -> BudgetLedgerRecord:
        rec = BudgetLedgerRecord(
            project_id=project_id,
            swarm_run_id=swarm_run_id,
            provider=provider,
            model_name=model_name,
            prompt_tokens=prompt_tokens,
            completion_tokens=completion_tokens,
            cost_usd=cost_usd,
            entry_type=entry_type,
        )
        session.add(rec)
        session.flush()
        return rec
