# Research HQ

A plain-markdown research headquarters. Everything is a folder or a `.md` file: no pipeline, no build step. Read on GitHub or in any editor.

**Start here:** [`FINDINGS.md`](FINDINGS.md) has every finding on one page. [`TRACKER.md`](TRACKER.md) has every research path and hypothesis with its status.

## Layout

```
README.md            you are here: map + how to add things
FINDINGS.md          consolidated digest of all findings to date
TRACKER.md           status board: every path, hypothesis, open thread
domains/             one folder per research domain
  <domain>/
    README.md        domain hub: key findings, paths, open threads
    landscape.md     macro literature map for the domain (if one exists)
    paths/           focused research paths (deep dives)
      <path>/
        README.md    path card: question, status, hypotheses, next steps
        dossier.md   evidence: literature probes, verdicts, hypotheses
        protocol.md  experiment plan with kill criteria (optional)
        notes.md     running log as work happens (optional)
syntheses/           cross-domain reports (global ranking, protocol portfolio)
ventures/            venture notes: turning findings into projects or companies
inbox/               quick-capture: raw ideas not yet sorted
templates/           copy these to start any new note
scripts/new.sh       optional helper that copies a template for you
archive/             retired material: knowledge graph JSON, run logs, pipeline notes
```

## Domains

| Domain | Hub | Paths | Headline |
|---|---|---:|---|
| Climate materials & remediation | [`domains/climate-materials/`](domains/climate-materials/) | 2 | PFAS "destruction" claims almost never close the fluorine mass balance; fluoropolymer-free radiative coolers already match fluoropolymer optics, but nobody has proven they last outdoors. |
| Non-von-Neumann computing | [`domains/computing/`](domains/computing/) | 2 | Analog and physics-native hardware report device wins, but fair system-level energy benchmarks are missing. |
| Physical AI & cyber-physical systems | [`domains/physical-ai/`](domains/physical-ai/) | 1 | Robot foundation models report average latency, almost never worst-case; safety has to come from the architecture around the model. |
| Hardware security & PQC | [`domains/hardware-security/`](domains/hardware-security/) | 1 | Masked ML-KEM/ML-DSA is "proven" against idealized leakage models; RISC-V silicon validation is nearly absent. |
| Energy & power systems | [`domains/energy-systems/`](domains/energy-systems/) | 4 | Geothermal, long-duration storage, MHD pumping and UWBG power devices all under-report long-duration and reliability data. |

## How to add things

All of this works by copying a file from [`templates/`](templates/). [`scripts/new.sh`](scripts/new.sh) only saves you the copy step.

| I want to... | Do this | Helper |
|---|---|---|
| Jot down a raw idea | Add a line to [`inbox/README.md`](inbox/README.md) | `scripts/new.sh idea "text"` |
| Start a new research path in an existing domain | Copy `templates/path/` to `domains/<domain>/paths/<slug>/`, then add a row to the domain README and to `TRACKER.md` | `scripts/new.sh path <domain> <slug> "Title"` |
| Expand an existing path | Add a `notes.md` log entry, a new hypothesis in `dossier.md`, or a `protocol.md` | n/a |
| Promote an open thread | Each domain README lists **Open threads**. Pick one, create a path for it, then tick it off | `scripts/new.sh path ...` |
| Add a whole new domain | Copy `templates/domain-README.md` to `domains/<slug>/README.md` | `scripts/new.sh domain <slug> "Title"` |
| Write a venture note | Copy `templates/venture.md` to `ventures/<slug>.md` and add it to the ventures index | `scripts/new.sh venture <slug> "Title"` |
| Write a cross-domain synthesis | Add a file in `syntheses/` | n/a |

### Conventions

- **Folder names:** lowercase kebab-case slugs (`pfas-mass-balance-mineralization`).
- **Path status:** `idea` → `scoping` → `mapped` (literature done) → `protocol-ready` → `active` (experiments running) → `concluded` or `killed`. Keep it current in the path card and in `TRACKER.md`.
- **Hypothesis IDs:** a short path prefix plus a number (`C-H1`, `LDES-H2`). Every hypothesis states its kill criterion up front.
- **Verdict words:** CONFIRMED, PARTLY CONFIRMED, OVERSTATED, NOT ESTABLISHED, NOT TESTABLE, CHALLENGED, MIXED, SUPPORTED. Each one cites the evidence that produced it.
- **Dates:** ISO (`2026-12-18`).

## Provenance and caveats

The current documents came from automated literature passes in Nov 2026 (arXiv, Semantic Scholar, OpenAlex, Crossref). Their provenance lines name scripts that no longer live in this repo; see [`archive/PIPELINE.md`](archive/PIPELINE.md). Literature counts measure **attention, not progress**, they miss synonyms, and chemistry is under-indexed on arXiv. Impact and feasibility scores are analyst judgments; verdicts were computed mechanically from the data.
