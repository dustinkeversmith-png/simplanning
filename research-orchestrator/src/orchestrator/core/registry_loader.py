"""YAML registry loader for domains, data sources, agents, swarms, and model tiers."""

from __future__ import annotations

from pathlib import Path
from typing import Any
import yaml


class RegistryLoader:
    def __init__(self, registries_dir: Path) -> None:
        self.registries_dir = Path(registries_dir)
        self._cache: dict[str, dict[str, Any]] = {}

    def _load(self, filename: str, root_key: str) -> dict[str, Any]:
        if filename not in self._cache:
            path = self.registries_dir / filename
            data = yaml.safe_load(path.read_text(encoding="utf-8")) or {}
            self._cache[filename] = data.get(root_key, {})
        return self._cache[filename]

    def domains(self) -> dict[str, Any]:
        return self._load("research_domains.yaml", "domains")

    def data_sources(self) -> dict[str, Any]:
        return self._load("data_sources.yaml", "sources")

    def agents(self) -> dict[str, Any]:
        return self._load("agents.yaml", "agents")

    def swarms(self) -> dict[str, Any]:
        return self._load("swarms.yaml", "swarms")

    def model_tiers(self) -> dict[str, Any]:
        return self._load("models.yaml", "tiers")

    def resolve_model_for_tier(self, tier: str, available_models: list[dict[str, Any]] | None = None) -> str:
        tier_cfg = self.model_tiers().get(tier, {})
        preferred = tier_cfg.get("preferred_models", ["mock/medium"])
        if not available_models:
            return preferred[0]
        avail_ids = {str(m.get("id") or m.get("model_name") or "") for m in available_models}
        for candidate in preferred:
            if candidate in avail_ids:
                return candidate
        return preferred[0]  # never fall back to an arbitrary listed model
