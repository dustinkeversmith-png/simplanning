# Frontier Computational Research — Morning Report
Generated: 2026-11-30T07:05:55.014894+00:00

## Executive Summary
- **Questions Processed:** 4 (4 completed)
- **Swarm Runs:** 24 | **Total Tokens:** 44,800 | **Reported Cost:** $0.0000 / $5.00
- **Knowledge Graph:** 6 sources, 3 datasets, 8 hypotheses, 8 proposed experiments, 8 research gaps, 37 relationship edges
- **Object Storage:** 98.5 KB | **Quarantined Outputs:** 0 | **Pending Approvals:** 8

## Ranked Research Opportunities
| Rank | Track | Domain | Score | Status | Question |
| :---: | :--- | :--- | :---: | :---: | :--- |
| 1 | Track 2: Physical, Materials & Quantum Discovery | `materials_science` | **76.69** | completed | Predict inorganic crystal synthesizability using precursor feasibility and competing-phase... |
| 2 | Track 1: Systems, Security & AI Reliability | `defensive_cybersecurity` | **76.69** | completed | How can behavioral execution traces and semantic call-graphs of large codebases be compres... |
| 3 | Track 2: Physical, Materials & Quantum Discovery | `materials_science` | **76.69** | completed | Does incorporating precursor availability and competing-phase thermodynamics improve out-o... |
| 4 | Track 3: Computational Biology & Distributed Research Infra | `computational_biology` | **76.69** | completed | How can PBPK models (PK-Sim/OSP) be coupled with Tox21/CompTox assay priors to quantify ca... |

## Discovered Datasets & Verified Sources
- **Dataset `materials_science_reference_benchmark_v1`** (`materials_science`, License: `CC-BY-4.0`, ~145.0 MB) — https://huggingface.co/datasets?search=materials_science
- **Dataset `defensive_cybersecurity_reference_benchmark_v1`** (`defensive_cybersecurity`, License: `CC-BY-4.0`, ~145.0 MB) — https://huggingface.co/datasets?search=defensive_cybersecurity
- **Dataset `computational_biology_reference_benchmark_v1`** (`computational_biology`, License: `CC-BY-4.0`, ~145.0 MB) — https://huggingface.co/datasets?search=computational_biology
- **Source:** [OpenAlex Benchmark Survey for materials_science](https://openalex.org/works?search=materials_science) (`verified`)
- **Source:** [Primary Domain Reference Repository (materials_science)](https://zenodo.org/search?q=materials_science) (`verified`)
- **Source:** [OpenAlex Benchmark Survey for defensive_cybersecurity](https://openalex.org/works?search=defensive_cybersecurity) (`verified`)
- **Source:** [Primary Domain Reference Repository (defensive_cybersecurity)](https://zenodo.org/search?q=defensive_cybersecurity) (`verified`)
- **Source:** [OpenAlex Benchmark Survey for computational_biology](https://openalex.org/works?search=computational_biology) (`verified`)
- **Source:** [Primary Domain Reference Repository (computational_biology)](https://zenodo.org/search?q=computational_biology) (`verified`)

## Falsifiable Hypotheses & Proposed Experiments (Awaiting Approval)
- **Hypothesis:** Constraint-Coupled Surrogate Hypothesis (materials_science) (`model_hypothesis`, verdict: `partially_supported`, confidence: 0.74)
  - *Prediction:* On an out-of-distribution holdout split, PR-AUC increases by >= 0.06 and ECE decreases by >= 20% compared to unconstrained baselines.
- **Hypothesis:** Constraint-Coupled Surrogate Hypothesis (materials_science) (`model_hypothesis`, verdict: `pending`, confidence: 0.74)
  - *Prediction:* On an out-of-distribution holdout split, PR-AUC increases by >= 0.06 and ECE decreases by >= 20% compared to unconstrained baselines.
- **Hypothesis:** Constraint-Coupled Surrogate Hypothesis (defensive_cybersecurity) (`model_hypothesis`, verdict: `partially_supported`, confidence: 0.74)
  - *Prediction:* On an out-of-distribution holdout split, PR-AUC increases by >= 0.06 and ECE decreases by >= 20% compared to unconstrained baselines.
- **Hypothesis:** Constraint-Coupled Surrogate Hypothesis (defensive_cybersecurity) (`model_hypothesis`, verdict: `pending`, confidence: 0.74)
  - *Prediction:* On an out-of-distribution holdout split, PR-AUC increases by >= 0.06 and ECE decreases by >= 20% compared to unconstrained baselines.
- **Hypothesis:** Constraint-Coupled Surrogate Hypothesis (materials_science) (`model_hypothesis`, verdict: `partially_supported`, confidence: 0.74)
  - *Prediction:* On an out-of-distribution holdout split, PR-AUC increases by >= 0.06 and ECE decreases by >= 20% compared to unconstrained baselines.
- **Hypothesis:** Constraint-Coupled Surrogate Hypothesis (materials_science) (`model_hypothesis`, verdict: `pending`, confidence: 0.74)
  - *Prediction:* On an out-of-distribution holdout split, PR-AUC increases by >= 0.06 and ECE decreases by >= 20% compared to unconstrained baselines.
- **Hypothesis:** Constraint-Coupled Surrogate Hypothesis (computational_biology) (`model_hypothesis`, verdict: `partially_supported`, confidence: 0.74)
  - *Prediction:* On an out-of-distribution holdout split, PR-AUC increases by >= 0.06 and ECE decreases by >= 20% compared to unconstrained baselines.
- **Hypothesis:** Constraint-Coupled Surrogate Hypothesis (computational_biology) (`model_hypothesis`, verdict: `pending`, confidence: 0.74)
  - *Prediction:* On an out-of-distribution holdout split, PR-AUC increases by >= 0.06 and ECE decreases by >= 20% compared to unconstrained baselines.
- **Proposed Experiment:** Family-Holdout Ablation for materials_science (`status=proposed`, `approved=False`, est. $0.25, 180 MB)
- **Proposed Experiment:** Family-Holdout Ablation for materials_science (`status=proposed`, `approved=False`, est. $0.25, 180 MB)
- **Proposed Experiment:** Family-Holdout Ablation for defensive_cybersecurity (`status=proposed`, `approved=False`, est. $0.25, 180 MB)
- **Proposed Experiment:** Family-Holdout Ablation for defensive_cybersecurity (`status=proposed`, `approved=False`, est. $0.25, 180 MB)
- **Proposed Experiment:** Family-Holdout Ablation for materials_science (`status=proposed`, `approved=False`, est. $0.25, 180 MB)
- **Proposed Experiment:** Family-Holdout Ablation for materials_science (`status=proposed`, `approved=False`, est. $0.25, 180 MB)
- **Proposed Experiment:** Family-Holdout Ablation for computational_biology (`status=proposed`, `approved=False`, est. $0.25, 180 MB)
- **Proposed Experiment:** Family-Holdout Ablation for computational_biology (`status=proposed`, `approved=False`, est. $0.25, 180 MB)

## Identified Research Gaps
- **Missing negative/failed outcome records in materials_science** (EIG: 0.86) — Public benchmarks under-report failed runs, biasing classifiers toward over-optimistic predictions.
- **Missing negative/failed outcome records in materials_science** (EIG: 0.86) — Public benchmarks under-report failed runs, biasing classifiers toward over-optimistic predictions.
- **Missing negative/failed outcome records in defensive_cybersecurity** (EIG: 0.86) — Public benchmarks under-report failed runs, biasing classifiers toward over-optimistic predictions.
- **Missing negative/failed outcome records in defensive_cybersecurity** (EIG: 0.86) — Public benchmarks under-report failed runs, biasing classifiers toward over-optimistic predictions.
- **Missing negative/failed outcome records in materials_science** (EIG: 0.86) — Public benchmarks under-report failed runs, biasing classifiers toward over-optimistic predictions.
- **Missing negative/failed outcome records in materials_science** (EIG: 0.86) — Public benchmarks under-report failed runs, biasing classifiers toward over-optimistic predictions.
- **Missing negative/failed outcome records in computational_biology** (EIG: 0.86) — Public benchmarks under-report failed runs, biasing classifiers toward over-optimistic predictions.
- **Missing negative/failed outcome records in computational_biology** (EIG: 0.86) — Public benchmarks under-report failed runs, biasing classifiers toward over-optimistic predictions.
