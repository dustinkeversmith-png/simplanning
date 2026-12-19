# Protocol: Closed Mass-Balance PFAS Mineralization

*From the 2026-11-05 lab-protocol pass. Dossier: [`dossier.md`](dossier.md). Portfolio view: [`syntheses/lab-protocols-overview.md`](../../../../syntheses/lab-protocols-overview.md).*

**Objective.** Establish whether short-chain PFAS (TFA, PFPrA, PFBA) can be fully mineralised at <=350 C with a closed fluorine balance and no greenhouse-gas fluorocarbon release.

**Hypotheses under test.**

- **C-H1:** Under HALT conditions (>=2 M NaOH, 300-350 C), TFA and PFPrA defluorinate to >=95% F- with <1% of F as CHF3/CF4, because hydroxide hydrolysis of the CF3- intermediate outcompetes protonation at high pH. *Falsified if:* Closed four-compartment balances show >=1% of substrate F as CHF3 in the headspace at any NaOH concentration tested, or F- recovery < 90% at 350 C / 2 h.
- **C-H2:** At matched parent degradation (>=99%), routes that act at the head group (hydrated electron, electro-oxidation, plasma) leave >=10% of the fluorine as short-chain PFCAs, while hydrothermal alkaline routes leave <2%. *Falsified if:* With 19F NMR + targeted LC-HRMS on the same feed, head-group routes close to less than 2% organic F as well.
- **C-H3:** Adding Ca2+ (as Ca(OH)2) captures fluoride as CaF2 in situ, cuts HF/fluoride corrosion of nickel alloys by >=5x and keeps the defluorination yield unchanged. *Falsified if:* Ca2+ addition reduces defluorination by more than 10 points (fluoride sink inhibits the mechanism) or does not reduce coupon corrosion rates.

**Materials / systems.** Substrates: TFA, PFPrA, PFBA, PFBS, with PFOA and PFOS as positive controls (analytical-standard grade, 13C-labelled internal standards). Media: NaOH 0.5-5 M, with or without Ca(OH)2, in deionised water and real AFFF-impacted groundwater.

**Test rig.**

- Batch micro-reactors (10-50 mL) in Hastelloy C-276 and a Ti-lined arm, rated 400 C / 30 MPa, with a gas-tight headspace valve and sampling bomb
- Ion chromatography (F-), plus ISE as an orthogonal check
- Quantitative 19F NMR (>=400 MHz) with a sealed-capillary internal standard (e.g., hexafluorobenzene), LOD target < 1 uM organic F
- LC-HRMS (Orbitrap/QTOF) targeted + suspect screening for short-chain PFCAs, PFSAs and H-substituted intermediates
- Combustion ion chromatography (CIC) for adsorbable and extractable organic fluorine
- Gas phase: FTIR gas cell (CF4 1,283 cm-1, CHF3 1,152 cm-1, C2F6, COF2) and GC-MS with a PLOT column. Calibrate with certified CF4/CHF3 standards
- Corrosion coupons (Inconel 625, Hastelloy C-276, Ti Gr.2) mounted in the reactor

**Procedure.**

1. Spike substrates at 10-100 uM (F_in known to +/-1%) and run a blank and a matrix spike in every batch
2. Run the matrix: T = 200/250/300/350 C x NaOH 0.5/2/5 M x t = 15/30/60/120 min x +/-Ca(OH)2, triplicate
3. Quench, then sample the headspace BEFORE opening and analyse by FTIR and GC-MS
4. Liquid: IC (F-), 19F NMR (all organic F), LC-HRMS (speciation), CIC (unidentified organic F)
5. Solids and walls: rinse the reactor and digest solids (alkaline fusion) for F (CaF2, sorbed F)
6. Close the balance: F_in = F-(aq) + F_org(NMR) + F_gas + F_solid/wall. Accept the run only if closure is 100 +/- 5%
7. Weigh the coupons and inspect them by SEM-EDS to get corrosion rates per condition
8. Mechanism probe: run D2O and 18O-labelled hydroxide to separate CF3- protonation from hydrolysis (C-H1)

**Measured quantities.** F- recovery (% of F_in); Organic F remaining (%); Gas-phase F as CF4/CHF3/C2F6 (% of F_in); Closure (%); Pseudo-first-order k for parent loss and for F- release; Corrosion rate (mm/yr)

**Failure metrics (kill criteria).**

- >=1% of F_in as CHF3 or CF4 under any condition claimed as 'mineralising' (C-H1 rejected for that condition)
- Balance closure outside 95-105%: the run is invalid, whatever the parent decay
- F- recovery < 90% at 350 C / 2 h for TFA
- Corrosion > 1 mm/yr on the best alloy without Ca2+ AND no improvement with Ca2+ (C-H3 rejected)

**Timeline / cost (order of magnitude).** 6-9 months, ~$150-250k given access to 19F NMR and LC-HRMS. FTIR gas cell and reactors ~$60k.

**Why now (from the evidence).** Of 20 abstracts claiming >=90% degradation/removal, 0.0% report a mass balance, TOF, 19F NMR or CIC, 30.0% give a defluorination number and 0.0% mention gas-phase products. Corpus-wide: defluorination reported in 54.7%, mass-balance tools in 7.7%, gas phase in 5.5%. Journal-wide: 529 mass-balance papers vs. 4100 degradation papers.


