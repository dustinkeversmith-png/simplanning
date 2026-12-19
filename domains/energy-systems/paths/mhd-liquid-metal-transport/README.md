# MHD Liquid-Metal Pumping & Metering for Industrial Heat

| | |
|---|---|
| **Domain** | [energy-systems](../../) |
| **Status** | protocol-ready |
| **Linked vector** | physical-sciences rank 3-4 (gap score 4.41) |
| **Opened** | 2026-11-05 |
| **Last updated** | 2026-12-18 |

## Question

Can valve-free electromagnetic pumps and non-invasive meters move liquid metal at 600 °C efficiently and reliably enough for industrial heat?

## What we know

- System efficiency appears in 1.1% of abstracts, the lowest of any path.
- EM pump efficiency is often well below mechanical pumps at small scale, and nobody measures whether it improves at industrial flow.
- Coil insulation limits force active cooling, which lowers system efficiency.

## Hypotheses

- **MHD-H1:** An annular linear induction pump with high-temperature ceramic-insulated coils reaches over 30% wire-to-fluid efficiency on a liquid-tin loop at 600 C without active coil cooling.
  - *Falsified if:* Efficiency below 15%, or coil insulation failure within 500 h.
  - Status: untested
- **MHD-H2:** A waveguide ultrasonic transit-time flowmeter stays within 2% of a reference (calorimetric or EM) flow measurement over 1,000 h at 600 C.
  - *Falsified if:* Drift beyond 5% within 1,000 h.
  - Status: untested

## Next steps

- [ ] Run an annular linear induction pump with ceramic-insulated coils on a liquid-tin loop at 600 °C.
- [ ] Test 1,000 h accuracy of a waveguide ultrasonic flowmeter against a reference.

## Files

- [`dossier.md`](dossier.md): evidence, verdicts, prior art, hypotheses
- [`protocol.md`](protocol.md): experiment plan, rig, kill criteria
- `notes.md`: add a running log here once work starts (see `templates/path/notes.md`)

## Expand this path

- Add a hypothesis: append `### <ID>-H<n>` to the "Falsifiable hypotheses" section of `dossier.md` and a row to [`TRACKER.md`](../../../../TRACKER.md)
- Spin off a sub-question: `scripts/new.sh path energy-systems <new-slug> "Title"`
- Turn it into a project or company: `scripts/new.sh venture <slug> "Title"`
