# Long-Duration Non-Lithium Grid Storage Chemistry

| | |
|---|---|
| **Domain** | [energy-systems](../../) |
| **Status** | protocol-ready |
| **Linked vector** | physical-sciences rank 9-10 (gap score 3.94) |
| **Opened** | 2026-11-05 |
| **Last updated** | 2026-12-18 |

## Question

Can iron-based multi-day storage hold its charge over weeks of rest, and can hydrogen evolution be used as a fast screening proxy?

## What we know

- Capacity retention is reported over cycles; self-discharge and HER during multi-week rest are rarely measured.
- HER-suppressing additives can leach or deplete, and additive inventory is seldom tracked.
- Long-duration language combined with measured evidence: 14.4% of abstracts.

## Hypotheses

- **LDES-H1:** Iron anodes with sulfide additives lose less than 1% capacity per week to self-discharge over a 12-week rest, while additive-free controls lose more than 5% per week.
  - *Falsified if:* Additive anodes exceed 2%/week self-discharge, or the benefit disappears after the first 4 weeks (additive depletion).
  - Status: untested
- **LDES-H2:** HER current measured by gas chromatography during rest correlates with capacity loss (r > 0.8), so in-situ H2 measurement can replace months-long capacity tests as a screening metric.
  - *Falsified if:* Correlation below 0.5 across additive formulations.
  - Status: untested

## Next steps

- [ ] Run a 12-week rest test of sulfide-additive vs. additive-free iron anodes, with GC hydrogen tracking.

## Files

- [`dossier.md`](dossier.md): evidence, verdicts, prior art, hypotheses
- [`protocol.md`](protocol.md): experiment plan, rig, kill criteria
- `notes.md`: add a running log here once work starts (see `templates/path/notes.md`)

## Expand this path

- Add a hypothesis: append `### <ID>-H<n>` to the "Falsifiable hypotheses" section of `dossier.md` and a row to [`TRACKER.md`](../../../../TRACKER.md)
- Spin off a sub-question: `scripts/new.sh path energy-systems <new-slug> "Title"`
- Turn it into a project or company: `scripts/new.sh venture <slug> "Title"`
