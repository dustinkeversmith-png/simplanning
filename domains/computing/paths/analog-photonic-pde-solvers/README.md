# Analog Photonic PDE Solvers

| | |
|---|---|
| **Domain** | [computing](../../) |
| **Status** | protocol-ready |
| **Linked vector** | physical-sciences rank 1-2 (gap score 4.63) |
| **Opened** | 2026-11-05 |
| **Last updated** | 2026-12-18 |

## Question

Can photonic hardware solve linear PDEs at lower end-to-end energy than digital solvers, once laser wall-plug, conversion and drift are counted?

## What we know

- Long-duration and system-efficiency data each appear in 2.6% of abstracts; 21% are simulation-only.
- Optics is natively linear, so nonlinear terms need O-E-O conversion, which reintroduces the cost.
- Effective precision of a few bits limits use to preconditioners or initial guesses unless drift is compensated.

## Hypotheses

- **PDE-H1:** A photonic linear solver used as a preconditioner inside a digital iterative solver reduces iteration count by more than 3x for a 2D Poisson problem, with total energy below the digital-only baseline when laser wall-plug and conversion energy are included.
  - *Falsified if:* Total energy at matched residual exceeds the digital baseline.
  - Status: untested
- **PDE-H2:** Closed-loop optical feedback calibration holds effective solver precision above 6 bits over 8 hours under +/-2 C ambient swings without per-iteration digital recalibration.
  - *Falsified if:* Precision drops below 4 bits within 1 hour under the same conditions.
  - Status: untested

## Next steps

- [ ] Run [`protocol.md`](protocol.md): a photonic preconditioner inside a digital iterative solver on 2D Poisson, full energy accounting.
- [ ] Run an 8 h drift test under ±2 °C with closed-loop calibration.

## Files

- [`dossier.md`](dossier.md): evidence, verdicts, prior art, hypotheses
- [`protocol.md`](protocol.md): experiment plan, rig, kill criteria
- `notes.md`: add a running log here once work starts (see `templates/path/notes.md`)

## Expand this path

- Add a hypothesis: append `### <ID>-H<n>` to the "Falsifiable hypotheses" section of `dossier.md` and a row to [`TRACKER.md`](../../../../TRACKER.md)
- Spin off a sub-question: `scripts/new.sh path computing <new-slug> "Title"`
- Turn it into a project or company: `scripts/new.sh venture <slug> "Title"`
