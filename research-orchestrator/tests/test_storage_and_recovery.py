"""Tests for SHA-256 object storage deduplication, quarantine fallback, and DB restart recovery."""

from pathlib import Path

from orchestrator.ingestion.pipeline import IngestionPipeline
from orchestrator.storage.database import DatabaseManager
from orchestrator.storage.models import QuarantineRecord, ResearchProject, ResearchQuestion
from orchestrator.storage.object_storage import LocalObjectStore


def test_object_store_deduplicates_sha256(tmp_path: Path) -> None:
    store = LocalObjectStore(tmp_path / "objects")
    h1, k1, sz1 = store.put_bytes(b'{"hello": "world"}')
    h2, k2, sz2 = store.put_bytes(b'{"hello": "world"}')
    assert h1 == h2
    assert k1 == k2
    assert sz1 == sz2
    assert store.get_bytes(k1) == b'{"hello": "world"}'


def test_quarantine_invalid_json_and_restart_persistence(tmp_path: Path) -> None:
    db_url = f"sqlite:///{tmp_path / 'test.db'}"
    db = DatabaseManager(db_url)
    db.init_schema()
    store = LocalObjectStore(tmp_path / "objects")
    ing = IngestionPipeline(store)

    with db.session() as s:
        p = ResearchProject(title="Test", domain="materials_science", objective="obj")
        s.add(p)
        s.flush()
        q = ResearchQuestion(project_id=p.id, domain="materials_science", question_text="test q")
        s.add(q)
        s.flush()
        res = ing.ingest_agent_output(s, p.id, q.id, "swrun_1", "BadAgent", "not valid json {{{")
        assert res["status"] == "quarantined"
        pid = p.id
    db.close()

    # Reopen DB in a fresh manager to verify persistence
    db2 = DatabaseManager(db_url)
    with db2.session() as s2:
        assert s2.get(ResearchProject, pid) is not None
        assert s2.query(QuarantineRecord).count() == 1
    db2.close()
