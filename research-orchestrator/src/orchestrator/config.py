"""Runtime configuration via pydantic-settings."""

from __future__ import annotations

from pathlib import Path
from pydantic_settings import BaseSettings, SettingsConfigDict


def _default_base_dir() -> Path:
    return Path(__file__).resolve().parents[2]


class OrchestratorSettings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )

    base_dir: Path = _default_base_dir()
    database_url: str = "sqlite:///./data/orchestrator.db"

    object_store_backend: str = "local"  # "local" | "r2"
    local_object_store_dir: str = "./data/objects"

    r2_account_id: str = ""
    r2_access_key_id: str = ""
    r2_secret_access_key: str = ""
    r2_bucket_name: str = "simplanning-research"

    default_provider: str = "mock"  # "mock" | "swarms_cloud" | "openrouter"
    swarms_api_key: str = ""
    swarms_base_url: str = "https://api.swarms.world"
    openrouter_api_key: str = ""
    openrouter_base_url: str = "https://openrouter.ai/api/v1"

    max_concurrency: int = 4
    request_timeout_seconds: float = 600.0
    max_retries: int = 3
    global_budget_usd: float = 5.00
    default_project_budget_usd: float = 1.50
    estimated_cost_per_live_task_usd: float = 0.10
    enable_live_retrieval: bool = True
    emergency_stop: bool = False

    @property
    def registries_dir(self) -> Path:
        return self.base_dir / "registries"

    @property
    def resolved_object_store_dir(self) -> Path:
        p = Path(self.local_object_store_dir)
        return p if p.is_absolute() else (self.base_dir / p)
