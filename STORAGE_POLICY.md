# Research Data & Simulation Storage Policy

This workspace (`Simplanning`) uses a **4-tier storage architecture** designed to separate versioned code, structured ML/simulation datasets, raw object blobs, and long-term citable archives while minimizing egress and storage costs.

---

## 1. Tiered Storage Policy

| Tier | Provider / Target | What Belongs Here | Max Size / Limits | Versioning & Access |
| :--- | :--- | :--- | :--- | :--- |
| **Tier 1 — Code & Configs** | **GitHub** (`dustinkeversmith-png/simplanning`, private) | Source code, simulation scripts, `.gitignore`, `STORAGE_POLICY.md`, small manifests/configs (<10 MB). **Never commit** `.env`, `sim_env/`, `tools/`, or large data. | < 100 MB/file (keep < 10 MB) | Git commits, branches, GitHub Releases |
| **Tier 2 — Structured & ML Datasets** | **Hugging Face Datasets** (`dustinkeversmith/simplanning-datasets`, private) | Processed tabular/simulation datasets (`.parquet`, `.arrow`, `.csv`, `.hdf5`), PK-Sim `.pkml` model snapshots, benchmark suites, and training/eval splits. | Generous Xet/LFS-backed repo storage (free private repos) | Git-like dataset commits, streaming via `datasets` & `huggingface_hub` |
| **Tier 3 — Raw Object & Artifact Storage** | **Cloudflare R2** (S3-compatible) | Unstructured raw simulation outputs, large binary artifacts, intermediate checkpoints, logs, and asset bundles. | **10 GB/mo free**, **\$0 egress**; \$0.015/GB-mo after | S3 API via `boto3`, bucket lifecycle policies |
| **Tier 4 — Archival & Citable DOIs** | **Zenodo** / **OSF** | Final published datasets, supplementary simulation packages, and reproducible paper artifacts requiring persistent DOIs. | Zenodo: 50 GB/record free; OSF: 5 GB private / 50 GB public free | Immutable DOI snapshots |

### Hugging Face Dataset Directory Convention (`dustinkeversmith/simplanning-datasets`)
- `raw/` — Immutable raw inputs (small/medium) or manifest pointers to Cloudflare R2 keys.
- `processed/parquet/` — Cleaned, schema-validated Parquet tables for fast columnar queries (`polars`, `pyarrow`, `datasets`).
- `simulations/pkml/` — Versioned Open Systems Pharmacology (PK-Sim / MoBi) `.pkml` models and parameter tables.
- `benchmarks/` — Evaluation suites, solver benchmarks, and reference trajectories.

---

## 2. Free & Semi-Paid Online Storage Options for Research

| Platform | Free Tier | Paid / Semi-Paid Pricing | Egress Fees | Versioning / DOI | Best Research Use Case |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Hugging Face Datasets** | Unlimited public & free private dataset repos (Xet/LFS-backed) | Pro (\$9/mo) for higher limits & compute perks | \$0 | Git commits + tags | Structured ML/simulation datasets, Parquet streaming, model/data cards |
| **Cloudflare R2** | **10 GB/mo** storage, 1M Class A / 10M Class B ops | **\$0.015/GB-mo** | **\$0 (Zero egress)** | Object versioning | Raw simulation outputs, large artifacts, S3-compatible pipelines |
| **Backblaze B2** | **10 GB** free | **\$6/TB-mo** (\$0.006/GB-mo) | Free up to 3x stored data/mo (or \$0 via Cloudflare) | Object versioning | Cheap bulk cold/warm backups & large binary archives |
| **Zenodo** (CERN) | **50 GB per record** (unlimited records) | Free (publicly funded) | \$0 | **Mints DOI**, versioned | Final published datasets, supplementary simulation archives |
| **OSF (Open Science Framework)** | **5 GB** private / **50 GB** public per project | Free | \$0 | **Mints DOI**, GitHub/Drive/S3 integrations | Pre-registrations, collaborative lab workspaces, project linking |
| **Figshare** | **20 GB** private storage | Institutional / paid plans | \$0 | **Mints DOI**, versioned | Figures, media, tabular supplementary files |
| **Harvard Dataverse** | **1 TB** per dataset (2.5 GB/file default) | Free for academic/open data | \$0 | **Mints DOI**, versioned | Social/life sciences tabular data & replication packages |
| **Dryad** | Free for affiliated institutions | \$150/submission (unaffiliated) | \$0 | **Mints DOI** (curated) | Peer-reviewed journal data publications |
| **Mendeley Data** | **10 GB** per dataset | Free | \$0 | **Mints DOI** | Elsevier-integrated supplementary datasets |
| **Kaggle Datasets** | **100 GB** private / public datasets | Free | \$0 | Versioned | Datasets paired directly with free GPU/TPU Kaggle Notebooks |
| **GitHub Releases / LFS** | 2 GB/asset on Releases; 10 GB LFS storage + 10 GB/mo bandwidth | \$5/mo per 50 GB LFS pack | \$0 within quota | Tied to Git tags | Versioned binary releases, compiled tools, small model weights |
| **Oracle Cloud Always Free** | **20 GB** Object Storage + 200 GB Block | Pay-as-you-go | **10 TB/mo free egress** | Object versioning | Always-free cloud VM + S3-compatible object store |
| **Wasabi** | 30-day trial | **\$6.99/TB-mo** (1 TB min) | **\$0 egress** (within fair use) | Immutable buckets | Predictable-cost multi-TB active research storage |
| **Storj** | **25 GB** free | **\$4/TB-mo** | \$7/TB | S3-compatible | Encrypted decentralized S3 object storage |
| **AWS Open Data Registry** | Free hosting for approved public datasets | N/A | \$0 (covered by AWS) | Bucket versioning | High-impact public reference datasets |
| **OSU Institutional Storage** (`keversmd@oregonstate.edu`) | Google Drive / Microsoft OneDrive (academic quota) | Free while enrolled | \$0 | Drive/OneDrive history | Working documents, class/lab shared folders |

---

## 3. Online Submission & Cloud Compute Systems for Simulation & Reasoning

| Platform | Free Tier / Access | Primary Capabilities | Best Fit |
| :--- | :--- | :--- | :--- |
| **nanoHUB** (`nanohub.org`) | Free account + batch submission | Web-hosted simulation tools, Jupyter, **CompuCell3D**, physics/bio/nanotech batch jobs | Online submission-based scientific simulation without local install |
| **BioModels / Tellurium Web** | Free | Curated SBML/PK/PD models, online ODE/stochastic simulation | Systems biology & pharmacology model sharing/validation |
| **Swarms Cloud** (`cloud.swarms.world`) | \$5 signup + promo credits | Hosted multi-agent orchestration API & swarm execution | Agentic reasoning workflows & multi-agent pipelines |
| **Google Colab / Kaggle Notebooks** | Free T4/P100 GPUs & TPUs | Interactive Python notebooks, direct Hugging Face / Drive mount | ML training, Monte Carlo sweeps, data analysis |
| **Modal** (`modal.com`) | **\$30/mo free** serverless compute | Python-native serverless containers, GPUs, batch fan-out | Running parallel Python/Z3/SciPy parameter sweeps on demand |
| **Lightning AI Studios** | Free monthly GPU/CPU credits | Persistent cloud VS Code / Jupyter environments | Long-running simulation dev & ML experiments |
| **GitHub Codespaces** | **60 hrs/mo free** (2-core) | Cloud devcontainers directly on `dustinkeversmith-png/simplanning` | Reproducible cloud workspace for code & light simulations |
| **NSF ACCESS / OSG** | Free academic allocation (eligible via `.edu`) | High-throughput computing (HTC) & national supercomputers | Large-scale PBPK/MC parameter sweeps & HPC workloads |
| **Cloudflare Workers** | 100k req/day free | Serverless edge compute paired with R2 (\$0 egress) | Lightweight APIs, webhooks, and R2 presigned URL brokers |
