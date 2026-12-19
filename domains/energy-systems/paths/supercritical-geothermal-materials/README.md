# Supercritical Geothermal & Extreme Subsurface Materials

| | |
|---|---|
| **Domain** | [energy-systems](../../) |
| **Status** | protocol-ready |
| **Linked vector** | physical-sciences rank 7-8 (gap score 4.12) |
| **Opened** | 2026-11-05 |
| **Last updated** | 2026-12-18 |

## Question

What actually limits supercritical geothermal wells (>374 °C, >22 MPa): alloy corrosion in real brine, or downhole electronics and packaging?

## What we know

- Corrosion is mostly measured in deionized supercritical water, while real wells carry chloride, H2S and silica.
- SiC dies survive 500 °C; die attach, wire bonds and housings fail first. Packaging is the unmeasured metric.
- System efficiency appears in 3.5% of abstracts, corrosion rate in 5.9%.

## Hypotheses

- **GEO-H1:** Corrosion rate of candidate alloys (HEA, Ni-superalloy, Ti grade) in synthetic acidic chloride/H2S brine at 400 C / 25 MPa is at least 5x higher than in deionised supercritical water.
  - *Falsified if:* Brine-to-clean-water corrosion-rate ratio below 2x across all alloys after 1,000 h.
  - Status: untested
- **GEO-H2:** A SiC JFET signal-conditioning circuit with high-temperature packaging (sintered-Ag or Au die attach, ceramic hermetic housing) operates continuously for 1,000 h at 400 C with less than 10% gain drift and no active cooling.
  - *Falsified if:* Package-level failure (die attach, bond lift or seal) before 1,000 h, or drift above 25%.
  - Status: untested

## Next steps

- [ ] Run alloy coupons (HEA, Ni superalloy, Ti) in synthetic acidic brine vs. DI water at 400 °C / 25 MPa.
- [ ] Run a 1,000 h, 400 °C soak of packaged SiC JFET signal conditioning.

## Files

- [`dossier.md`](dossier.md): evidence, verdicts, prior art, hypotheses
- [`protocol.md`](protocol.md): experiment plan, rig, kill criteria
- `notes.md`: add a running log here once work starts (see `templates/path/notes.md`)

## Expand this path

- Add a hypothesis: append `### <ID>-H<n>` to the "Falsifiable hypotheses" section of `dossier.md` and a row to [`TRACKER.md`](../../../../TRACKER.md)
- Spin off a sub-question: `scripts/new.sh path energy-systems <new-slug> "Title"`
- Turn it into a project or company: `scripts/new.sh venture <slug> "Title"`
