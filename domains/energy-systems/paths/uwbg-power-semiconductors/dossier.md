# Ultra-Wide-Bandgap Power Semiconductors: Triad-Tension Dossier

*Generated 2026-11-05 by `deep_physics_frontier.py`. Corpus: 85 relevant papers (sources: semantic_scholar 65, arxiv 20). Evidence types: measured 42, unspecified 21, both 16, simulation 6.*

## 1. The triad

| Target breakthrough | Physical limit | Deployment reality |
|---|---|---|
| Diamond, beta-Ga2O3 and AlN power switches with far higher breakdown fields than SiC/GaN | No practical p-type doping in Ga2O3; low thermal conductivity of Ga2O3; small, defective diamond substrates | Prototypes are small-area. Yield, reliability and packaging data at kV/high-current scale are scarce |

## 2. Literature volume (OpenAlex title+abstract search, or Semantic Scholar where marked (S2) after OpenAlex rate limits; Crossref bag-of-words totals for comparison only)

| Probe | OpenAlex | Crossref (noisy) | Query |
|---|---:|---:|---|
| `ga2o3_power` | 3358 (S2) | 2518529 | `("Ga2O3" OR "gallium oxide") AND (power OR breakdown)` |
| `ga2o3_p_type` | 948 (S2) | 2092567 | `("Ga2O3" OR "gallium oxide") AND ("p-type" OR "hole conduction" OR NiO)` |
| `ga2o3_thermal` | 489 (S2) | 7165673 | `("Ga2O3" OR "gallium oxide") AND ("thermal management" OR "thermal conductivity" OR "self-heating")` |
| `diamond_power_device` | 1605 (S2) | 2460101 | `diamond AND (MOSFET OR FET OR "power device" OR diode) AND (breakdown OR power)` |
| `aln_power` | 268 (S2) | 2579449 | `("AlN" OR "aluminum nitride" OR AlGaN) AND ("ultra-wide" OR "ultrawide") AND power` |
| `uwbg_reliability` | 2277 (S2) | 484515 | `("Ga2O3" OR "gallium oxide" OR diamond) AND (HTRB OR "high-temperature reverse bias" OR reliability OR "power cycling")` |
| `uwbg_large_area` | 1427 (S2) | 272185 | `("Ga2O3" OR "gallium oxide" OR diamond) AND ("large-area" OR "wafer-scale" OR yield) AND (device OR wafer)` |

## 3. Unmeasured-metric test (share of abstracts mentioning each deployment metric)

| Metric | % of abstracts |
|---|---:|
| long_duration | 8.2% |
| system_efficiency | 2.4% |
| corrosion_rate | 0.0% |
| cost | 23.5% |
| reliability | 35.3% |
| scale | 22.4% |

- Abstracts with **only relative** claims (e.g., '30% better') and no absolute value with units: **1.2%**.
- Abstracts with at least one absolute value with units: 61.2%.
- Long-duration language combined with measured evidence: **7.1%**.
- Simulation-only abstracts: 7.1%.
- Abstracts stating a duration in hours: 1 (median stated 1.0 h, max 1.0 h).

## 4. Prior art

- Beta-Ga2O3 Schottky diodes and MOSFETs with multi-kV breakdown on melt-grown substrates; heterojunctions with p-type NiO as a workaround for missing p-type Ga2O3.
- Diamond FETs using hydrogen-terminated surface conductivity and boron-doped layers; mosaic and heteroepitaxial diamond wafer growth.
- Thermal-management approaches for Ga2O3: substrate thinning, diamond or SiC heat spreaders, bonded composite wafers.

## 5. Tensions to test

### Breakdown field vs. heat removal

Ga2O3's high Baliga figure of merit is offset by thermal conductivity several times below SiC, so self-heating limits current density in practice.

### Device record vs. area

Record breakdown numbers come from small devices. Defect density limits large-area yield.

### Surface conductivity vs. stability

Hydrogen-terminated diamond relies on surface adsorbates, which raises long-term stability questions.

## 6. Author-stated limitations (abstracts, newest first)

- (2026, [doi](https://doi.org/10.1063/5.0353838)) "Constructing p-type nickel oxide (NiO)/n-type gallium oxide (Ga2O3) heterojunction diodes (HJDs) represents a promising strategy to enhance the performance of beta-phase Ga2O3 power diodes, yet their poor electrical and thermal stability remains a critical bottleneck that limits practical applications."
- (2026, [doi](https://doi.org/10.1116/6.0005829)) "However, the effectiveness of the Pt layer has not been systematically established through a direct comparison of Ti/Pt/Au and Ti/Au electrodes."
- (2026, [doi](https://doi.org/10.1116/6.0005829)) "At T ≥ 500 °C, however, the Ti/Pt/Au and Ti/Au electrodes exhibited distinctly different behaviors."
- (2026, [doi](https://doi.org/10.1021/acsaelm.6c01860)) "Although enhanced ON-state drain current was achieved, the breakdown voltage decreased from 850 to 641 V, highlighting the trade-off between current-driving capability and breakdown voltage."
- (2026, [doi](https://doi.org/10.1063/5.0344720)) "In β-Ga2O3 MOS-type trench diodes, electro-thermal performance is strongly limited by poor trench-sidewall interface quality induced by anisotropic dry etching."
- (2026, [doi](https://doi.org/10.1063/5.0344720)) "However, the orientation-dependent impact of interface states on device reliability and the underlying physical mechanisms remain unclear."
- (2026, [doi](https://doi.org/10.1021/acs.cgd.6c00857)) "
 β-Ga2O3 is a promising ultrawide-bandgap semiconductor for high-power electronics; however, the realization of thick, low-defect drift layers at high growth rates remains challenging."
- (2026, [doi](https://doi.org/10.9734/air/2026/v27i61750)) "However, translating material- and interface-level thermal improvements into reliable device and converter performance remains challenging because of differences in operating conditions and electro-thermal constraints."
- (2026, [doi](https://doi.org/10.1063/5.0353883)) "However, their response to proton irradiation and the associated degradation mechanisms remain insufficiently understood."
- (2026, [doi](https://doi.org/10.1063/5.0350758)) "Soft x-ray tomography has been used in tokamaks for decades to interrogate a wide variety of phenomena; however, the standard silicon diodes coupled with beryllium filters will not be able to survive the high heat and neutron fluxes present in burning plasma devices like SPARC."
- (2026, [doi](https://doi.org/10.1063/5.0352250)) "However, high-quality AlN epitaxy on large-area sapphire substrates remains challenging due to high dislocation density, residual stress, and doping-induced strain in conventional metal-organic chemical vapor deposition (MOCVD)."
- (2026, [arXiv:2603.26958](https://arxiv.org/abs/2603.26958)) "Gallium oxide is an ultra-wide bandgap semiconductor with exceptional properties for power electronics and UV-C optoelectronics, but its behavior under illumination remains poorly understood."

## 7. Falsifiable hypotheses

### UWBG-H1
- **Hypothesis:** Ga2O3 MOSFETs on bonded Ga2O3-on-SiC or diamond composite substrates sustain at least 2x the continuous current density of bulk-substrate devices at the same junction temperature.
- **Falsified if:** Improvement below 1.3x, or bonding interface degradation under thermal cycling.

### UWBG-H2
- **Hypothesis:** NiO/Ga2O3 heterojunction diodes show less than 10% leakage-current increase after 1,000 h high-temperature reverse bias (HTRB) at 80% rated voltage, 150 C.
- **Falsified if:** Leakage increase above 50% or catastrophic failure in more than 10% of devices.

## 8. Protocol

**Objective.** Measure thermal and reliability limits of UWBG power devices at practical current densities.

**Rig.**
- Device sets on bulk vs. composite substrates
- Thermoreflectance or Raman thermography for junction temperature
- HTRB and power-cycling stations
- Curve tracer for breakdown and leakage

**Metrics.** Junction-to-case thermal resistance; Continuous current at fixed Tj; Leakage drift over HTRB; Power-cycling lifetime

**Kill criteria.**
- Thermal improvement < 1.3x
- Leakage increase > 50% in HTRB

**Timeline / cost.** 9-12 months with device access, ~$150-300k.

## Appendix: most-cited papers in corpus

- 2022: Ultra-wide bandgap semiconductor Ga2O3 power diodes (Nature Communications, 584 cit., [doi](https://doi.org/10.1038/s41467-022-31664-y), evidence: measured)
- 2018: Perspective: Ga2O3for ultra-high power rectifiers and MOSFETS (Journal of Applied Physics, 567 cit., [doi](https://doi.org/10.1063/1.5062841), evidence: measured)
- 2020: The 2020 UV emitter roadmap (Journal of Physics D: Applied Physics, 421 cit., [doi](https://doi.org/10.1088/1361-6463/aba64c), evidence: measured)
- 2019: Review of Ga2O3-based optoelectronic devices (-, 414 cit., [doi](https://doi.org/10.1016/j.mtphys.2019.100157), evidence: unspecified)
- 2018: β-Ga2O3 for wide-bandgap electronics and optoelectronics (Semiconductor Science and Technology, 371 cit., [doi](https://doi.org/10.1088/1361-6641/AADF78), evidence: measured)
- 2020: Ultrahigh thermal conductivity in isotope-enriched cubic boron nitride (Science, 307 cit., [doi](https://doi.org/10.1126/science.aaz6149), evidence: measured)
- 2019: Diamond power devices: state of the art, modelling, figures of merit and future perspective (Journal of Physics D: Applied Physics, 284 cit., [doi](https://doi.org/10.1088/1361-6463/ab4eab), evidence: both)
- 2018: An Overview of the Ultrawide Bandgap Ga2O3 Semiconductor-Based Schottky Barrier Diode for Power Electronics Application (Nanoscale Research Letters, 245 cit., [doi](https://doi.org/10.1186/s11671-018-2712-1), evidence: unspecified)
- 2016: High-Performance Depletion/Enhancement-ode $\beta$ -Ga2O3 on Insulator (GOOI) Field-Effect Transistors With Record Drain Currents of 600/450 mA/mm (IEEE Electron Device Letters, 243 cit., [doi](https://doi.org/10.1109/LED.2016.2635579), evidence: measured)
- 2015: Aluminum nitride nanowire light emitting diodes: Breaking the fundamental bottleneck of deep ultraviolet light sources (Scientific Reports, 221 cit., [doi](https://doi.org/10.1038/srep08332), evidence: measured)
- 2019: A universal method for large-yield and high-concentration exfoliation of two-dimensional hexagonal boron nitride nanosheets (Materials Today, 218 cit., [doi](https://doi.org/10.1016/J.MATTOD.2018.10.039), evidence: unspecified)
- 2022: β-Ga2O3 material properties, growth technologies, and devices: a review (AAPPS Bulletin, 206 cit., [doi](https://doi.org/10.1007/s43673-021-00033-0), evidence: unspecified)
- 2020: A 1.86-kV double-layered NiO/β-Ga2O3 vertical p–n heterojunction diode (-, 189 cit., [doi](https://doi.org/10.1063/5.0010052), evidence: both)
- 2018: 1.85 kV Breakdown Voltage in Lateral Field-Plated Ga2O3 MOSFETs (IEEE Electron Device Letters, 184 cit., [doi](https://doi.org/10.1109/LED.2018.2859049), evidence: both)
- 2023: An avalanche-and-surge robust ultrawide-bandgap heterojunction for power electronics (Nature Communications, 183 cit., [doi](https://doi.org/10.1038/s41467-023-40194-0), evidence: unspecified)
- 2024: Recent Advanced Ultra‐Wide Bandgap β‐Ga2O3 Material and Device Technologies (Advanced Electronic Materials, 154 cit., [doi](https://doi.org/10.1002/aelm.202300844), evidence: simulation)
- 2021: Progress in state-of-the-art technologies of Ga2O3 devices (Journal of Physics D: Applied Physics, 152 cit., [doi](https://doi.org/10.1088/1361-6463/abe158), evidence: simulation)
- 2020: 1-kV Sputtered p-NiO/n-Ga2O3 Heterojunction Diodes With an Ultra-Low Leakage Current Below $1~\mu$ A/cm2 (IEEE Electron Device Letters, 152 cit., [doi](https://doi.org/10.1109/LED.2020.2967418), evidence: measured)
- 2019: Thermal conductance across β-Ga2O3-diamond van der Waals heterogeneous interfaces (APL Materials, 149 cit., [doi](https://doi.org/10.1063/1.5089559), evidence: measured)
- 2020: Progress of Ultra-Wide Bandgap Ga2O3 Semiconductor Materials in Power MOSFETs (IEEE transactions on power electronics, 148 cit., [doi](https://doi.org/10.1109/TPEL.2019.2946367), evidence: both)

## Method notes

OpenAlex counts use the title_and_abstract.search filter. Crossref counts are bag-of-words relevance totals and are not boolean, so treat them as noise-level context. Metric mentions are regex-detected in abstracts, so they show what authors *report up front*, not what the full papers contain.
