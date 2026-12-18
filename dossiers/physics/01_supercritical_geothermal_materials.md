# Supercritical Geothermal & Extreme Subsurface Materials: Triad-Tension Dossier

*Generated 2026-11-05 by `deep_physics_frontier.py`. Corpus: 85 relevant papers (sources: semantic_scholar 79, arxiv 6). Evidence types: unspecified 17, both 21, measured 34, simulation 13.*

## 1. The triad

| Target breakthrough | Physical limit | Deployment reality |
|---|---|---|
| Supercritical geothermal wells (>374 C, >22 MPa) with several times the power per well of conventional EGS | Elastomer, solder and Si-electronics limits; H2S/HCl/silica attack on alloys; acoustic attenuation in hot fluids | Wells drilled to supercritical conditions (e.g., IDDP-1/IDDP-2 in Iceland) exist, but long-duration downhole instrumentation remains rare |

## 2. Literature volume (OpenAlex title+abstract search, or Semantic Scholar where marked (S2) after OpenAlex rate limits; Crossref bag-of-words totals for comparison only)

| Probe | OpenAlex | Crossref (noisy) | Query |
|---|---:|---:|---|
| `supercritical_geothermal` | 188 | 105129 | `"supercritical geothermal"` |
| `sc_geo_corrosion` | 9 | 377894 | `"supercritical geothermal" AND corrosion` |
| `geothermal_high_temp_electronics` | 199 | 5506997 | `geothermal AND ("high temperature electronics" OR "silicon carbide" OR SiC OR GaN)` |
| `sic_500C` | 196 (S2) | 327975 | `("silicon carbide" OR SiC) AND ("500 C" OR "500 °C" OR "500°C") AND (circuit OR JFET OR transistor)` |
| `hea_supercritical_water` | 37 (S2) | 5474517 | `("high-entropy alloy" OR "high entropy alloy") AND ("supercritical water" OR geothermal)` |
| `geothermal_telemetry` | 43 (S2) | 4513606 | `geothermal AND (telemetry OR "downhole tool") AND ("high temperature")` |
| `geothermal_brine_corrosion_longterm` | 55 (S2) | 3724808 | `geothermal AND brine AND corrosion AND ("long-term" OR "field test")` |

## 3. Unmeasured-metric test (share of abstracts mentioning each deployment metric)

| Metric | % of abstracts |
|---|---:|
| long_duration | 16.5% |
| system_efficiency | 3.5% |
| corrosion_rate | 5.9% |
| cost | 20.0% |
| reliability | 32.9% |
| scale | 14.1% |

- Abstracts with **only relative** claims (e.g., '30% better') and no absolute value with units: **0.0%**.
- Abstracts with at least one absolute value with units: 74.1%.
- Long-duration language combined with measured evidence: **9.4%**.
- Simulation-only abstracts: 15.3%.
- Abstracts stating a duration in hours: 8 (median stated 134.0 h, max 3000.0 h).

## 4. Prior art

- Iceland Deep Drilling Project wells (IDDP-1, IDDP-2) reached supercritical conditions and documented severe corrosion and scaling.
- SiC JFET and SiC CMOS integrated circuits demonstrated at 500 C+ for planetary (Venus surface) electronics (NASA Glenn).
- GaN HEMTs characterised at elevated temperature, with gate leakage and ohmic-contact degradation as limiting mechanisms.
- High-entropy and Ni-superalloy corrosion studies in supercritical water, mostly in clean water rather than acidic brine.

## 5. Tensions to test

### Clean-water coupons vs. real brine

Corrosion rates are mostly measured in deionised supercritical water. Real wells carry chloride, H2S and silica, which change the mechanism (pitting, sulfidation, stress-corrosion cracking).

### Device survival vs. packaging survival

SiC dies survive 500 C, but die attach, wire bonds and pressure housings often fail first. Packaging is the unmeasured metric.

### Hours vs. years

Lab exposures are typically 100-1,000 h. Well service needs multi-year life.

## 6. Author-stated limitations (abstracts, newest first)

- (2026, [doi](https://doi.org/10.2118/233916-ms)) "However, special focus is placed on buckling mitigation, comparing different centralization, MEP placement frequencies, and pre-tensioning loads."
- (2026, [doi](https://doi.org/10.3390/en19194666)) "Their feasibility, however, depends on a connected flow system that survives extreme temperature, pressure, stress, and fluid chemistry."
- (2026, [doi](https://doi.org/10.4043/36965-ms)) "Conventional geothermal resources are limited by specific geological requirements, while next-generation geothermal systems offer broader applicability."
- (2026, [doi](https://doi.org/10.5006/c2026-00018)) "However, as operations move into harsher environments—high pressure, high temperature, and sour service—traditional coatings face limitations such as thermal degradation, blistering, and gas-induced failure."
- (2026, [doi](https://doi.org/10.1155/er/4942636)) "However, for green hydrogen to become an economically viable and commercial option, its production cost must target at or below A$2/kgH
 2
 , a threshold that has not been achieved at either pilot or industrial scales."
- (2026, [doi](https://doi.org/10.1109/TDMR.2026.3707557)) "However, its DC output level initially increases and then decreases with temperature."
- (2026, [doi](https://doi.org/10.1149/ma2026-01522489mtgabs)) "Despite these advances, packaging and interconnect technologies remain the primary bottlenecks to deployment."
- (2026, [doi](https://doi.org/10.1109/ITECEATS66641.2026.11592931)) "Currently, power density in power electronics is heavily bottlenecked by heat removal capability."
- (2026, [doi](https://doi.org/10.1038/s41378-026-01214-3)) "However, traditional silicon (Si)-based pressure sensors are limited by material properties, and the performance degrades due to PN junction leakage current and mechanical deformation."
- (2026, [doi](https://doi.org/10.1038/s41378-026-01214-3)) "These properties make SiC a promising substrate material for overcoming the bottleneck in high-temperature pressure sensing."
- (2026, [doi](https://doi.org/10.1109/TED.2025.3639009)) "However, such applications require more rigorous device reliability, which still lacks of comprehensive investigation and an in-depth understanding of device degradation and failure mechanisms."
- (2026, [doi](https://doi.org/10.1109/TED.2025.3639009)) "However, <inline-formula> <tex-math notation="LaTeX">$200~^{\circ }$ </tex-math></inline-formula>C and 650 V/500 h is found to be the critical stress condition, where device failure is observed."

## 7. Falsifiable hypotheses

### GEO-H1
- **Hypothesis:** Corrosion rate of candidate alloys (HEA, Ni-superalloy, Ti grade) in synthetic acidic chloride/H2S brine at 400 C / 25 MPa is at least 5x higher than in deionised supercritical water.
- **Falsified if:** Brine-to-clean-water corrosion-rate ratio below 2x across all alloys after 1,000 h.

### GEO-H2
- **Hypothesis:** A SiC JFET signal-conditioning circuit with high-temperature packaging (sintered-Ag or Au die attach, ceramic hermetic housing) operates continuously for 1,000 h at 400 C with less than 10% gain drift and no active cooling.
- **Falsified if:** Package-level failure (die attach, bond lift or seal) before 1,000 h, or drift above 25%.

## 8. Protocol

**Objective.** Measure real-brine corrosion and packaged-electronics survival at supercritical geothermal conditions.

**Rig.**
- Flow-through autoclave (Hastelloy/Ti liner) at 400-450 C, 25-30 MPa, with synthetic brine (NaCl/KCl, pH 3-5, H2S sparged)
- Weight-loss coupons + electrochemical noise probes, SEM/EDS/XRD post-analysis
- Packaged SiC JFET test vehicle inside a pressure-rated ceramic housing, with in-situ electrical monitoring

**Metrics.** Corrosion rate (mm/yr); Pit depth distribution; Gain/offset drift vs. time; Time to first package failure

**Kill criteria.**
- Corrosion > 1 mm/yr for all candidate alloys in brine
- Package failure < 1,000 h

**Timeline / cost.** 9-12 months, ~$200-400k (autoclave rig and packaging development).

## Appendix: most-cited papers in corpus

- 2017: Utilizing supercritical geothermal systems: a review of past ventures and ongoing research activities (Geothermal Energy, 238 cit., [doi](https://doi.org/10.1186/s40517-017-0075-y), evidence: unspecified)
- 2015: Geologic controls on supercritical geothermal resources above magmatic intrusions (Nature Communications, 164 cit., [doi](https://doi.org/10.1038/ncomms8837), evidence: both)
- 2019: The risks of long-term re-injection in supercritical geothermal systems (Nature Communications, 132 cit., [doi](https://doi.org/10.1038/s41467-019-12146-0), evidence: both)
- 2019: Numerical simulation of a Deep Borehole Heat Exchanger in the Krafla geothermal system (International Journal of Heat and Mass Transfer, 106 cit., [doi](https://doi.org/10.1016/J.IJHEATMASSTRANSFER.2019.118496), evidence: both)
- 2018: Electronics and Packaging Intended for Emerging Harsh Environment Applications: A Review (IEEE Transactions on Very Large Scale Integration (vlsi) Systems, 87 cit., [doi](https://doi.org/10.1109/TVLSI.2018.2834499), evidence: unspecified)
- 2020: High temperature gas sensor based on novel Pt single atoms@SnO2 nanorods@SiC nanosheets multi-heterojunctions. (ACS Applied Materials and Interfaces, 83 cit., [doi](https://doi.org/10.1021/acsami.0c02160), evidence: unspecified)
- 2019: Development of Pd-Pt functionalized high performance H2 gas sensor based on silicon carbide coated porous silicon for extreme environment applications (Sensors and actuators. B, Chemical, 83 cit., [doi](https://doi.org/10.1016/J.SNB.2018.12.042), evidence: measured)
- 2018: Review of failure modes in supercritical geothermal drilling projects (Geothermal Energy, 79 cit., [doi](https://doi.org/10.1186/s40517-018-0113-4), evidence: measured)
- 2023: Exploring the nonlinear piezoresistive effect of 4H-SiC and developing MEMS pressure sensors for extreme environments (Microsystems & Nanoengineering, 77 cit., [doi](https://doi.org/10.1038/s41378-023-00496-1), evidence: measured)
- 2020: The Iceland Deep Drilling Project at Reykjanes: Drilling into the root zone of a black smoker analog (Journal of Volcanology and Geothermal Research, 76 cit., [doi](https://doi.org/10.1016/J.JVOLGEORES.2018.08.013), evidence: unspecified)
- 2021: Geochemical evidence for the nonexistence of supercritical geothermal fluids at the Yangbajing geothermal field, southern Tibet (Journal of Hydrology, 71 cit., [doi](https://doi.org/10.1016/j.jhydrol.2021.127243), evidence: measured)
- 2018: Fabrication of porous silicon filled Pd/SiC nanocauliflower thin films for high performance H2 gas sensor (Sensors and actuators. B, Chemical, 66 cit., [doi](https://doi.org/10.1016/J.SNB.2018.02.164), evidence: measured)
- 2018: High temperature gas sensing performances of silicon carbide nanosheets with an n–p conductivity transition (RSC Advances, 66 cit., [doi](https://doi.org/10.1039/c8ra02164c), evidence: unspecified)
- 2020: Application of femtosecond laser micromachining in silicon carbide deep etching for fabricating sensitive diaphragm of high temperature pressure sensor (-, 58 cit., [doi](https://doi.org/10.1016/j.sna.2020.112017), evidence: measured)
- 2013: High Temperature Digital and Analogue Integrated Circuits in Silicon Carbide (-, 55 cit., [doi](https://doi.org/10.4028/www.scientific.net/MSF.740-742.1065), evidence: measured)
- 2013: Silicon Carbide-Based Hydrogen Gas Sensors for High-Temperature Applications (Italian National Conference on Sensors, 52 cit., [doi](https://doi.org/10.3390/s131013575), evidence: measured)
- 2018: Year-long 500°C Operational Demonstration of Up-scaled 4H-SiC JFET Integrated Circuits (Journal of Microelectronics and Electronic Packaging, 52 cit., [doi](https://doi.org/10.4071/IMAPS.729648), evidence: measured)
- 2021: Radiation Hardness of Silicon Carbide upon High-Temperature Electron and Proton Irradiation (Materials, 49 cit., [doi](https://doi.org/10.3390/ma14174976), evidence: unspecified)
- 2015: High Reliability of MEMS Packaged Capacitive Pressure Sensor Employing 3C-SiC for High Temperature (-, 47 cit., [doi](https://doi.org/10.1016/J.EGYPRO.2015.03.279), evidence: measured)
- 2019: An Integrated SiC CMOS Gate Driver for Power Module Integration (IEEE transactions on power electronics, 46 cit., [doi](https://doi.org/10.1109/TPEL.2019.2900324), evidence: measured)

## Method notes

OpenAlex counts use the title_and_abstract.search filter. Crossref counts are bag-of-words relevance totals and are not boolean, so treat them as noise-level context. Metric mentions are regex-detected in abstracts, so they show what authors *report up front*, not what the full papers contain.
