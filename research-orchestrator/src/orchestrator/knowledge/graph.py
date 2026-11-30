"""Typed relationship graph and multi-hop provenance traversal."""

from __future__ import annotations

from collections import deque
from typing import Any

from sqlalchemy import or_, select
from sqlalchemy.orm import Session

from orchestrator.storage.models import RelationshipRecord


class KnowledgeGraph:
    """Manages typed edges between research entities and multi-hop neighborhood queries."""

    def add_edge(
        self,
        session: Session,
        project_id: str,
        subject_id: str,
        subject_type: str,
        predicate: str,
        object_id: str,
        object_type: str,
        confidence: float = 0.8,
        evidence_ids: list[str] | None = None,
        created_by: str = "orchestrator",
        run_id: str = "system",
    ) -> RelationshipRecord:
        existing = session.scalar(
            select(RelationshipRecord).where(
                RelationshipRecord.project_id == project_id,
                RelationshipRecord.subject_id == subject_id,
                RelationshipRecord.predicate == predicate,
                RelationshipRecord.object_id == object_id,
            )
        )
        if existing is not None:
            return existing

        edge = RelationshipRecord(
            project_id=project_id,
            subject_id=subject_id,
            subject_type=subject_type,
            predicate=predicate,
            object_id=object_id,
            object_type=object_type,
            confidence=confidence,
            evidence_ids_json=evidence_ids or [],
            created_by=created_by,
            run_id=run_id,
        )
        session.add(edge)
        session.flush()
        return edge

    def traverse(self, session: Session, root_id: str, max_depth: int = 2) -> dict[str, Any]:
        visited: set[str] = {root_id}
        queue: deque[tuple[str, int]] = deque([(root_id, 0)])
        edges: list[dict[str, Any]] = []
        seen_edge_ids: set[str] = set()

        while queue:
            node_id, depth = queue.popleft()
            if depth >= max_depth:
                continue
            rows = session.scalars(
                select(RelationshipRecord).where(
                    or_(RelationshipRecord.subject_id == node_id, RelationshipRecord.object_id == node_id)
                )
            ).all()
            for r in rows:
                if r.id not in seen_edge_ids:
                    seen_edge_ids.add(r.id)
                    edges.append(
                        {
                            "id": r.id,
                            "subject_id": r.subject_id,
                            "subject_type": r.subject_type,
                            "predicate": r.predicate,
                            "object_id": r.object_id,
                            "object_type": r.object_type,
                            "confidence": r.confidence,
                            "created_by": r.created_by,
                            "run_id": r.run_id,
                        }
                    )
                for nxt in (r.subject_id, r.object_id):
                    if nxt not in visited:
                        visited.add(nxt)
                        queue.append((nxt, depth + 1))

        return {"root_id": root_id, "nodes": sorted(visited), "edges": edges}
