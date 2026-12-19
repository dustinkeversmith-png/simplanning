# Archived: the automated pipeline

The current documents were generated in Nov 2026 by an automated literature pipeline. That code was removed from the repo in commit `7ca64df` when the project moved to a plain research-HQ format. To recover it, check out `b361911` or earlier.

| Script (removed) | Produced |
|---|---|
| `macro_landscape_mapper.py`, `frontier_knowledge.py`, `compile_frontier_synthesis.py` | The four domain `landscape.md` files, `syntheses/global-frontier-report.md` §1-9, and `macro_research_graph.json` |
| `deep_edge_dossier.py`, `edge_case_knowledge.py`, `edge_case_render.py` | The five edge-case dossiers and protocols (climate, computing, physical-ai and security paths) |
| `deep_physics_frontier.py` | The five physical-sciences dossiers (energy-systems paths + analog photonic PDE solvers) and report §10 |
| `research-orchestrator/` | Orchestration layer (providers, budgets, retrieval chaining) |

Generated datasets under `data/` (raw corpora, query caches, `landscape_metrics.json`, `edge_cases_deep_graph.json`, `master_physics_graph.json`) were git-ignored and are **not** in the repo. Provenance lines in the documents still name these files; treat those lines as history.

## Contents of `archive/`

- `macro_research_graph.json`: networkx node-link graph (409 nodes, 790 edges: domains, sub-themes, concepts, papers, gaps, bridges, vectors)
- `logs/`: the original run logs for the three passes
