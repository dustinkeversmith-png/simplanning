# Ultra-Wide-Bandgap Power Semiconductors

| | |
|---|---|
| **Domain** | [energy-systems](../../) |
| **Status** | protocol-ready |
| **Linked vector** | physical-sciences rank 5-6 (gap score 4.23) |
| **Opened** | 2026-11-05 |
| **Last updated** | 2026-12-18 |

## Question

Can Ga2O3 (and diamond/AlN) power devices turn record breakdown fields into usable current density and long-term reliability?

## What we know

- Ga2O3's high Baliga figure of merit is offset by thermal conductivity several times below SiC.
- Record breakdown numbers come from small devices, and defect density limits large-area yield.
- Reliability appears in 35% of abstracts, but long-duration data in only 8%.

## Hypotheses

- **UWBG-H1:** Ga2O3 MOSFETs on bonded Ga2O3-on-SiC or diamond composite substrates sustain at least 2x the continuous current density of bulk-substrate devices at the same junction temperature.
  - *Falsified if:* Improvement below 1.3x, or bonding interface degradation under thermal cycling.
  - Status: untested
- **UWBG-H2:** NiO/Ga2O3 heterojunction diodes show less than 10% leakage-current increase after 1,000 h high-temperature reverse bias (HTRB) at 80% rated voltage, 150 C.
  - *Falsified if:* Leakage increase above 50% or catastrophic failure in more than 10% of devices.
  - Status: untested

## Next steps

- [ ] Measure current density on composite (Ga2O3-on-SiC/diamond) vs. bulk substrates at fixed junction temperature.
- [ ] Run 1,000 h HTRB on NiO/Ga2O3 heterojunction diodes.

## Files

- [`dossier.md`](dossier.md): evidence, verdicts, prior art, hypotheses
- [`protocol.md`](protocol.md): experiment plan, rig, kill criteria
- `notes.md`: add a running log here once work starts (see `templates/path/notes.md`)

## Expand this path

- Add a hypothesis: append `### <ID>-H<n>` to the "Falsifiable hypotheses" section of `dossier.md` and a row to [`TRACKER.md`](../../../../TRACKER.md)
- Spin off a sub-question: `scripts/new.sh path energy-systems <new-slug> "Title"`
- Turn it into a project or company: `scripts/new.sh venture <slug> "Title"`
