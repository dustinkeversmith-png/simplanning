import json

from orchestrator.ingestion.pipeline import _salvage_truncated_json


def test_salvage_truncated_json_keeps_complete_items():
    full = json.dumps({"sources": [{"title": "a"}, {"title": "b"}, {"title": "third item"}]})
    cut = full[: full.index("third") + 3]  # cut inside the last string
    data = _salvage_truncated_json(cut)
    assert [s["title"] for s in data["sources"]] == ["a", "b"]
