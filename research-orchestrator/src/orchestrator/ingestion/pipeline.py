"""Centralized DB write gate: validates JSON, repairs or quarantines, archives artifacts, deduplicates."""

from __future__ import annotations

import json
import re
from typing import Any

from pydantic import ValidationError
from sqlalchemy import select
from sqlalchemy.orm import Session

from orchestrator.knowledge.graph import KnowledgeGraph
from orchestrator.policies.execution_policy import create_approval_request
from orchestrator.schemas import AgentContributionEnvelope, RelationshipPredicate
from orchestrator.storage.models import (
    ArtifactRecord,
    ClaimRecord,
    DatasetFeatureRecord,
    DatasetRecord,
    EvidenceRecord,
    ExperimentRecord,
    HypothesisRecord,
    LimitationRecord,
    MathematicalModelRecord,
    QuarantineRecord,
    ResearchGapRecord,
    SourceRecord,
)
from orchestrator.storage.object_storage import ObjectStore


def _repair_json_text(raw: str) -> str:
    """Strip markdown code fences and extract the outermost JSON object if present."""
    cleaned = raw.strip()
    fence_match = re.search(r"```(?:json)?\s*(\{.*\})\s*```", cleaned, flags=re.DOTALL)
    if fence_match:
        return fence_match.group(1)
    first = cleaned.find("{")
    last = cleaned.rfind("}")
    if first != -1 and last > first:
        return cleaned[first : last + 1]
    return cleaned

_STRENGTH_WORDS = {"very low": 0.1, "low": 0.25, "weak": 0.25, "moderate": 0.5, "medium": 0.5,
                   "high": 0.8, "strong": 0.8, "very high": 0.95}
_VALID_EPISTEMIC = {"model_hypothesis", "prediction", "unverified_claim"}


def _normalize_payload(obj: Any) -> Any:
    """Leniently coerce common LLM schema deviations. LLM output is never promoted to
    'verified_observation': unknown or self-declared 'verified' statuses become 'unverified_claim'."""
    if isinstance(obj, list):
        return [_normalize_payload(x) for x in obj]
    if not isinstance(obj, dict):
        return obj
    out: dict[str, Any] = {}
    for k, v in obj.items():
        if k == "strength" and isinstance(v, str):
            try:
                v = float(v)
            except ValueError:
                v = _STRENGTH_WORDS.get(v.strip().lower(), 0.5)
        elif k == "epistemic_status" and isinstance(v, str):
            v = v if v in _VALID_EPISTEMIC else "unverified_claim"
        elif k in ("experimental_groups", "independent_variables", "dependent_variables",
                   "control_variables", "baselines", "evaluation_metrics") and isinstance(v, list):
            v = [x if isinstance(x, str) else json.dumps(x, sort_keys=True) for x in v]
        else:
            v = _normalize_payload(v)
        out[k] = v
    return out


def _salvage_truncated_json(text: str) -> Any:
    """Best-effort repair of JSON cut off by an output-token cap: drop the incomplete tail
    back to the last clean element boundary and close any open brackets."""
    for cut in range(len(text), 0, -1):
        if text[cut - 1] not in ",}]":
            continue
        head = text[:cut].rstrip(",")
        stack: list[str] = []
        in_str = esc = False
        for ch in head:
            if in_str:
                if esc:
                    esc = False
                elif ch == "\\":
                    esc = True
                elif ch == '"':
                    in_str = False
            elif ch == '"':
                in_str = True
            elif ch in "{[":
                stack.append("}" if ch == "{" else "]")
            elif ch in "}]" and stack:
                stack.pop()
        if in_str:
            continue
        try:
            return json.loads(head + "".join(reversed(stack)))
        except ValueError:
            continue
    raise ValueError("unsalvageable JSON")


def _validate_with_coercion(text: str) -> "AgentContributionEnvelope":
    """Normalize, then repeatedly stringify values at paths pydantic says must be strings."""
    try:
        loaded = json.loads(text)
    except ValueError:
        loaded = _salvage_truncated_json(text)
    data = _normalize_payload(loaded)
    for _ in range(8):
        try:
            return AgentContributionEnvelope.model_validate(data)
        except ValidationError as exc:
            fixed = False
            # A required field missing inside a list item is typical of a truncated tail: drop the
            # incomplete item (highest index first) and keep the complete ones.
            drops = []
            for err in exc.errors():
                if err["type"] != "missing":
                    continue
                loc = list(err["loc"])
                for i, key in enumerate(loc):
                    if isinstance(key, int):
                        drops.append((tuple(loc[:i]), key))
                        break
            for prefix, idx in sorted(set(drops), key=lambda d: -d[1]):
                node = data
                try:
                    for key in prefix:
                        node = node[key]
                    del node[idx]
                    fixed = True
                except (KeyError, IndexError, TypeError):
                    pass
            for err in exc.errors():
                if err["type"] not in ("string_type", "float_parsing", "dict_type", "float_type", "int_type",
                                       "int_parsing", "list_type", "bool_type") and err.get("input") is not None:
                    continue
                node = data
                path = list(err["loc"])
                try:
                    for key in path[:-1]:
                        node = node[key]
                    val = node[path[-1]]
                    if val is None:
                        del node[path[-1]]  # null for an optional field: fall back to its default
                    elif err["type"] == "string_type":
                        node[path[-1]] = json.dumps(val, sort_keys=True)
                    elif err["type"] == "float_parsing":
                        node[path[-1]] = _STRENGTH_WORDS.get(str(val).strip().lower(), 0.5)
                    else:  # dict_type: wrap free text/list so the claim is kept, not dropped
                        node[path[-1]] = {"raw": val}
                    fixed = True
                except (KeyError, IndexError, TypeError):
                    pass
            if not fixed:
                raise
    return AgentContributionEnvelope.model_validate(data)


class IngestionPipeline:
    """Validates and persists structured agent outputs without giving agents raw DB credentials."""

    def __init__(self, object_store: ObjectStore) -> None:
        self.object_store = object_store
        self.graph = KnowledgeGraph()

    def archive_artifact(
        self,
        session: Session,
        project_id: str | None,
        payload_bytes: bytes,
        created_by: str,
        run_id: str,
        key_prefix: str = "agent_outputs",
        content_type: str = "application/json",
        metadata: dict[str, Any] | None = None,
    ) -> ArtifactRecord:
        sha256, obj_key, size_bytes = self.object_store.put_bytes(
            payload_bytes, key_prefix=key_prefix, content_type=content_type
        )
        existing = session.scalar(select(ArtifactRecord).where(ArtifactRecord.sha256 == sha256))
        if existing is not None:
            return existing
        art = ArtifactRecord(
            project_id=project_id,
            sha256=sha256,
            object_key=obj_key,
            backend=self.object_store.backend_name,
            content_type=content_type,
            size_bytes=size_bytes,
            metadata_json=metadata or {},
            created_by=created_by,
            run_id=run_id,
        )
        session.add(art)
        session.flush()
        return art

    def ingest_agent_output(
        self,
        session: Session,
        project_id: str,
        question_id: str,
        swarm_run_id: str,
        agent_name: str,
        raw_output: str,
    ) -> dict[str, Any]:
        """Validate, archive, deduplicate, and persist a single agent's structured contribution."""
        repaired = False
        try:
            envelope = AgentContributionEnvelope.model_validate_json(raw_output)
        except ValidationError:
            repaired_text = _repair_json_text(raw_output)
            try:
                envelope = _validate_with_coercion(repaired_text)
                repaired = True
            except (ValidationError, ValueError) as exc:
                quar = QuarantineRecord(
                    swarm_run_id=swarm_run_id,
                    agent_name=agent_name,
                    raw_payload=raw_output,
                    validation_error=str(exc),
                    repaired=False,
                )
                session.add(quar)
                session.flush()
                return {"status": "quarantined", "quarantine_id": quar.id, "repaired": False}

        artifact = self.archive_artifact(
            session=session,
            project_id=project_id,
            payload_bytes=raw_output.encode("utf-8"),
            created_by=agent_name,
            run_id=swarm_run_id,
            metadata={"stage": envelope.stage, "repaired": repaired},
        )

        counts = {
            "sources": 0,
            "datasets": 0,
            "claims": 0,
            "evidence": 0,
            "hypotheses": 0,
            "experiments": 0,
            "research_gaps": 0,
            "relationships": 0,
        }
        created_hypothesis_ids: list[str] = []
        created_evidence_ids: list[str] = []

        for src in envelope.sources:
            existing = session.scalar(select(SourceRecord).where(SourceRecord.url == src.url))
            if existing is None:
                rec = SourceRecord(
                    project_id=project_id,
                    title=src.title,
                    url=src.url,
                    source_type=src.source_type,
                    authors_json=src.authors,
                    year=src.year,
                    doi_or_id=src.doi_or_id,
                    verification_status=src.verification_status,
                    epistemic_status=src.epistemic_status.value,
                    created_by=agent_name,
                    run_id=swarm_run_id,
                )
                session.add(rec)
                session.flush()
                counts["sources"] += 1
                self.graph.add_edge(
                    session,
                    project_id,
                    question_id,
                    "question",
                    RelationshipPredicate.SUPPORTED_BY.value if hasattr(RelationshipPredicate, "SUPPORTED_BY") else RelationshipPredicate.REQUIRES.value,
                    rec.id,
                    "source",
                    0.85,
                    created_by=agent_name,
                    run_id=swarm_run_id,
                )

        for ds in envelope.datasets:
            existing = session.scalar(select(DatasetRecord).where(DatasetRecord.name == ds.name))
            if existing is None:
                rec = DatasetRecord(
                    project_id=project_id,
                    name=ds.name,
                    domain=ds.domain,
                    url=ds.url,
                    license=ds.license,
                    access_method=ds.access_method,
                    estimated_size_mb=ds.estimated_size_mb,
                    sample_count=ds.sample_count,
                    limitations=ds.limitations,
                    epistemic_status=ds.epistemic_status.value,
                    created_by=agent_name,
                    run_id=swarm_run_id,
                )
                session.add(rec)
                session.flush()
                for feat in ds.features:
                    session.add(
                        DatasetFeatureRecord(
                            dataset_id=rec.id,
                            feature_name=feat.feature_name,
                            dtype=feat.dtype,
                            unit=feat.unit,
                            role=feat.role,
                            valid_range=feat.valid_range,
                            missing_rate=feat.missing_rate,
                            description=feat.description,
                        )
                    )
                counts["datasets"] += 1
                self.graph.add_edge(
                    session,
                    project_id,
                    rec.id,
                    "dataset",
                    RelationshipPredicate.SUPPORTS.value,
                    question_id,
                    "question",
                    0.85,
                    created_by=agent_name,
                    run_id=swarm_run_id,
                )

        if envelope.optimal_dataset_spec is not None:
            self.archive_artifact(
                session=session,
                project_id=project_id,
                payload_bytes=json.dumps(envelope.optimal_dataset_spec.model_dump(), indent=2).encode("utf-8"),
                created_by=agent_name,
                run_id=swarm_run_id,
                key_prefix="optimal_datasets",
                metadata={"question_id": question_id},
            )

        for clm in envelope.claims:
            rec = ClaimRecord(
                project_id=project_id,
                question_id=question_id,
                statement=clm.statement,
                epistemic_status=clm.epistemic_status.value,
                confidence=clm.confidence,
                created_by=agent_name,
                run_id=swarm_run_id,
            )
            session.add(rec)
            session.flush()
            counts["claims"] += 1

        for ev in envelope.evidence:
            rec = EvidenceRecord(
                project_id=project_id,
                summary=ev.summary,
                stance=ev.stance,
                strength=ev.strength,
                epistemic_status=ev.epistemic_status.value,
                created_by=agent_name,
                run_id=swarm_run_id,
            )
            session.add(rec)
            session.flush()
            created_evidence_ids.append(rec.id)
            counts["evidence"] += 1

        for hyp in envelope.hypotheses:
            rec = HypothesisRecord(
                project_id=project_id,
                question_id=question_id,
                title=hyp.title,
                statement=hyp.statement,
                falsifiable_prediction=hyp.falsifiable_prediction,
                epistemic_status=hyp.epistemic_status.value,
                confidence=hyp.confidence,
                created_by=agent_name,
                run_id=swarm_run_id,
            )
            session.add(rec)
            session.flush()
            created_hypothesis_ids.append(rec.id)
            counts["hypotheses"] += 1
            if hyp.math_model is not None:
                session.add(
                    MathematicalModelRecord(
                        project_id=project_id,
                        hypothesis_id=rec.id,
                        name=hyp.math_model.name,
                        latex_formulation=hyp.math_model.latex_formulation,
                        assumptions_json=hyp.math_model.assumptions,
                        variables_json=hyp.math_model.variables,
                        created_by=agent_name,
                        run_id=swarm_run_id,
                    )
                )
            self.graph.add_edge(
                session,
                project_id,
                rec.id,
                "hypothesis",
                RelationshipPredicate.DERIVED_FROM.value,
                question_id,
                "question",
                hyp.confidence,
                created_by=agent_name,
                run_id=swarm_run_id,
            )

        for ver in envelope.verifications:
            target_hyp = session.scalar(
                select(HypothesisRecord).where(
                    HypothesisRecord.project_id == project_id,
                    HypothesisRecord.title == ver.target_title,
                )
            )
            if target_hyp is not None:
                target_hyp.verification_status = ver.verdict
                for lim_text in ver.identified_limitations:
                    session.add(
                        LimitationRecord(
                            project_id=project_id,
                            target_type="hypothesis",
                            target_id=target_hyp.id,
                            description=lim_text,
                            created_by=agent_name,
                            run_id=swarm_run_id,
                        )
                    )
                pred = (
                    RelationshipPredicate.CONTRADICTS.value
                    if ver.verdict == "refuted"
                    else RelationshipPredicate.SUPPORTS.value
                )
                for ev_id in created_evidence_ids:
                    self.graph.add_edge(
                        session,
                        project_id,
                        ev_id,
                        "evidence",
                        pred,
                        target_hyp.id,
                        "hypothesis",
                        ver.confidence,
                        evidence_ids=[ev_id],
                        created_by=agent_name,
                        run_id=swarm_run_id,
                    )

        for exp in envelope.experiments:
            linked_hyp = session.scalar(
                select(HypothesisRecord).where(
                    HypothesisRecord.project_id == project_id,
                    HypothesisRecord.title == exp.hypothesis,
                )
            )
            rec = ExperimentRecord(
                project_id=project_id,
                question_id=question_id,
                hypothesis_id=linked_hyp.id if linked_hyp else (created_hypothesis_ids[0] if created_hypothesis_ids else None),
                title=exp.title,
                spec_json=exp.model_dump(mode="json"),
                status="proposed",
                execution_approved=False,
                estimated_cost_usd=exp.estimated_cost_usd,
                estimated_storage_mb=exp.estimated_storage_mb,
                created_by=agent_name,
                run_id=swarm_run_id,
            )
            session.add(rec)
            session.flush()
            counts["experiments"] += 1
            if rec.hypothesis_id:
                self.graph.add_edge(
                    session,
                    project_id,
                    rec.hypothesis_id,
                    "hypothesis",
                    RelationshipPredicate.EVALUATED_BY.value,
                    rec.id,
                    "experiment",
                    0.85,
                    created_by=agent_name,
                    run_id=swarm_run_id,
                )
            create_approval_request(
                session=session,
                project_id=project_id,
                action_type="execute_experiment",
                target_id=rec.id,
                summary=f"Approve execution of proposed experiment '{exp.title}'",
                estimated_cost_usd=exp.estimated_cost_usd,
                estimated_storage_mb=exp.estimated_storage_mb,
            )

        for gap in envelope.research_gaps:
            rec = ResearchGapRecord(
                project_id=project_id,
                question_id=question_id,
                title=gap.title,
                description=gap.description,
                missing_variables_json=gap.missing_variables,
                expected_information_gain=gap.expected_information_gain,
                created_by=agent_name,
                run_id=swarm_run_id,
            )
            session.add(rec)
            session.flush()
            counts["research_gaps"] += 1

        for rel in envelope.relationships:
            self.graph.add_edge(
                session,
                project_id,
                rel.subject_id,
                rel.subject_type,
                rel.predicate.value,
                rel.object_id,
                rel.object_type,
                rel.confidence,
                evidence_ids=rel.evidence_ids,
                created_by=agent_name,
                run_id=swarm_run_id,
            )
            counts["relationships"] += 1

        return {
            "status": "ingested",
            "artifact_id": artifact.id,
            "repaired": repaired,
            "counts": counts,
            "envelope": envelope.model_dump(mode="json"),
        }
