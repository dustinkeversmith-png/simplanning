# Simplanning

Simulation, pharmacology (PK-Sim / OSP), formal reasoning, and tiered research data workspace.

- **GitHub (Tier 1 — Code/Configs):** `dustinkeversmith-png/simplanning` (private)
- **Hugging Face Datasets (Tier 2 — Structured/ML Data):** `dustinkeversmith/simplanning-datasets` (private)
- **Cloudflare R2 (Tier 3 — Raw Object Storage):** See [STORAGE_POLICY.md](./STORAGE_POLICY.md)

## Quickstart

### 1. Python Simulation & Reasoning Environment (`sim_env`)
Activate the local Python 3.12 virtual environment:
```powershell
.\sim_env\Scripts\Activate.ps1
```
Included stack:
- **Reasoning & Optimization:** `sympy`, `z3-solver`, `ortools`
- **Scientific & Data:** `numpy`, `scipy`, `pandas`, `pyarrow`, `polars`, `networkx`, `scikit-learn`
- **Simulation & Systems Biology:** `simpy`, `salib` (plus `tellurium` or SBML/COPASI fallback)
- **Cloud Storage SDKs:** `huggingface_hub`, `datasets`, `boto3`

### 2. Portable PK-Sim (`tools\pksim`)
Run the Open Systems Pharmacology CLI without a global installer:
```powershell
.\tools\pksim\PKSim.CLI.exe --help
```

### 3. Upload Dataset Artifacts to Hugging Face
```powershell
hf upload dustinkeversmith/simplanning-datasets ./local_file.parquet processed/parquet/local_file.parquet --repo-type dataset
```

### 4. Configure Cloudflare R2 with `boto3`
Set `R2_ACCOUNT_ID`, `R2_ACCESS_KEY_ID`, and `R2_SECRET_ACCESS_KEY` in `.env` (gitignored), then connect:
```python
import os, boto3

s3 = boto3.client(
    "s3",
    endpoint_url=f"https://{os.environ['R2_ACCOUNT_ID']}.r2.cloudflarestorage.com",
    aws_access_key_id=os.environ["R2_ACCESS_KEY_ID"],
    aws_secret_access_key=os.environ["R2_SECRET_ACCESS_KEY"],
    region_name="auto",
)
```
