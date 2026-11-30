"""Async persistent scheduler with concurrency limits, retries, checkpoints, and restart recovery."""

from __future__ import annotations

import asyncio
from collections.abc import Awaitable, Callable
from typing import Any

from orchestrator.core.budget_manager import BudgetManager
from orchestrator.core.task_graph import TaskGraph
from orchestrator.storage.database import DatabaseManager
from orchestrator.storage.models import TaskRecord


TaskHandler = Callable[[TaskRecord], Awaitable[dict[str, Any]]]


class OrchestratorScheduler:
    """Executes DAG tasks with persistent checkpoints and pause/resume/stop controls."""

    def __init__(
        self,
        db: DatabaseManager,
        budget_manager: BudgetManager,
        max_concurrency: int = 4,
        estimated_task_cost_usd: float = 0.0,
    ) -> None:
        self.db = db
        self.budget_manager = budget_manager
        self.task_graph = TaskGraph()
        self.max_concurrency = max_concurrency
        self.estimated_task_cost_usd = estimated_task_cost_usd
        self._semaphore = asyncio.Semaphore(max_concurrency)
        self.paused = False
        self.cancelled = False

    def pause(self) -> None:
        self.paused = True

    def resume(self) -> None:
        self.paused = False

    def cancel_all(self) -> None:
        self.cancelled = True

    def emergency_stop(self) -> None:
        self.cancelled = True
        self.budget_manager.trigger_emergency_stop()

    async def run_until_complete(
        self,
        handler: TaskHandler,
        question_id: str | None = None,
    ) -> dict[str, int]:
        """Execute ready tasks in topological waves until none remain or stopped."""
        completed_count = 0
        failed_count = 0

        while True:
            if self.cancelled or self.budget_manager.emergency_stop:
                break
            if self.paused:
                await asyncio.sleep(0.2)
                continue

            with self.db.session() as session:
                ready = self.task_graph.get_ready_tasks(session, question_id=question_id)
                ready_ids = [t.id for t in ready]

            if not ready_ids:
                break

            async def _run_one(task_id: str) -> bool:
                async with self._semaphore:
                    reserved = 0.0
                    with self.db.session() as sess:
                        task = sess.get(TaskRecord, task_id)
                        if task is None or task.status == "completed":
                            return True
                        reserved = self.budget_manager.reserve(sess, task.project_id, self.estimated_task_cost_usd)
                        task.status = "running"
                        task.attempts += 1
                        sess.flush()
                        task_snapshot = TaskRecord(
                            id=task.id,
                            project_id=task.project_id,
                            question_id=task.question_id,
                            stage=task.stage,
                            task_type=task.task_type,
                            idempotency_key=task.idempotency_key,
                            depends_on_json=list(task.depends_on_json or []),
                            payload_json=dict(task.payload_json or {}),
                            checkpoint_json=dict(task.checkpoint_json or {}),
                            status=task.status,
                            attempts=task.attempts,
                            max_attempts=task.max_attempts,
                        )

                    try:
                        checkpoint = await handler(task_snapshot)
                        with self.db.session() as sess:
                            task = sess.get(TaskRecord, task_id)
                            if task is not None:
                                task.status = "completed"
                                task.checkpoint_json = checkpoint
                                task.last_error = ""
                        return True
                    except Exception as exc:  # noqa: BLE001
                        with self.db.session() as sess:
                            task = sess.get(TaskRecord, task_id)
                            if task is not None:
                                task.last_error = str(exc)
                                if task.attempts >= task.max_attempts:
                                    task.status = "failed"
                                else:
                                    task.status = "pending"
                        return False
                    finally:
                        self.budget_manager.release(reserved)

            results = await asyncio.gather(*(_run_one(tid) for tid in ready_ids))
            completed_count += sum(1 for ok in results if ok)
            failed_count += sum(1 for ok in results if not ok)

        return {"completed": completed_count, "failed": failed_count}
