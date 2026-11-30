from pathlib import Path

import yaml

REG = Path(__file__).resolve().parents[1] / "registries" / "models.yaml"


def test_every_tier_leads_with_a_model_verified_to_answer_under_the_token_cap():
    """Opus returned empty content under the ~1000-token cap needed for Swarms' 30s window."""
    tiers = yaml.safe_load(REG.read_text())["tiers"]
    for name, cfg in tiers.items():
        assert "haiku" in cfg["preferred_models"][0], name
