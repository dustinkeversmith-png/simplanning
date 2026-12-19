# Protocol: Fluoropolymer-Free Radiative Cooling

*From the 2026-11-05 lab-protocol pass. Dossier: [`dossier.md`](dossier.md). Portfolio view: [`syntheses/lab-protocols-overview.md`](../../../../syntheses/lab-protocols-overview.md).*

**Objective.** Qualify fluorine-free radiative-cooling coatings that match fluoropolymer optics and durability, with verified fluorine content below regulatory thresholds.

**Hypotheses under test.**

- **A-H1:** Mineral-dominated porous coatings (BaSO4, Al2O3 or hBN at >=60 vol% in a silicone or acrylic binder) match P(VdF-HFP) on initial optics (R_solar >= 0.95, eps_8-13 >= 0.92) AND on accelerated weathering (dR_solar <= 2% abs after 2,000 h xenon arc). *Falsified if:* Every fluorine-free formulation tested loses more than 3% absolute solar reflectance after 2,000 h, while the fluoropolymer control loses less than 1%.
- **A-H2:** Biodegradable matrices (PLA/PHA/cellulose) cannot hold dR_solar <= 3% beyond 12 months outdoors without a non-biodegradable protective top coat, which voids the biodegradability claim. *Falsified if:* An uncoated PLA/PHA/cellulose radiative cooler keeps dR_solar <= 3% and its mechanical integrity after 12 months outdoors at a humid subtropical site.
- **A-H3:** In humid tropical climates (PWV > 4 cm), selective 8-13 um emitters lose their advantage over broadband emitters for sub-ambient cooling, so fluoropolymers' sharp IR selectivity is not needed where cooling demand is highest. *Falsified if:* Side-by-side field rigs at PWV > 4 cm show selective emitters at least 15% ahead of broadband emitters in net cooling power.

**Materials / systems.** Fluoropolymer control: porous P(VdF-HFP) by phase inversion. Candidates: (1) BaSO4 (60 vol%, 400 nm) in acrylic; (2) porous Al2O3 ceramic; (3) hollow SiO2 microspheres + hBN in a low-cyclic silicone; (4) porous UHMWPE + TiO2-free scatterer; (5) porous PLA (biodegradable arm, A-H2); (6) cellulose nanofibre/BaSO4 hybrid. Every candidate is screened by combustion ion chromatography (CIC) for total F.

**Test rig.**

- UV-Vis-NIR spectrophotometer with integrating sphere (0.25-2.5 um), AM1.5 weighting
- FTIR with gold-coated integrating sphere (2.5-25 um) for hemispherical emissivity, 8-13 um and 16-25 um bands
- Xenon-arc weathering chamber (ASTM G155 cycle 1) and QUV (ASTM G154), 2,000 h, pulls at 250/500/1,000/2,000 h
- Field stations at 3 Koppen zones: hot-dry (BWh), humid subtropical (Cfa), humid tropical (Af). Each has an insulated foam box, PE windshield, pyranometer, 4-wire PT100s and a feedback-heater rig that measures net cooling power directly
- Local precipitable water vapour from GNSS-PWV or radiosonde, plus a soiling index (washed vs. unwashed twin coupons)

**Procedure.**

1. Fabricate 10 x 10 cm coupons (n=5 per formulation), and verify total F by CIC (pass: < 50 mg F/kg)
2. Measure baseline R_solar, eps_8-13, eps_broadband, yellowness index (ASTM E313), water contact angle
3. Run xenon-arc and QUV in parallel. Re-measure optics and YI, and check adhesion (ASTM D3359) and chalking at each pull
4. Deploy twins at all field sites for 24 months, logging 1-min data on dT_sub-ambient, net cooling power, PWV and soiling
5. Compute reflectance-loss slope per 1,000 h and per outdoor month, and correlate the accelerated and outdoor slopes
6. Teardown: FTIR-ATR surface chemistry (chain scission, carbonyl index), SEM porosity collapse

**Measured quantities.** R_solar (AM1.5) +/- 0.005; eps_8-13 +/- 0.01; Net cooling power (W/m2) at local noon and nightly mean; dR_solar per 1,000 h; Delta YI; CIC total F (mg/kg)

**Failure metrics (kill criteria).**

- dR_solar > 3% abs after 2,000 h xenon arc (A-H1 fails for that formulation)
- Delta YI > 5 or chalking grade < 8 (ASTM D4214)
- Field net cooling power falls more than 20% from baseline at 12 months after washing
- Total F > 50 mg/kg (not a fluorine-free material)

**Timeline / cost (order of magnitude).** Accelerated arm: 4 months, ~$60-120k with existing spectrometers. Field arm: 24 months, ~$150-300k across three sites.

**Why now (from the evidence).** Semantic Scholar: 2 papers match radiative cooling AND PFAS/forever-chemicals/restriction, out of 3597 daytime/passive radiative-cooling papers. In the corpus, 28.6% of fluorinated-material abstracts mention PFAS, toxicity or regulation.


