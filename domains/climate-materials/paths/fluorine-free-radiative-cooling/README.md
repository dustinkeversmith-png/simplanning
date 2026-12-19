# Fluorine-Free Radiative Cooling

| | |
|---|---|
| **Domain** | [climate-materials](../../) |
| **Status** | protocol-ready |
| **Linked vector** | CLM-1 (priority 18.0) |
| **Opened** | 2026-11-05 |
| **Last updated** | 2026-12-18 |

## Question

Can fluorine-free passive radiative coolers match P(VdF-HFP) on optics **and** multi-year outdoor durability, so PDRC can scale under PFAS restrictions?

## What we know

- Cooling × PFAS compliance is almost unstudied: **CONFIRMED** (2 of 3,597 papers).
- Top coolers rely almost exclusively on fluoropolymers: **OVERSTATED**. Fluorine-free materials reach the same optics (median R_solar 0.95 vs. 0.963).
- Durability and humid-climate data are missing: **CONFIRMED**. The longest outdoor test is 6 months, and 11.5% of abstracts mention humidity.

## Hypotheses

- **A-H1:** Mineral-dominated porous coatings (BaSO4, Al2O3 or hBN at >=60 vol% in a silicone or acrylic binder) match P(VdF-HFP) on initial optics (R_solar >= 0.95, eps_8-13 >= 0.92) AND on accelerated weathering (dR_solar <= 2% abs after 2,000 h xenon arc).
  - *Falsified if:* Every fluorine-free formulation tested loses more than 3% absolute solar reflectance after 2,000 h, while the fluoropolymer control loses less than 1%.
  - Status: untested
- **A-H2:** Biodegradable matrices (PLA/PHA/cellulose) cannot hold dR_solar <= 3% beyond 12 months outdoors without a non-biodegradable protective top coat, which voids the biodegradability claim.
  - *Falsified if:* An uncoated PLA/PHA/cellulose radiative cooler keeps dR_solar <= 3% and its mechanical integrity after 12 months outdoors at a humid subtropical site.
  - Status: untested
- **A-H3:** In humid tropical climates (PWV > 4 cm), selective 8-13 um emitters lose their advantage over broadband emitters for sub-ambient cooling, so fluoropolymers' sharp IR selectivity is not needed where cooling demand is highest.
  - *Falsified if:* Side-by-side field rigs at PWV > 4 cm show selective emitters at least 15% ahead of broadband emitters in net cooling power.
  - Status: untested

## Next steps

- [ ] Run the accelerated arm: 2,000 h xenon arc, 4 fluorine-free coatings vs. a P(VdF-HFP) control, with CIC-verified F content.
- [ ] Set up field rigs in three Köppen zones, including one humid tropical site (tests A-H3).

## Files

- [`dossier.md`](dossier.md): evidence, verdicts, prior art, hypotheses
- [`protocol.md`](protocol.md): experiment plan, rig, kill criteria
- `notes.md`: add a running log here once work starts (see `templates/path/notes.md`)

## Expand this path

- Add a hypothesis: append `### <ID>-H<n>` to the "Falsifiable hypotheses" section of `dossier.md` and a row to [`TRACKER.md`](../../../../TRACKER.md)
- Spin off a sub-question: `scripts/new.sh path climate-materials <new-slug> "Title"`
- Turn it into a project or company: `scripts/new.sh venture <slug> "Title"`
