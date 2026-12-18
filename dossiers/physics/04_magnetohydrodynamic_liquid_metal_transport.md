# MHD Liquid-Metal Pumping & Metering for Industrial Heat: Triad-Tension Dossier

*Generated 2026-11-05 by `deep_physics_frontier.py`. Corpus: 87 relevant papers (sources: semantic_scholar 67, arxiv 20). Evidence types: measured 29, both 27, unspecified 16, simulation 15.*

## 1. The triad

| Target breakthrough | Physical limit | Deployment reality |
|---|---|---|
| Valve-free electromagnetic pumping and non-invasive metering of liquid metals for high-temperature industrial and solar-thermal heat transfer | Low electromagnetic pump efficiency, wall erosion, coil insulation limits at high temperature, ultrasonic coupling losses | Industrial adoption needs multi-year reliability data and efficiency comparable to mechanical pumps |

## 2. Literature volume (OpenAlex title+abstract search, or Semantic Scholar where marked (S2) after OpenAlex rate limits; Crossref bag-of-words totals for comparison only)

| Probe | OpenAlex | Crossref (noisy) | Query |
|---|---:|---:|---|
| `em_pump_liquid_metal` | 414 (S2) | 192396 | `("electromagnetic pump" OR "induction pump" OR "MHD pump") AND ("liquid metal" OR sodium OR "lead-bismuth" OR tin)` |
| `em_pump_efficiency` | 159 (S2) | 1198365 | `("electromagnetic pump" OR "induction pump") AND efficiency` |
| `liquid_metal_csp` | 36 (S2) | 986780 | `"liquid metal" AND ("concentrating solar" OR "solar thermal") AND ("heat transfer fluid" OR HTF)` |
| `ultrasonic_liquid_metal_flow` | 255 (S2) | 3085379 | `(ultrasonic OR "ultrasound Doppler") AND ("liquid metal") AND (flow OR velocimetry OR flowmeter)` |
| `em_pump_long_duration` | 12 (S2) | 2371249 | `("electromagnetic pump" OR "induction pump") AND ("long-term" OR endurance OR "hours of operation")` |
| `industrial_heat_liquid_metal` | 115 (S2) | 5706450 | `"liquid metal" AND ("process heat" OR "industrial heat" OR "thermal storage")` |

## 3. Unmeasured-metric test (share of abstracts mentioning each deployment metric)

| Metric | % of abstracts |
|---|---:|
| long_duration | 10.3% |
| system_efficiency | 1.1% |
| corrosion_rate | 0.0% |
| cost | 19.5% |
| reliability | 24.1% |
| scale | 6.9% |

- Abstracts with **only relative** claims (e.g., '30% better') and no absolute value with units: **1.1%**.
- Abstracts with at least one absolute value with units: 34.5%.
- Long-duration language combined with measured evidence: **5.7%**.
- Simulation-only abstracts: 17.2%.
- Abstracts stating a duration in hours: 2 (median stated 3004.0 h, max 5000.0 h).

## 4. Prior art

- Annular linear induction pumps and conduction pumps for liquid sodium and lead-alloy loops; electromagnetic pumps in metallurgy (aluminium casting).
- Ultrasonic Doppler velocimetry and transit-time flowmeters with waveguides for opaque liquid metals.
- Liquid-metal heat-transfer fluids (sodium, lead-bismuth, tin) proposed for concentrating solar power.

## 5. Tensions to test

### Efficiency at scale

EM pump efficiency is often well below mechanical pumps at small scale. Whether it improves at industrial flow rates is rarely measured end-to-end.

### Coil temperature vs. fluid temperature

Coil insulation limits force cooling, which lowers system efficiency.

### Simulation vs. loop data

MHD pump designs are commonly validated by simulation, with fewer long-duration loop tests.

## 6. Author-stated limitations (abstracts, newest first)

- (2026, [doi](https://doi.org/10.3390/aerospace13080726)) "Liquid metal, due to its extremely high thermal conductivity, wide liquid phase temperature range, low Prandtl number and electromagnetic pump driving capability, has become a key technology for breaking through the bottleneck of high-heat-flux thermal protection."
- (2026, [doi](https://doi.org/10.1002/ente.70662)) "However, liquid metals are highly corrosive."
- (2026, [doi](https://doi.org/10.1016/j.ultras.2026.108214)) "Conventional contact ultrasound imaging, however, is limited in these applications because transducers are highly sensitive to harsh conditions, since harsh environment already include elevated temperatures, often resulting in device failure."
- (2025, [doi](https://doi.org/10.1117/12.3062476)) "However, this method lacks mass efficiency."
- (2025, [doi](https://doi.org/10.1002/admt.202401372)) "Duplicating this performance in an artificial system has, however, remained challenging."
- (2025, [doi](https://doi.org/10.1002/est2.70305)) "However, reducing costs, especially for storage media, is essential for broader adoption."
- (2025, [doi](https://doi.org/10.52825/solarpaces.v3i.2465)) "However, the effects at lower temperatures are more poorly understood, which is crucial to studying solar thermal power plant systems."
- (2025, [doi](https://doi.org/10.52825/solarpaces.v3i.2465)) "However, no evidence of LME was found in the 316L-sodium pair at temperatures up to 300 ℃."
- (2025, [arXiv:2505.08512](https://arxiv.org/abs/2505.08512)) "However, due to the poor wettability of liquid metal on most solid substrates and the complex magnetohydrodynamic (MHD), the realization of stable free surface flow on PFCs surface is challenging."
- (2024, [doi](https://doi.org/10.1088/1361-6501/ad82fc)) "Accurately measuring the velocity field (VF) of liquid metals is essential for optimizing and controlling high-temperature industrial processes, yet remains a challenging task despite the numerous existing velocimetry techniques."
- (2024, [doi](https://doi.org/10.1115/ht2024-130602)) "As a result, power cycle pressures and temperatures are not limited by heat transfer fluids, heat exchanger designs, or tube leakage concerns."
- (2024, [doi](https://doi.org/10.1016/j.net.2024.01.036)) "However, due to its strong corrosive and high operating temperature, it is difficult to accurately measure the flow rate in long-term operating conditions."

## 7. Falsifiable hypotheses

### MHD-H1
- **Hypothesis:** An annular linear induction pump with high-temperature ceramic-insulated coils reaches over 30% wire-to-fluid efficiency on a liquid-tin loop at 600 C without active coil cooling.
- **Falsified if:** Efficiency below 15%, or coil insulation failure within 500 h.

### MHD-H2
- **Hypothesis:** A waveguide ultrasonic transit-time flowmeter stays within 2% of a reference (calorimetric or EM) flow measurement over 1,000 h at 600 C.
- **Falsified if:** Drift beyond 5% within 1,000 h.

## 8. Protocol

**Objective.** Produce long-duration efficiency and metering-accuracy data for EM pumps on high-temperature liquid-metal loops.

**Rig.**
- Closed liquid-tin loop (stainless or refractory-lined), 400-700 C, inert cover gas
- Annular linear induction pump with instrumented coils, wattmeter on supply
- Reference flow measurement plus clamp-on/waveguide ultrasonic meter

**Metrics.** Wire-to-fluid efficiency; Developed pressure vs. flow; Coil temperature; Flowmeter error vs. reference over time; Wall erosion (mm/yr)

**Kill criteria.**
- Efficiency < 15%
- Flowmeter drift > 5%
- Coil failure < 500 h

**Timeline / cost.** 9-15 months, ~$250-500k (loop construction dominates).

## Appendix: most-cited papers in corpus

- 2019: Experimental investigation of galinstan based minichannel cooling for high heat flux and large heat power thermal management (Energy Conversion and Management, 150 cit., [doi](https://doi.org/10.1016/J.ENCONMAN.2019.02.010), evidence: measured)
- 2016: Investigation of the factors influencing cavitation intensity during the ultrasonic treatment of molten aluminium (-, 99 cit., [doi](https://doi.org/10.1016/J.MATDES.2015.11.010), evidence: measured)
- 2014: Liquid Metal as a Heat Transport Fluid for Thermal Solar Power Applications (-, 78 cit., [doi](https://doi.org/10.1016/J.EGYPRO.2014.03.068), evidence: measured)
- 2016: Calibration and performance assessment of an innovative high-temperature cavitometer (-, 66 cit., [doi](https://doi.org/10.1016/J.SNA.2016.01.024), evidence: measured)
- 2018: Liquid Metal Magnetohydrodynamic Pump for Junction Temperature Control of Power Modules (IEEE transactions on power electronics, 52 cit., [doi](https://doi.org/10.1109/TPEL.2018.2806622), evidence: both)
- 2020: Thermal and thermodynamic benchmarking of liquid heat transfer fluids in a high concentration ratio parabolic trough solar collector system (-, 51 cit., [doi](https://doi.org/10.1016/j.molliq.2020.114151), evidence: simulation)
- 2015: Conceptual study of central receiver systems with liquid metals as efficient heat transfer fluids (-, 47 cit., [doi](https://doi.org/10.1016/J.EGYPRO.2015.03.074), evidence: unspecified)
- 2019: Thermophysical, environmental, and compatibility properties of nitrate and nitrite containing molten salts for medium temperature CSP applications: A critical review (Journal of the European Ceramic Society, 44 cit., [doi](https://doi.org/10.1016/J.JEURCERAMSOC.2018.07.057), evidence: unspecified)
- 2019: Oxidative passivation of Fe–Cr–Al steels in lead-bismuth eutectic under oxygen-controlled static conditions at 700° and 800 °C (Journal of Nuclear Materials, 44 cit., [doi](https://doi.org/10.1016/J.JNUCMAT.2019.06.004), evidence: measured)
- 2023: Progress and opportunities in corrosion mitigation in heat transfer fluids for next-generation concentrating solar power (Renewable Energy, 42 cit., [doi](https://doi.org/10.1016/j.renene.2023.01.044), evidence: unspecified)
- 2017: Effects of Grain Size on Ultrasonic Attenuation in Type 316L Stainless Steel (Materials, 39 cit., [doi](https://doi.org/10.3390/ma10070753), evidence: both)
- 2023: Synthesis of Planet‐Like Liquid Metal Nanodroplets with Promising Properties for Catalysis (Advanced Functional Materials, 37 cit., [doi](https://doi.org/10.1002/adfm.202304248), evidence: measured)
- 2021: 3D Visible‐Light‐Driven Plasmonic Oxide Frameworks Deviated from Liquid Metal Nanodroplets (Advanced Functional Materials, 35 cit., [doi](https://doi.org/10.1002/adfm.202106397), evidence: both)
- 2021: Printability regimes of pure metals using contactless magnetohydrodynamic drop-on-demand actuation (-, 33 cit., [doi](https://doi.org/10.1063/5.0050354), evidence: both)
- 2007: Research and development of radiation resistant ultrasonic sensors for quasi-image forming systems in a liquid lead-bismuth (Ultrasound, 32 cit., [doi](https://doi.org/10.5755/j01.u.62.3.17028), evidence: measured)
- 2014: Liquid metal technology for concentrated solar power systems: Contributions by the German research program (-, 30 cit., [doi](https://doi.org/10.3934/ENERGY.2014.1.89), evidence: unspecified)
- 2021: MicroURANUS: Core design for long‐cycle lead‐bismuth‐cooled fast reactor for marine applications (International Journal of Energy Research, 27 cit., [doi](https://doi.org/10.1002/er.6661), evidence: unspecified)
- 2023: A perspective on high‐temperature heat storage using liquid metal as heat transfer fluid (Energy Storage, 27 cit., [doi](https://doi.org/10.1002/est2.530), evidence: unspecified)
- 2020: Development of a reactor for the in situ monitoring of 2D materials growth on liquid metal catalysts, using synchrotron x-ray scattering, Raman spectroscopy, and optical microscopy. (Review of Scientific Instruments, 27 cit., [doi](https://doi.org/10.1063/1.5110656), evidence: both)
- 2022: Experimental investigations on the design of a dual-media thermal energy storage with liquid metal (Applied Thermal Engineering, 26 cit., [doi](https://doi.org/10.1016/j.applthermaleng.2022.118619), evidence: both)

## Method notes

OpenAlex counts use the title_and_abstract.search filter. Crossref counts are bag-of-words relevance totals and are not boolean, so treat them as noise-level context. Metric mentions are regex-detected in abstracts, so they show what authors *report up front*, not what the full papers contain.
