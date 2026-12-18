# Frontier Edge Discovery: Macro-Landscape Map

An automated literature-telemetry pipeline plus an analyst synthesis layer. Together they map four frontier technology domains:

1. Advanced climate materials & radical remediation (radiative-cooling photonics, PFAS / C-F cleavage, supercritical systems)
2. Domain-native & non-von-Neumann computing (thermodynamic/probabilistic, Ising, photonic, analog in-memory, neuromorphic)
3. Physical AI & real-time cyber-physical systems (learned simulators, event sensing, deterministic control, VLA)
4. Edge defense & physical hardware security (side-channel and fault resistance of ML-KEM / ML-DSA, RISC-V, neuromorphic tamper sensing)

## Deliverables

| File | Contents |
|---|---|
| [`GLOBAL_FRONTIER_BREAKTHROUGHS.md`](GLOBAL_FRONTIER_BREAKTHROUGHS.md) | Master executive report: ranked breakthrough vectors, saturation map, bridges, graph analytics, data-vs-narrative audit |
| [`01_climate_materials_and_remediation_landscape.md`](01_climate_materials_and_remediation_landscape.md) | Domain dossier |
| [`02_non_von_neumann_and_physics_computing_landscape.md`](02_non_von_neumann_and_physics_computing_landscape.md) | Domain dossier |
| [`03_physical_ai_and_spatial_systems_landscape.md`](03_physical_ai_and_spatial_systems_landscape.md) | Domain dossier |
| [`04_edge_hardware_security_and_pqc_landscape.md`](04_edge_hardware_security_and_pqc_landscape.md) | Domain dossier |
| [`macro_research_graph.json`](macro_research_graph.json) | networkx node-link knowledge graph (domains, sub-themes, concepts, co-occurrence edges, papers, gaps, bridges, vectors) |
| `data/landscape_metrics.json` | All measured telemetry (growth series, concept pairs, bridges, limitation sentences, full-text probes) |
| `data/raw/*_papers.json` | Raw sampled arXiv records (title, abstract, year, categories, authors) |
| `data/raw/arxiv_counts.json` | Cache of every arXiv hit-count query (makes re-runs resumable) |
| `logs/` | Run logs |

## Pipeline

```
macro_landscape_mapper.py        -> data/  (arXiv sampling + volume telemetry + limitation mining + PDF probes)
frontier_knowledge.py            -> analyst layer (consensus, gaps, bridges, falsifiable vectors, scores)
compile_frontier_synthesis.py    -> graph + 4 dossiers + global report (claims auto-checked against data)
```

## Reproduce

```bash
pip install -q arxiv pymupdf networkx requests
python3 macro_landscape_mapper.py > logs/mapper_run.log 2>&1
python3 compile_frontier_synthesis.py
```

Delete `data/raw/arxiv_counts.json` and `data/raw/*_papers.json` to force a fresh crawl. Otherwise cached results are reused.

## Interpretation caveats

- Counts come from arXiv keyword search. They measure **attention, not progress**, they miss synonyms, and they under-index chemistry and environmental engineering.
- Feasibility and impact scores are explicit analyst judgments. White-space bonuses and SUPPORTED/MIXED/CHALLENGED verdicts are computed mechanically from the data.

## Deep edge-case pass (`deep_edge_dossier.py`)

A second pass investigates five edge cases from the first run against **Semantic Scholar (journal-wide) plus arXiv**, with relevance filtering, regex extraction of quantitative claims (reflectance, trace counts, latency, degradation vs. defluorination), and open-access full-text reading.

| File | Contents |
|---|---|
| [`ACTIONABLE_LAB_PROTOCOLS.md`](ACTIONABLE_LAB_PROTOCOLS.md) | Experimental protocols, rigs, procedures and kill criteria for all five cases |
| [`dossiers/`](dossiers/) | Five long-form dossiers with mechanical verdicts on each catalog claim |
| `data/edge_cases_deep_graph.json` | networkx node-link graph (cases, probes, verdicts, contradictions, hypotheses, protocols, papers) |
| `data/edge_cases_analysis.json` | Aggregated measured statistics |
| `data/edge_raw/` | Raw corpora and the Semantic Scholar/arXiv query cache |
| `edge_case_knowledge.py`, `edge_case_render.py` | Analyst layer (prior art, contradictions, hypotheses, protocols) and renderer |

```bash
python3 deep_edge_dossier.py            # fetch (cached) + analyse + render
python3 deep_edge_dossier.py --render   # re-analyse and re-render from cache
```

## Repository status note

The pipeline scripts referenced above (`macro_landscape_mapper.py`, `deep_edge_dossier.py`, etc.) and the `research-orchestrator/` package are not present on this branch. They were removed in commit `7ca64df` ("new environment"). `data/` is git-ignored, so generated datasets are not tracked either. Check out `b361911` or earlier to recover the code.
