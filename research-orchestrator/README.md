# Frontier Computational Research Orchestrator

A modular, provider-agnostic distributed scientific research engine that turns inference budgets into a persistent, provenance-tracked research knowledge graph (`Problems -> Evidence -> Hypotheses -> Experiments -> Results`).

## Quickstart (using `..\sim_env`)

```powershell
cd D:\Obsidian\Vaults\Projects\Sectors\Simplanning\research-orchestrator

# 1. Initialize database
..\sim_env\Scripts\python.exe -m orchestrator.cli init-db

# 2. Run bounded pilot (uses MockProvider by default, $0.00 real spend)
..\sim_env\Scripts\python.exe -m orchestrator.cli run-pilot --domain materials_science --question "Predict inorganic crystal synthesizability using precursor feasibility and competing-phase thermodynamics."

# 3. Inspect persisted state (survives restarts)
..\sim_env\Scripts\python.exe -m orchestrator.cli status

# 4. Launch dashboard & API (http://127.0.0.1:8080)
..\sim_env\Scripts\python.exe -m orchestrator.cli serve --port 8080

# 5. Run test suite
..\sim_env\Scripts\pytest.exe -v
```

## Architecture
- `src/orchestrator/providers/`: `MockProvider`, `SwarmsCloudProvider` (`POST /v1/swarm/completions`), `OpenRouterProvider` (`GET /models`, `POST /chat/completions`).
- `src/orchestrator/core/`: Persistent DAG `TaskGraph`, async `OrchestratorScheduler` (concurrency limits, retries, checkpoints, restart recovery), `BudgetManager`, `RegistryLoader`.
- `src/orchestrator/ingestion/`: Centralized DB write gate with JSON repair, `quarantine_records` fallback, SHA-256 `ObjectStore` archival, and deduplication.
- `src/orchestrator/knowledge/`: Typed relationship graph (`supports`, `contradicts`, `evaluated_by`, `derived_from`, etc.) with multi-hop provenance traversal.
- `src/orchestrator/research/`: Opportunity scoring ($S = w_I I + w_N N + w_F F + w_V V + w_D D - w_C C - w_R R$) and end-to-end 6-stage scientific pipeline.
- `registries/`: YAML configurations for 6 research domains, 24 data sources, 13 agent definitions, 10 swarm workflows, and model tiers.
- `migrations/001_initial_schema.sql`: Supabase/PostgreSQL DDL for all 24 normalized tables.
