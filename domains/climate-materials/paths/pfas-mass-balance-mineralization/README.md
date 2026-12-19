# Closed Mass-Balance PFAS Mineralization

| | |
|---|---|
| **Domain** | [climate-materials](../../) |
| **Status** | protocol-ready |
| **Linked vector** | CLM-2 (priority 23.0, rank 1 overall) |
| **Opened** | 2026-11-05 |
| **Last updated** | 2026-12-18 |

## Question

Can short-chain PFAS (TFA, PFPrA, PFBA) be mineralized at low temperature with ≥95% fluoride recovery and no volatile fluorocarbons, verified by a four-compartment fluorine balance?

## What we know

- High-destruction claims rarely close the F balance: **CONFIRMED**. None of 20 abstracts claiming ≥90% destruction reports one.
- Parent disappearance overstates mineralization: **PARTLY CONFIRMED**. Median gap is 3 pts, but 32% of pairs differ by >20 pts.
- Volatile fluorocarbons are a blind spot: **CONFIRMED**. 1.7% of degradation papers mention them. For TFA the risk is CHF3, not CF4.

## Hypotheses

- **C-H1:** Under HALT conditions (>=2 M NaOH, 300-350 C), TFA and PFPrA defluorinate to >=95% F- with <1% of F as CHF3/CF4, because hydroxide hydrolysis of the CF3- intermediate outcompetes protonation at high pH.
  - *Falsified if:* Closed four-compartment balances show >=1% of substrate F as CHF3 in the headspace at any NaOH concentration tested, or F- recovery < 90% at 350 C / 2 h.
  - Status: untested
- **C-H2:** At matched parent degradation (>=99%), routes that act at the head group (hydrated electron, electro-oxidation, plasma) leave >=10% of the fluorine as short-chain PFCAs, while hydrothermal alkaline routes leave <2%.
  - *Falsified if:* With 19F NMR + targeted LC-HRMS on the same feed, head-group routes close to less than 2% organic F as well.
  - Status: untested
- **C-H3:** Adding Ca2+ (as Ca(OH)2) captures fluoride as CaF2 in situ, cuts HF/fluoride corrosion of nickel alloys by >=5x and keeps the defluorination yield unchanged.
  - *Falsified if:* Ca2+ addition reduces defluorination by more than 10 points (fluoride sink inhibits the mechanism) or does not reduce coupon corrosion rates.
  - Status: untested

## Next steps

- [ ] Run TFA under HALT with sealed-headspace FTIR for CHF3 and a four-compartment F balance (aqueous F⁻, organic F, gas, solids/walls).
- [ ] Run Ca(OH)2 co-feed corrosion coupons (C-H3).

## Files

- [`dossier.md`](dossier.md): evidence, verdicts, prior art, hypotheses
- [`protocol.md`](protocol.md): experiment plan, rig, kill criteria
- `notes.md`: add a running log here once work starts (see `templates/path/notes.md`)

## Expand this path

- Add a hypothesis: append `### <ID>-H<n>` to the "Falsifiable hypotheses" section of `dossier.md` and a row to [`TRACKER.md`](../../../../TRACKER.md)
- Spin off a sub-question: `scripts/new.sh path climate-materials <new-slug> "Title"`
- Turn it into a project or company: `scripts/new.sh venture <slug> "Title"`
