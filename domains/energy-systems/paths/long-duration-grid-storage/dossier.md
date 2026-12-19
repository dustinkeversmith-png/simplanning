# Long-Duration Non-Lithium Grid Storage Chemistry: Triad-Tension Dossier

*Generated 2026-11-05 by `deep_physics_frontier.py`. Corpus: 97 relevant papers (sources: semantic_scholar 77, arxiv 20). Evidence types: simulation 6, unspecified 41, measured 35, both 15.*

## 1. The triad

| Target breakthrough | Physical limit | Deployment reality |
|---|---|---|
| Multi-day grid storage at very low capital cost per kWh (iron-air, low-cost flow chemistries) | Parasitic hydrogen evolution on iron electrodes, self-discharge, round-trip efficiency limits of metal-air chemistry | Grid value depends on months-long idle behaviour, while most papers report hundreds of fast cycles |

## 2. Literature volume (OpenAlex title+abstract search, or Semantic Scholar where marked (S2) after OpenAlex rate limits; Crossref bag-of-words totals for comparison only)

| Probe | OpenAlex | Crossref (noisy) | Query |
|---|---:|---:|---|
| `iron_air` | 280 (S2) | 1194575 | `"iron-air" OR "iron air battery"` |
| `iron_air_her` | 87 (S2) | 2605952 | `("iron-air" OR "iron electrode") AND "hydrogen evolution"` |
| `iron_air_self_discharge` | 14 (S2) | 2615524 | `("iron-air" OR "iron electrode") AND "self-discharge"` |
| `flow_battery_all` | 13196 (S2) | 1272263 | `"flow battery" OR "redox flow"` |
| `membraneless_flow` | 117 (S2) | 2557285 | `("membraneless" OR "membrane-free") AND ("flow battery" OR "redox flow")` |
| `flow_calendar_life` | 20 (S2) | 4230500 | `("flow battery" OR "iron-air") AND ("calendar life" OR "calendar aging")` |
| `ldes_cost_kwh` | 147 (S2) | 4272700 | `("long-duration energy storage" OR "long duration energy storage") AND ("$/kWh" OR "capital cost" OR "levelized")` |

## 3. Unmeasured-metric test (share of abstracts mentioning each deployment metric)

| Metric | % of abstracts |
|---|---:|
| long_duration | 19.6% |
| system_efficiency | 3.1% |
| corrosion_rate | 0.0% |
| cost | 60.8% |
| reliability | 41.2% |
| scale | 24.7% |

- Abstracts with **only relative** claims (e.g., '30% better') and no absolute value with units: **2.1%**.
- Abstracts with at least one absolute value with units: 38.1%.
- Long-duration language combined with measured evidence: **14.4%**.
- Simulation-only abstracts: 6.2%.
- Abstracts stating a duration in hours: 8 (median stated 756.0 h, max 2250.0 h).

## 4. Prior art

- Iron-air batteries are under commercial development for 100-hour storage. Sulfide additives (e.g., Bi2S3, FeS) are known HER suppressors on iron anodes.
- All-iron and other low-cost aqueous flow batteries, and membrane-free (immiscible-electrolyte or laminar-flow) cell concepts.
- Round-trip efficiency of iron-air is typically reported far below Li-ion, with HER and oxygen-electrode overpotentials dominant.

## 5. Tensions to test

### Cycles vs. calendar

Capacity retention is reported over cycles. Self-discharge and HER during multi-week rest are rarely measured, though they decide multi-day economics.

### Additive benefit vs. additive depletion

HER-suppressing additives can leach or deplete. Long-term additive inventory is seldom tracked.

### Cell cost vs. system cost

$/kWh claims are often materials-only, while balance of plant dominates at low energy cost.

## 6. Author-stated limitations (abstracts, newest first)

- (2026, [doi](https://doi.org/10.20961/equilibrium.v10i1.122378)) "However, increasing the current to 0.70 A decreased the removal efficiency, presumably because of competing reactions, including hydrogen evolution and H₂O₂ decomposition."
- (2026, [doi](https://doi.org/10.1002/anie.5007458)) "The development of aqueous iron-metal batteries (AIBs) is critically hindered by the severe parasitic hydrogen evolution reaction (HER) at the anodes and the resulting structural degradation of the cathode."
- (2026, [doi](https://doi.org/10.1002/rar2.70454)) "However, severe hydrogen evolution reaction (HER) occurs during cycling, which significantly impacts battery lifespan."
- (2026, [doi](https://doi.org/10.1039/d6sc04548k)) "In aqueous iron-ion batteries, the reversible plating and stripping of iron anodes are hindered by the hydrogen evolution reaction (HER), which is thermodynamically favored over Fe2+ electroplating in acidic electrolytes."
- (2026, [doi](https://doi.org/10.1149/ma2026-012207mtgabs)) "However, practical implementation has been hindered by parasitic hydrogen evolution during charging and the accumulation of electrochemically inactive Fe
 3
 O
 4
 during discharge."
- (2026, [doi](https://doi.org/10.1149/ma2026-0158131mtgabs)) "Despite the high theoretical capacity afforded by 3-electron transfer at the iron anode, the usable capacity of the cell is limited by the parasitic hydrogen evolution reaction (HER) on charge."
- (2026, [doi](https://doi.org/10.1002/adfm.202531076)) "However, their development is hindered by dendrite growth, hydrogen evolution reaction (HER) at the anode, and low discharge voltage."
- (2026, [doi](https://doi.org/10.1155/er/9360911)) "However, the deactivation of iron‐based active materials caused by passivation and hydrogen evolution reaction (HER) during cyclic charge–discharge processes severely limits their rate performance and cycling stability."
- (2026, [doi](https://doi.org/10.1039/d6mh01712f)) "While promising for grid-scale energy storage, redox flow batteries (RFBs) are hindered by ion-exchange membranes that are costly, impose conductivity-selectivity trade-offs, and undergo long-term degradation."
- (2026, [doi](https://doi.org/10.3390/su182110961)) "Third, it synthesizes cost and emissions outcomes across case studies, identifying a consistent trade-off between low-cost partial diesel offset and high-cost full site decarbonization."
- (2026, [doi](https://doi.org/10.1002/adma.75512)) "However, insufficient energy efficiency and power density limit practical deployment, while the interfacial kinetic origin of these losses remains unclear."
- (2026, [doi](https://doi.org/10.1002/adma.75512)) "Here, we identify sluggish outer-sphere electron-transfer kinetics of Fe-chelate anolytes as a key kinetic bottleneck governing polarization in alkaline AIRFBs and further link this bottleneck to limited outer Helmholtz plane (OHP)-region accessibility and weak interfacial electronic coupling."

## 7. Falsifiable hypotheses

### LDES-H1
- **Hypothesis:** Iron anodes with sulfide additives lose less than 1% capacity per week to self-discharge over a 12-week rest, while additive-free controls lose more than 5% per week.
- **Falsified if:** Additive anodes exceed 2%/week self-discharge, or the benefit disappears after the first 4 weeks (additive depletion).

### LDES-H2
- **Hypothesis:** HER current measured by gas chromatography during rest correlates with capacity loss (r > 0.8), so in-situ H2 measurement can replace months-long capacity tests as a screening metric.
- **Falsified if:** Correlation below 0.5 across additive formulations.

## 8. Protocol

**Objective.** Quantify calendar self-discharge and HER for low-cost iron electrodes over months, not cycles.

**Rig.**
- Sealed three-electrode cells with headspace gas sampling (GC-TCD for H2)
- Multichannel potentiostat, temperature-controlled chamber
- Additive matrix: none, Bi2S3, FeS, organosulfur, at 2-3 loadings

**Metrics.** Self-discharge (%/week); H2 evolution rate (umol/h/cm2); Coulombic and round-trip efficiency; Additive concentration over time (ICP)

**Kill criteria.**
- Self-discharge > 2%/week with best additive
- Round-trip efficiency below 40% at C/100

**Timeline / cost.** 6 months (12-week rest + screening), ~$80-150k.

## Appendix: most-cited papers in corpus

- 2014: Pathways to Low Cost Electrochemical Energy Storage: A Comparison of Aqueous and Nonaqueous Flow Batteries (-, 519 cit., [doi](https://doi.org/10.1039/C4EE02158D), evidence: unspecified)
- 2017: Recent developments in organic redox flow batteries: A critical review (-, 420 cit., [doi](https://doi.org/10.1016/J.JPOWSOUR.2017.05.057), evidence: unspecified)
- 2012: Membranes for Redox Flow Battery Applications (Membranes, 385 cit., [doi](https://doi.org/10.3390/membranes2020275), evidence: unspecified)
- 2018: An overview of progress in electrolytes for secondary zinc-air batteries and other storage systems based on zinc (-, 343 cit., [doi](https://doi.org/10.1016/J.EST.2017.12.004), evidence: unspecified)
- 2019: Corrosion inhibition of mild steel in 1 M HCl solution by ethanolic extract of eco-friendly Mangifera indica (mango) leaves: Electrochemical, molecular dynamics, Monte Carlo and ab initio study (Applications of Surface Science, 297 cit., [doi](https://doi.org/10.1016/J.APSUSC.2018.09.029), evidence: simulation)
- 2017: Progress and directions in low-cost redox flow batteries for large-scale energy storage (-, 181 cit., [doi](https://doi.org/10.1093/NSR/NWW098), evidence: unspecified)
- 2022: Reversible Redox Chemistry in Pyrrolidinium‐Based TEMPO Radical and Extended Viologen for High‐Voltage and Long‐Life Aqueous Redox Flow Batteries (Advanced Energy Materials, 114 cit., [doi](https://doi.org/10.1002/aenm.202103478), evidence: unspecified)
- 2019: Chelated Chromium Electrolyte Enabling High-Voltage Aqueous Flow Batteries (Joule, 112 cit., [doi](https://doi.org/10.1016/J.JOULE.2019.07.002), evidence: measured)
- 2018: Eutectic Electrolytes for High-Energy-Density Redox Flow Batteries (ACS Energy Letters, 93 cit., [doi](https://doi.org/10.1021/ACSENERGYLETT.8B01899), evidence: unspecified)
- 2018: Improvements to the Coulombic Efficiency of the Iron Electrode for an All-Iron Redox-Flow Battery (-, 84 cit., [doi](https://doi.org/10.1149/2.0451809JES), evidence: unspecified)
- 2023: Modular dimerization of organic radicals for stable and dense flow battery catholyte (Nature Energy, 78 cit., [doi](https://doi.org/10.1038/s41560-023-01320-w), evidence: measured)
- 2023: Progresses and Perspectives of All‐Iron Aqueous Redox Flow Batteries (Advanced Functional Materials, 77 cit., [doi](https://doi.org/10.1002/adfm.202302077), evidence: unspecified)
- 2022: High-power Near-neutral Aqueous All Organic Redox Flow Battery Enabled with a Pair of Anionic Redox Species. (Angewandte Chemie, 74 cit., [doi](https://doi.org/10.1002/anie.202208223), evidence: measured)
- 2022: High-energy and low-cost membrane-free chlorine flow battery (Nature Communications, 74 cit., [doi](https://doi.org/10.1038/s41467-022-28880-x), evidence: unspecified)
- 2020: Flow battery production: Materials selection and environmental impact (Journal of Cleaner Production, 71 cit., [doi](https://doi.org/10.1016/j.jclepro.2020.121740), evidence: unspecified)
- 2018: Zn-based eutectic mixture as anolyte for hybrid redox flow batteries (Scientific Reports, 69 cit., [doi](https://doi.org/10.1038/s41598-018-24059-x), evidence: unspecified)
- 2023: Decoupling Activation and Transport by Electron‐Regulated Atomic‐Bi Harnessed Surface‐to‐Pore Interface for Vanadium Redox Flow Battery (Advances in Materials, 68 cit., [doi](https://doi.org/10.1002/adma.202305415), evidence: measured)
- 2021: N-alkyl-carboxylate-functionalized anthraquinone for long-cycling aqueous redox flow batteries (-, 66 cit., [doi](https://doi.org/10.1016/J.ENSM.2021.01.019), evidence: unspecified)
- 2015: The Role of Sulfide Additives in Achieving Long Cycle Life Rechargeable Iron Electrodes in Alkaline Batteries (-, 65 cit., [doi](https://doi.org/10.1149/2.0741509JES), evidence: measured)
- 2021: Low-cost manganese dioxide semi-solid electrode for flow batteries (Joule, 65 cit., [doi](https://doi.org/10.1016/j.joule.2021.07.010), evidence: measured)

## Method notes

OpenAlex counts use the title_and_abstract.search filter. Crossref counts are bag-of-words relevance totals and are not boolean, so treat them as noise-level context. Metric mentions are regex-detected in abstracts, so they show what authors *report up front*, not what the full papers contain.
