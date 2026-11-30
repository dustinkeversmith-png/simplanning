"""Persistent DAG task graph with idempotency keys and dependency resolution."""

from __future__ import annotations

from typing import Any
from sqlalchemy import select
from sqlalchemy.orm import Session

from orchestrator.storage.models import TaskRecord


class TaskGraph:
    """Manages persistent tasks and dependency readiness in the database."""

    def add_task(
        self,
        session: Session,
        project_id: str,
        question_id: str | None,
        stage: str,
        task_type: str,
        idempotency_key: str,
        depends_on: list[str] | None = None,
        payload: dict[str, Any] | None = None,
        max_attempts: int = 3,
    ) -> TaskRecord:
        existing = session.scalar(select(TaskRecord).where(TaskRecord.idempotency_key == idempotency_key))
        if existing is not None:
            return existing
        task = TaskRecord(
            project_id=project_id,
            question_id=question_id,
            stage=stage,
            task_type=task_type,
            idempotency_key=idempotency_key,
            depends_on_json=depends_on or [],
            payload_json=payload or {},
            status="pending",
            max_attempts=max_attempts,
        )
        session.add(task)
        session.flush()
        return task

    def get_ready_tasks(self, session: Session, question_id: str | None = None) -> list[TaskRecord]:
        stmt = select(TaskRecord).where(TaskRecord.status.in_(["pending", "running"]))
        if question_id:
            stmt = stmt.where(TaskRecord.question_id == question_id)
        candidates = list(session.scalars(stmt).all())

        all_tasks_stmt = select(TaskRecord.id, TaskRecord.status)
        if question_id:
            all_tasks_stmt = all_tasks_stmt.where(TaskRecord.question_id == question_id)
        status_map = {tid: st for tid, st in session.execute(all_tasks_stmt).all()}

        ready: list[TaskRecord] = []
        for task in candidates:
            if task.attempts >= task.max_attempts:
                continue
            deps = task.depends_on_json or []
            if all(status_map.get(dep_id) == "completed" for dep_id in deps):
                ready.append(task)
        return ready
