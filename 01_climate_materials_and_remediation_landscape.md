# Advanced Climate Materials & Radical Remediations: Macro-Landscape Dossier

*Generated 2026-11-04 by `compile_frontier_synthesis.py` from `data/raw/climate_papers.json` and arXiv volume telemetry. Sample: **68 unique preprints** across 9 sub-themes; 28 concept-pair intersections measured across the full arXiv corpus.*

## 0. Executive framing

This domain splits into two technical families that rarely cite each other: (i) passive photonic thermal management - polymers and metamaterials that reflect >95% of sunlight and emit strongly in the 8-13 um atmospheric window to reach sub-ambient temperatures with zero energy input; and (ii) destructive remediation of persistent pollutants, centred on breaking the C-F bond (~485 kJ/mol, the strongest single bond to carbon) in PFAS under supercritical, electrochemical, plasma or reductive (hydrated-electron) conditions. Carbon capture and CO2 electroreduction sit alongside as the heavily funded reference class. The single most important finding of this map is a hidden coupling between the two families: the best-performing radiative-cooling polymers are themselves fluoropolymers.

## 1. Measured landscape: volume, growth and maturity

arXiv preprint counts per time window (<=2016 / 2017-2020 / 2021-2023 / 2024-2026). `Growth` is the per-year rate in 2024-26 divided by the per-year rate in 2021-23. `Accel` is that growth divided by the 2017-20 to 2021-23 growth. Maturity labels are relative to this domain's median volume (63).

| Sub-theme | Windows | Total | Growth | Accel | Sampled | Maturity (measured) |
|---|---|---:|---:|---:|---:|---|
| `ml_materials_discovery` | 0 / 14 / 42 / 111 | 167 | 2.78x | 0.7 | 8 | Crowded & accelerating (funded wave) |
| `passive_heat_dissipation` | 29 / 15 / 25 / 42 | 111 | 1.77x | 0.8 | 8 | Crowded & accelerating (funded wave) |
| `supercritical_systems` | 18 / 16 / 25 / 21 | 80 | 0.88x | 0.42 | 8 | Consensus core (saturating) |
| `atmospheric_window_emitters` | 36 / 10 / 9 / 10 | 65 | 1.17x | 0.97 | 8 | Legacy field (pre-2017 peak, now reviving or dormant) |
| `carbon_capture_sorbents` | 0 / 2 / 21 / 40 | 63 | 2.01x | 0.14 | 8 | Crowded & accelerating (funded wave) |
| `pfas_destruction` | 8 / 5 / 18 / 16 | 47 | 0.94x | 0.19 | 7 | Thin / stalled frontier |
| `pdrc_polymers` | 1 / 13 / 16 / 12 | 42 | 0.79x | 0.48 | 8 | Thin / stalled frontier |
| `co2_electroreduction` | 1 / 5 / 4 / 16 | 26 | 4.21x | 3.95 | 8 | Emerging frontier (small, accelerating) |
| `cf_bond_activation` | 5 / 2 / 4 / 3 | 14 | 0.79x | 0.3 | 6 | Legacy field (pre-2017 peak, now reviving or dormant) |

**Sample year distribution:** 2003: 1, 2004: 1, 2005: 1, 2010: 1, 2013: 1, 2014: 3, 2016: 2, 2018: 1, 2019: 2, 2020: 2, 2021: 2, 2022: 6, 2023: 3, 2024: 8, 2025: 9, 2026: 25

**Dominant arXiv primary categories in sample:** `physics.chem-ph` (14), `cond-mat.mtrl-sci` (9), `physics.app-ph` (8), `physics.flu-dyn` (4), `astro-ph.IM` (4), `physics.optics` (4), `cond-mat.stat-mech` (3), `astro-ph` (2)

**Most frequent bigrams in sampled titles and abstracts (the domain's shared vocabulary):** *passive cooling* (11), *carbon dioxide* (10), *radiative cooling* (10), *functional theory* (9), *density functional* (9), *co2 reduction* (9), *atmospheric window* (7), *supercritical carbon* (6), *machine learning* (6), *direct air* (6), *air capture* (6), *daytime radiative* (5), *theory dft* (5), *passively cooled* (4), *energy consumption* (4), *below ambient* (4), *neural network* (4), *catalyst discovery* (4)

> **Coverage caveat:** arXiv under-indexes wet chemistry and environmental engineering. Absolute counts for PFAS, C-F and supercritical chemistry are lower bounds. Compare them with each other, not with the computing or security domains.

## 2. The Consensus Core: saturated, heavily funded or incremental

### Sub-ambient daytime radiative cooling is solved at the physics level.

Solar reflectance >0.95 combined with 8-13 um emissivity >0.9 is routinely reported in porous polymers (hierarchically porous P(VdF-HFP)), glass-polymer metamaterials, BaSO4/CaCO3 'cooling paints', cooling wood and multilayer photonic stacks. Net cooling power clusters at 60-120 W/m^2 against a ~150 W/m^2 clear-sky ceiling. New papers mostly add 0.5-2 points of reflectance, a new filler, or a new substrate. This is incremental.

*Data check: **MIXED***. `pdrc_polymers`: 42 preprints, growth 0.79x (Thin / stalled frontier); `atmospheric_window_emitters`: 65 preprints, growth 1.17x (Legacy field (pre-2017 peak, now reviving or dormant))

> **Analyst reading of the data check:** PDRC-polymer preprints on arXiv are flat to declining (13 -> 16 -> 12 per window) even as the topic grows in journals. That is a saturation signature: the physics community has moved on while the materials and applied communities iterate. The pre-2017 'atmospheric window' volume is partly astronomy, so that row is labelled legacy.

### Machine-learned screening of catalysts and sorbents is now standard infrastructure.

Open catalyst datasets, universal ML interatomic potentials and active-learning loops are the default way to pre-screen CO2-reduction catalysts and MOF sorbents. The open questions have moved downstream to synthesisability and stability under operating conditions.

*Data check: **MIXED***. `ml_materials_discovery`: 167 preprints, growth 2.78x (Crowded & accelerating (funded wave)); `co2_electroreduction`: 26 preprints, growth 4.21x (Emerging frontier (small, accelerating)); `carbon_capture_sorbents`: 63 preprints, growth 2.01x (Crowded & accelerating (funded wave))

### CO2 electroreduction to C1 products (CO, formate) is a mature optimisation field.

Faradaic efficiencies above 90% for CO on Ag and formate on Sn/Bi are routine. What is left is stability over 1000+ hours, carbonate crossover and system cost, which are engineering problems rather than discovery problems.

*Data check: **CHALLENGED***. `co2_electroreduction`: 26 preprints, growth 4.21x (Emerging frontier (small, accelerating))

> **Analyst reading of the data check:** arXiv indexes very little electrochemistry (the field publishes in ACS/RSC/Elsevier journals), so the low volume reflects coverage, not immaturity. The steep 2024-26 growth shows computational and ML groups moving in. Treat this verdict as a coverage artefact.

### PFAS can be destroyed at lab and pilot scale by several routes.

Supercritical water oxidation (>374 C, >22.1 MPa), electrochemical oxidation on boron-doped diamond, non-thermal plasma, UV/sulfite hydrated-electron reduction and low-temperature NaOH/DMSO decarboxylation of PFCAs all show decay of the parent compound. Separation (GAC, ion exchange, RO) is the deployed default.

*Data check: **MIXED***. `pfas_destruction`: 47 preprints, growth 0.94x (Thin / stalled frontier); `supercritical_systems`: 80 preprints, growth 0.88x (Consensus core (saturating))

> **Analyst reading of the data check:** PFAS destruction is under-indexed on arXiv (47 preprints in total), but every PFAS cross-intersection in Section 3 is near-empty. Even allowing for coverage bias, the computational and physical-science side of PFAS destruction is close to virgin territory.

## 3. The Uncharted Frontier

Each gap is tested against measured concept-pair intersections across all of arXiv. `obs` is the number of preprints containing both concepts. `exp` is the number expected if the concepts were independent within the domain universe, and `lift` = obs/exp. `coverage` is obs divided by the size of the smaller of the two literatures, i.e. the share of that field that ever mentions the other concept. An intersection counts as white space when obs < 15 or coverage < 1%.

### The fluoropolymer paradox in radiative cooling  - data verdict: **SUPPORTED**

Many of the best PDRC materials (PVDF, P(VdF-HFP), PTFE, ETFE films) are fluoropolymers, and those fall inside the scope of broad PFAS restriction proposals. The literature tunes these polymers for optical performance but almost never tests (a) fluorine-free substitutes with the same UV and weathering durability, or (b) what happens to fluorinated coatings at end of life. Two communities that each treat the other's core material as a non-issue.

*Why it stays unaddressed:* The PDRC community optimises optical figures of merit, and the PFAS community targets aqueous contaminants rather than solid articles.

| Intersection | obs | exp | lift | coverage | white space? |
|---|---:|---:|---:|---:|:---:|
| `radiative_cooling` x `pfas` | 0 | 0.21 | 0.0 | 0.0% | yes |
| `radiative_cooling` x `durability` | 12 | 56.68 | 0.21 | 0.6% | yes |
| `radiative_cooling` x `life_cycle` | 1 | 9.91 | 0.1 | 0.1% | yes |

### Fluorine mass-balance closure and products of incomplete destruction  - data verdict: **SUPPORTED**

Most destruction studies report parent-compound disappearance, not full defluorination. Short-chain products (PFBA, TFA) and volatile perfluorocarbons (CF4, C2F6) are rarely quantified. CF4 needs roughly 1400 C to destroy and has a GWP of about 7,400. A 'destruction' route that releases CF4 can turn a water problem into an atmospheric one.

*Why it stays unaddressed:* Off-gas and 19F-NMR/IC mass-balance analytics are costly. Reviewers accept parent decay as the endpoint.

| Intersection | obs | exp | lift | coverage | white space? |
|---|---:|---:|---:|---:|:---:|
| `pfas` x `supercritical` | 0 | 0.01 | 0.0 | 0.0% | yes |
| `pfas` x `cf_bond` | 2 | 0.07 | 28.81 | 4.3% | yes |
| `pfas` x `life_cycle` | 0 | 0.24 | 0.0 | 0.0% | yes |

### Catalytic (turnover-based) cleavage of aliphatic perfluorinated C-F bonds  - data verdict: **SUPPORTED**

Homogeneous C-F activation chemistry concentrates on fluoroarenes and mono- or difluorinated substrates. Turnover-limited, fluoride-tolerant catalysts that work on perfluoroalkyl chains in water are almost absent. Fluoride poisoning of the catalyst is the usual 'too hard' wall.

*Why it stays unaddressed:* Stoichiometric reductants (hydrated electrons, alkali metals) work well enough for papers, while catalyst deactivation by F- is treated as a terminal problem.

| Intersection | obs | exp | lift | coverage | white space? |
|---|---:|---:|---:|---:|:---:|
| `cf_bond` x `electrochemical` | 3 | 4.9 | 0.61 | 0.5% | yes |
| `cf_bond` x `machine_learning` | 11 | 604.16 | 0.02 | 1.8% | yes |
| `cf_bond` x `durability` | 0 | 18.42 | 0.0 | 0.0% | yes |

### Reactor materials for supercritical fluoride chemistry  - data verdict: **SUPPORTED**

SCWO of PFAS produces HF at supercritical conditions, which attacks nickel alloys. Transpiring-wall and sacrificial-liner designs exist, but there are almost no open corrosion-rate data or ML surrogates for liner lifetime.

*Why it stays unaddressed:* Reactor engineering data is held by vendors, and academic chemistry stops at bench autoclaves.

| Intersection | obs | exp | lift | coverage | white space? |
|---|---:|---:|---:|---:|:---:|
| `supercritical` x `durability` | 0 | 2.35 | 0.0 | 0.0% | yes |
| `supercritical` x `machine_learning` | 7 | 76.96 | 0.09 | 8.8% | yes |

### Humid-climate and high-temperature radiative heat rejection  - data verdict: **SUPPORTED**

The 8-13 um window narrows sharply at high precipitable water vapour, which is exactly where cooling demand grows fastest (tropics, South Asia). At device temperatures of 60-90 C the blackbody peak shifts and broadband emitters beat selective ones. 'Passive heat dissipation for electronics' and 'sub-ambient building cooling' are different optimisation problems that share one vocabulary.

*Why it stays unaddressed:* Most field tests run in dry, clear-sky locations (US Southwest, Middle East, northern China), which flatters the metrics.

| Intersection | obs | exp | lift | coverage | white space? |
|---|---:|---:|---:|---:|:---:|
| `radiative_cooling` x `durability` | 12 | 56.68 | 0.21 | 0.6% | yes |

### 3.1 Data-discovered white space (lowest-coverage concept intersections)

These pairs were not hand-picked. They are the concept combinations with the lowest coverage, among concepts with at least 30 preprints each: two established literatures that almost never meet.

| Intersection | obs | smaller field size | coverage | lift |
|---|---:|---:|---:|---:|
| `radiative_cooling` x `cf_bond` | 0 | 628 | 0.00% | 0.0 |
| `cf_bond` x `durability` | 0 | 628 | 0.00% | 0.0 |
| `cf_bond` x `life_cycle` | 0 | 628 | 0.00% | 0.0 |
| `radiative_cooling` x `supercritical` | 0 | 80 | 0.00% | 0.0 |
| `cf_bond` x `supercritical` | 0 | 80 | 0.00% | 0.0 |
| `supercritical` x `durability` | 0 | 80 | 0.00% | 0.0 |
| `radiative_cooling` x `pfas` | 0 | 47 | 0.00% | 0.0 |
| `pfas` x `supercritical` | 0 | 47 | 0.00% | 0.0 |

### 3.2 Verbatim limitation signals from the literature

Sentences from sampled abstracts that contain open-problem, bottleneck or limitation language (the most recent first, at most two per sub-theme):

- (2026, `carbon_capture_sorbents`, [2605.24002](https://arxiv.org/abs/2605.24002)) "Although large language models (LLMs) have demonstrated research capabilities, scaling monolithic agents to manage the rigor and complexity of atomistic research remains a challenge."
- (2026, `pdrc_polymers`, [2606.00565](https://arxiv.org/abs/2606.00565)) "While particle-size optimization is often considered critical for enhancing solar scattering, the role of microsphere diameter once a coating operates in the multiple-scattering regime remains unclear."
- (2026, `co2_electroreduction`, [2606.09612](https://arxiv.org/abs/2606.09612)) "Controlling product selectivity in plasmonic catalysis, particularly in CO2 reduction (CO2R), remains a central unsolved challenge with direct implications for light-driven fuel and chemical synthesis."
- (2026, `carbon_capture_sorbents`, [2606.26438](https://arxiv.org/abs/2606.26438)) "At a representative productivity of 0.5 kg CO2 per kg sorbent per day, energy demand is about 2.5 MJ per kg CO2, surpassing typical productivity, energy tradeoffs, but with water losses of 1.4 to 3.5 kg water per kg CO2 due to evaporation, similar to liquid-based systems."
- (2026, `pdrc_polymers`, [2608.15566](https://arxiv.org/abs/2608.15566)) "However, achieving both strong daytime cooling and vivid, stable colors remains challenging."
- (2026, `passive_heat_dissipation`, [2609.04705](https://arxiv.org/abs/2609.04705)) "Passive cooling eliminates the energy overhead and mechanical failure modes of fans, making it attractive for edge deployment, yet sustained Deep Neural Network (DNN) inference on passively cooled edge Systems-on-Chip (SoCs) is bottlenecked by thermal throttling."
- (2026, `supercritical_systems`, [2609.18183](https://arxiv.org/abs/2609.18183)) "While van der Waals (vdW) interactions are well known to be critically important for water under ambient conditions, the influence of the dispersion correction on the properties of HP-HT water as found in Earth's mantle remains largely unexplored."
- (2026, `ml_materials_discovery`, [2610.38236](https://arxiv.org/abs/2610.38236)) "Chemical kinetics determines molecular stability, reaction selectivity and the evolution of reacting mixtures, but discovering the underlying reaction networks remains challenging."
- (2025, `cf_bond_activation`, [2506.19760](https://arxiv.org/abs/2506.19760)) "CORMO-RAN tackles the trade-off among service availability, scalability, and energy consumption while (i) preserving xApps' internal state to prevent RAN performance degradation during migration; (ii) accounting for xApp diversity in state size and timing constraints; and (iii) implementing several migration strategies and providing guidelines on best strategies to use based on resource availability and requirements."
- (2024, `co2_electroreduction`, [2403.01730](https://arxiv.org/abs/2403.01730)) "However, controlling the selectivity of CO2RR products at low overpotential remains a challenge."
- (2022, `ml_materials_discovery`, [2206.02005](https://arxiv.org/abs/2206.02005)) "To complement the community's ongoing developments, we end with an outlook to some of the important challenges that have yet to be thoroughly explored for large-scale catalyst discovery."
- (2021, `cf_bond_activation`, [2105.06382](https://arxiv.org/abs/2105.06382)) "All this shows that the burden of proof for involvement of hot electrons has not been met."
- (2005, `supercritical_systems`, [cond-mat/0501135](https://arxiv.org/abs/cond-mat/0501135)) "The perimeter and shape complexity scale respectively as $L\sim A^{D/2}$ and $C\sim A^q$ in two scaling regions delimited by $A\approx 10^3$."

### 3.3 Full-text probes (PyMuPDF parse of the newest sampled preprints)

**Generative Design and Graph Neural Network Screening of Novel Bimetallic Alloy Catalysts for the Hydrogen Evolution Reaction** ([2610.41932](https://arxiv.org/abs/2610.41932)), 2 limitation sentences extracted, e.g.:

> The far larger space of novel, as-yetunknown alloys remains largely unexplored.

> Those attempted for Fe13Cu and Fe7Ni5 did not converge within the available computational resources, so these alloys were left for future work.

**Generative discovery of chemical reaction networks** ([2610.38236](https://arxiv.org/abs/2610.38236)), 4 limitation sentences extracted, e.g.:

> Chemical kinetics determines molecular stability, reaction selectivity and the evolution of reacting mixtures, but discovering the underlying reaction networks remains challenging.

> Such routes remain unresolved because quenching is assigned by rules rather than calculated explicitly.

> Carina currently lacks an implicit-solvent treatment, and thermochemical accuracy has not been a primary focus.

> Depth: parent–product connectivity. * Recovered-R stereochemistry differs beyond reﬂection, or remains unresolved. † P6: s007 is shown; expansion used the s786 diastereomer.


## 4. Inter-Domain Cross-Pollination

| Bridge | Direction | arXiv volume (windows) | Total | Status | Recent growth |
|---|---|---|---:|---|---:|
| `ising_inverse_photonic_design` | computing -> climate | 2 / 3 / 1 / 4 | 10 | Virgin (<=10 preprints) | 4.21x |
| `ml_for_pfas` | physical_ai -> climate | 2 / 3 / 9 / 5 | 19 | Nascent (11-60) | 0.58x |
| `prob_hw_for_molecular_sampling` | computing -> climate | 4 / 1 / 6 / 10 | 21 | Nascent (11-60) | 1.75x |
| `neural_operator_reactors` | physical_ai -> climate | 0 / 2 / 7 / 30 | 39 | Nascent (11-60) | 4.51x |
| `radiative_cooling_ml_design` | physical_ai -> climate | 7 / 9 / 8 / 22 | 46 | Nascent (11-60) | 2.89x |
| `rc_for_compute_thermal` | climate -> computing | 107 / 33 / 42 / 58 | 240 | Developing (61-250) | 1.45x |

- **`ising_inverse_photonic_design`** (Virgin (<=10 preprints)): Multilayer and metasurface emitters for the 8-13 um window are discrete combinatorial design problems (material choice and thickness per layer) and map naturally to QUBO. A cheap test bed for Ising hardware on a problem with real value.
- **`ml_for_pfas`** (Nascent (11-60)): ML interatomic potentials trained on C-F scission transition states and fluoride binding can screen catalysts (CLM-3) and predict products of incomplete destruction (CLM-2).
- **`prob_hw_for_molecular_sampling`** (Nascent (11-60)): Catalyst discovery for C-F cleavage is bottlenecked by sampling rare, high-barrier configurations (fluoride-bound intermediates, solvent shells at supercritical density). Physics-native samplers cut the cost per configuration sample. The bridge is real only if CMP-2 holds.
- **`neural_operator_reactors`** (Nascent (11-60)): SCWO reactors fail by salt plugging and corrosion, which are fast, nonlinear and multiphase events. Neural-operator surrogates running inside the control loop are the bridge from physical AI to remediation engineering.
- **`radiative_cooling_ml_design`** (Nascent (11-60)): Calibration bridge: ML inverse design of radiative coolers is expected to be well populated.
- **`rc_for_compute_thermal`** (Developing (61-250)): Edge compute in outdoor enclosures (telecom, roadside units, solar-powered sensors) can reject heat to the sky. At 60-90 C broadband emitters beat 8-13 um-selective ones, so this is a separate design target from building cooling.

## 5. Breakout Research Vectors (falsifiable)

### CLM-1 - Can a fluorine-free polymer radiative cooler match P(VdF-HFP) on optical performance and on 3-year outdoor durability?

- **Hypothesis:** Hierarchically porous polyolefin or silicone matrices with UV-screening inorganic scatterers (e.g., Al2O3/BaSO4/hBN) can keep solar reflectance >=0.95 and 8-13 um emissivity >=0.90, with less than 2% absolute reflectance loss, after 2,000 h ASTM G155 exposure plus 24 months in three Koppen zones (incl. one humid tropical site).
- **Kill criterion (falsifier):** If no fluorine-free formulation keeps a reflectance loss below 3% after 2,000 h of accelerated weathering while the fluoropolymer control stays below 1%, the hypothesis is rejected.
- **Why it is high-leverage:** Removes the regulatory time bomb under the largest deployable passive-cooling material class, and lets PDRC scale under PFAS restrictions.
- **Feasibility / impact (analyst, 1-5):** 4 / 4; horizon 1-3 yr; priority score 18.0 (base 16 + white-space bonus 2.0)

### CLM-2 - Can alkali-amended near-critical water reach >90% fluoride recovery from short-chain PFAS with <1% of fluorine leaving as CF4/C2F6?

- **Hypothesis:** Excess hydroxide below 400 C diverts perfluoroalkyl radicals to stepwise HF elimination and decarboxylation, so they do not recombine into perfluorocarbons. The fluorine mass balance closes when fluoride (IC), residual organofluorine (19F-NMR, TOF/CIC) and off-gas (FTIR/GC-MS) are measured together.
- **Kill criterion (falsifier):** If closed fluorine balances on PFBA/TFA show >5% fluorine unaccounted for or >1% as volatile PFCs at any tested residence time, the hypothesis is rejected.
- **Why it is high-leverage:** Makes 'destruction' auditable. Without closure, PFAS treatment cannot be certified, and short-chain PFAS (the regulatory replacement chemistry) cannot be destroyed with confidence.
- **Feasibility / impact (analyst, 1-5):** 4 / 5; horizon 1-3 yr; priority score 23.0 (base 20 + white-space bonus 3.0)
- **Bridges leveraged:** `neural_operator_reactors` (39 preprints, Nascent (11-60)), `ml_for_pfas` (19 preprints, Nascent (11-60))

### CLM-3 - Is there a fluoride-tolerant catalyst that cleaves aliphatic perfluorinated C-F bonds with a turnover number above 10^4 in water?

- **Hypothesis:** Electrochemically regenerated low-valent metal or main-group centres, screened with ML interatomic potentials that explicitly model fluoride binding and found with probabilistic or Ising samplers over active-site configurations, can avoid fluoride poisoning by spending the bound F- on a sacrificial Lewis acid (e.g., Ca2+ to CaF2).
- **Kill criterion (falsifier):** If the best candidates lose more than 50% activity within 10^3 turnovers whenever [F-] exceeds 10 mM, the fluoride-poisoning wall is fundamental for that chemistry class.
- **Why it is high-leverage:** Moves PFAS destruction from energy-intensive stoichiometric routes to catalytic ones, for orders-of-magnitude lower energy per mole of F.
- **Feasibility / impact (analyst, 1-5):** 2 / 5; horizon 3-7 yr; priority score 13.0 (base 10 + white-space bonus 3.0)
- **Bridges leveraged:** `prob_hw_for_molecular_sampling` (21 preprints, Nascent (11-60)), `ml_for_pfas` (19 preprints, Nascent (11-60))

## Appendix A. Sampled corpus by sub-theme

**`pdrc_polymers`**

- 2026: Robust Radiative Cooling in Functionalizable Silica Microsphere Paints ([2606.00565](https://arxiv.org/abs/2606.00565), `physics.optics`)
- 2026: Flexible Inverse Design of Optical Multilayer Coatings Using Discrete-Continuous Flow Matching ([2607.08392](https://arxiv.org/abs/2607.08392), `physics.optics`)
- 2026: A Passive Daytime Colored Radiative Cooler with DBR-Engineered Color Selectivity ([2608.15566](https://arxiv.org/abs/2608.15566), `physics.app-ph`)
- 2024: Design of radiative cooling paint coating and insights into its sub-ambient cooling behaviour ([2401.11765](https://arxiv.org/abs/2401.11765), `physics.app-ph`)
- 2022: Achieving passive daytime radiative cooling via TiO$_2$/PDMS coating ([2202.09598](https://arxiv.org/abs/2202.09598), `physics.app-ph`)
- 2020: Remarkable Daytime Sub-ambient Radiative Cooling in BaSO4 Nanoparticle Films and Paints ([2011.01161](https://arxiv.org/abs/2011.01161), `physics.app-ph`)
- 2019: Passive radiative cooling impact on commercial crystalline silicon-based photovoltaics ([1912.12154](https://arxiv.org/abs/1912.12154), `physics.app-ph`)
- 2018: Beam-controlled spectral-selective architecture with planar polydimethylsiloxane/metal-films for all-day radiative cooling ([1810.09240](https://arxiv.org/abs/1810.09240), `physics.app-ph`)

**`atmospheric_window_emitters`**

- 2026: Atmosphere mitigation in CMB observations using multi-frequency time-domain component separation ([2607.21432](https://arxiv.org/abs/2607.21432), `astro-ph.IM`)
- 2026: SuMAC: On-sky demonstration of multi-pixel on-chip millimeter-wave spectroscopy at the Large Millimeter Telescope ([2608.03789](https://arxiv.org/abs/2608.03789), `astro-ph.IM`)
- 2024: Wavelength-selective thermal nonreciprocity barely improves sky radiative cooling ([2412.02387](https://arxiv.org/abs/2412.02387), `physics.optics`)
- 2022: Van der Waals heterostructure mid-infrared emitters with electrically controllable polarization states and spectral characteristics ([2210.14098](https://arxiv.org/abs/2210.14098), `physics.optics`)
- 2019: Bulk Material Based Selective Infrared Emitter for Sub-Ambient Daytime Radiative Cooling ([1908.01574](https://arxiv.org/abs/1908.01574), `physics.app-ph`)
- 2004: A Lyman alpha emitter at z = 6.5 found with slitless spectroscopy ([astro-ph/0406140](https://arxiv.org/abs/astro-ph/0406140), `astro-ph`)
- 2003: The Space Density of Redshift 5.7 Ly-Alpha Emitters ([astro-ph/0310839](https://arxiv.org/abs/astro-ph/0310839), `astro-ph`)

**`passive_heat_dissipation`**

- 2026: Sustainable Edge Vision via Empirically Calibrated DVFS: Eliminating Thermal Throttling on Passively Cooled Hardware ([2609.04705](https://arxiv.org/abs/2609.04705), `cs.AR`)
- 2026: FOSSIL: Thermo-mechanical architecture ([2609.15165](https://arxiv.org/abs/2609.15165), `astro-ph.IM`)
- 2026: CBM T0 Detector Performance Study with Light Ions (4He, 12C) and the DOGMA Readout System ([2609.28106](https://arxiv.org/abs/2609.28106), `physics.ins-det`)
- 2026: Lithium Niobate Surface-Acoustic-Wave Resonator for Very-High-Frequency Isolated Power Conversion ([2610.02742](https://arxiv.org/abs/2610.02742), `physics.app-ph`)
- 2025: A Sub-kHz Mechanical Resonator Passively Cooled to 6 mK ([2510.24199](https://arxiv.org/abs/2510.24199), `quant-ph`)
- 2024: Online Learning for Intelligent Thermal Management of Interference-coupled and Passively Cooled Base Stations ([2410.08799](https://arxiv.org/abs/2410.08799), `cs.NI`)
- 2013: Development of sensitive long-wave infrared detector arrays for passively cooled space missions ([1306.6897](https://arxiv.org/abs/1306.6897), `astro-ph.IM`)
- 2010: Impact of shape of container on natural convection and melting inside enclosures used for passive cooling of electronic devices ([1010.0079](https://arxiv.org/abs/1010.0079), `physics.flu-dyn`)

**`pfas_destruction`**

- 2026: Spatial Causal Tensor Completion for Multiple Exposures and Outcomes: An Application to the Health Effects of PFAS Pollution ([2603.16854](https://arxiv.org/abs/2603.16854), `stat.ME`)
- 2026: On the use of equilibrium models to describe dynamic adsorption regimes ([2607.17941](https://arxiv.org/abs/2607.17941), `math-ph`)
- 2026: Unraveling the PFAS helix: A statistical approach ([2609.02935](https://arxiv.org/abs/2609.02935), `physics.chem-ph`)
- 2025: ForgetMeNot: Understanding and Modeling the Impact of Forever Chemicals Toward Sustainable Large-Scale Computing ([2505.11236](https://arxiv.org/abs/2505.11236), `cs.ET`)
- 2023: Human-AI Co-Creation Approach to Find Forever Chemicals Replacements ([2304.05389](https://arxiv.org/abs/2304.05389), `cs.AI`)
- 2016: PFO: A Parallel Friendly High Performance System for Online Query and Update of Nearest Neighbors ([1604.06984](https://arxiv.org/abs/1604.06984), `cs.DC`)
- 2014: PFO-BPy Solubilizers for SWNTs: Modelling of Polymers from Oligomers ([1411.3275](https://arxiv.org/abs/1411.3275), `cond-mat.mtrl-sci`)

**`cf_bond_activation`**

- 2026: Solution-phase fluorination of nanodiamond: near-surface NV$^-$ activation and spin relaxation ([2609.06605](https://arxiv.org/abs/2609.06605), `quant-ph`)
- 2025: CORMO-RAN: Lossless Migration of xApps in O-RAN ([2506.19760](https://arxiv.org/abs/2506.19760), `cs.NI`)
- 2025: Unraveling real-time chemical shifts in the ultrafast regime ([2512.13079](https://arxiv.org/abs/2512.13079), `physics.chem-ph`)
- 2022: Electrochemical Degradation of Per- and Polyfluoroalkyl Substances (PFAS) using Low-cost Graphene Sponge Electrodes ([2202.06741](https://arxiv.org/abs/2202.06741), `cond-mat.mtrl-sci`)
- 2021: Matters Arising in -- "Plasmon-driven carbon-fluorine (C(sp^$3$)-F) bond activation with mechanistic insights into hot-carrier-mediated pathways" ([2105.06382](https://arxiv.org/abs/2105.06382), `physics.chem-ph`)
- 2016: Surface Kondo Effect and Non-Trivial Metallic State of the Kondo Insulator YbB12 ([1602.08173](https://arxiv.org/abs/1602.08173), `cond-mat.str-el`)

**`supercritical_systems`**

- 2026: ThermoQA: A Three-Tier Benchmark for Evaluating Thermodynamic Reasoning in Large Language Models ([2604.19758](https://arxiv.org/abs/2604.19758), `cs.AI`)
- 2026: Dynamics of a vortex column of supercritical fluid across the pseudo-boiling line ([2606.17795](https://arxiv.org/abs/2606.17795), `physics.flu-dyn`)
- 2026: Van der Waals interactions in supercritical water under Earth's mantle conditions ([2609.18183](https://arxiv.org/abs/2609.18183), `physics.comp-ph`)
- 2025: Comparison of turbulence statistics in isothermal and non-isothermal large eddy simulations of supercritical carbon dioxide jets ([2509.18528](https://arxiv.org/abs/2509.18528), `physics.flu-dyn`)
- 2023: The steady behavior of the supercritical carbon dioxide natural circulation loop ([2301.07501](https://arxiv.org/abs/2301.07501), `physics.flu-dyn`)
- 2014: Persistent local order heterogeneity in the supercritical carbon dioxide ([1406.1686](https://arxiv.org/abs/1406.1686), `cond-mat.stat-mech`)
- 2014: Thermodynamics and Widom lines in supercritical carbon dioxide ([1411.6849](https://arxiv.org/abs/1411.6849), `cond-mat.stat-mech`)
- 2005: Shape complexity and fractality of fracture surfaces of swelled isotactic polypropylene with supercritical carbon dioxide ([cond-mat/0501135](https://arxiv.org/abs/cond-mat/0501135), `cond-mat.stat-mech`)

**`carbon_capture_sorbents`**

- 2026: Harnessing AtomisticSkills for Agentic Atomistic Research ([2605.24002](https://arxiv.org/abs/2605.24002), `physics.chem-ph`)
- 2026: Vacuum Moisture Swing Direct Air Capture: A Low-Thermal, Water-Managed Pathway for Scalable CO2 Removal ([2606.26438](https://arxiv.org/abs/2606.26438), `physics.chem-ph`)
- 2026: Topology optimisation of adsorption beds for cost-effective direct air capture ([2609.14214](https://arxiv.org/abs/2609.14214), `cs.CE`)
- 2025: Intrinsic Direct Air Capture ([2501.04825](https://arxiv.org/abs/2501.04825), `cond-mat.mtrl-sci`)
- 2025: Silk-Nano-Fibroin Aerogels: A Bio-Derived, Amine-Rich Platform for Rapid and Reversible CO2 Capture ([2504.01129](https://arxiv.org/abs/2504.01129), `physics.chem-ph`)
- 2022: Proposal for direct air capture of CO$_2$ during the Antarctic winter using physisorption ([2210.11308](https://arxiv.org/abs/2210.11308), `physics.soc-ph`)
- 2022: Water-stable MOFs and Hydrophobically Encapsulated MOFs for CO2 Capture from Ambient Air and Wet Flue Gas ([2211.00787](https://arxiv.org/abs/2211.00787), `cond-mat.mtrl-sci`)
- 2021: Alkalinity Concentration Swing for Direct Air Capture of Carbon Dioxide ([2112.02390](https://arxiv.org/abs/2112.02390), `physics.chem-ph`)

**`co2_electroreduction`**

- 2026: AutoREC: A reinforcement learning platform for equivalent circuit model generation ([2604.27266](https://arxiv.org/abs/2604.27266), `cs.LG`)
- 2026: Revealing Wavelength- and Size-Dependent CO2 Reduction Selectivity via Operando Scanning Photo-Electrochemical Microscopy ([2606.09612](https://arxiv.org/abs/2606.09612), `physics.chem-ph`)
- 2026: LLM-Assisted Generation of Transparent, Open-Source Multiphysics Models of Electrochemical Devices ([2610.10320](https://arxiv.org/abs/2610.10320), `physics.chem-ph`)
- 2025: Laser-Synthesized Ligand-Free Cu Nanocatalysts in Electrochemical CO2 Reduction to Methane ([2504.13634](https://arxiv.org/abs/2504.13634), `physics.chem-ph`)
- 2025: Pristine and transition metal doped 2D AlSb as high performance electrocatalyst for selective CO2 reduction: A first-principles study ([2509.11325](https://arxiv.org/abs/2509.11325), `cond-mat.mtrl-sci`)
- 2024: Atomic-scale effect of 2D π-conjugated metal-organic frameworks as electrocatalysts for CO2 reduction reaction towards highly selective products ([2403.01730](https://arxiv.org/abs/2403.01730), `cond-mat.mtrl-sci`)
- 2024: Nitrogen-monovacancy (VN) Hexagonal Boron Nitride 2D Monolayer Material as an Efficient Electrocatalyst for CO2 Reduction Reaction ([2404.09340](https://arxiv.org/abs/2404.09340), `cond-mat.mtrl-sci`)
- 2024: On the electrochemical CO2 reduction by Bi-based catalysts: single crystals or mixture phases ([2409.11648](https://arxiv.org/abs/2409.11648), `physics.chem-ph`)

**`ml_materials_discovery`**

- 2026: Water at the molecular frontier ([2610.37581](https://arxiv.org/abs/2610.37581), `cond-mat.soft`)
- 2026: Generative discovery of chemical reaction networks ([2610.38236](https://arxiv.org/abs/2610.38236), `q-bio.MN`)
- 2026: Generative Design and Graph Neural Network Screening of Novel Bimetallic Alloy Catalysts for the Hydrogen Evolution Reaction ([2610.41932](https://arxiv.org/abs/2610.41932), `cond-mat.mtrl-sci`)
- 2024: A Machine Learning and Explainable AI Framework Tailored for Unbalanced Experimental Catalyst Discovery ([2407.18935](https://arxiv.org/abs/2407.18935), `physics.chem-ph`)
- 2024: Generative Language Model for Catalyst Discovery ([2407.14040](https://arxiv.org/abs/2407.14040), `cs.LG`)
- 2023: Catalysis distillation neural network for the few shot open catalyst challenge ([2305.19545](https://arxiv.org/abs/2305.19545), `physics.chem-ph`)
- 2022: Open Challenges in Developing Generalizable Large Scale Machine Learning Models for Catalyst Discovery ([2206.02005](https://arxiv.org/abs/2206.02005), `physics.chem-ph`)
- 2020: The Open Catalyst 2020 (OC20) Dataset and Community Challenges ([2010.09990](https://arxiv.org/abs/2010.09990), `cond-mat.mtrl-sci`)

## Appendix B. Method

1. Sampling: 9 sub-theme queries x (5 most relevant + 3 most recent) via the arXiv API, deduplicated.
2. Volume telemetry: arXiv `totalResults` per query x 4 time windows; concept singles, pairs and their union.
3. Coverage = observed pair count / size of the smaller literature; lift = observed / (count_a x count_b / union count).
4. Limitation mining: regex over abstracts (and the full text of the 2 newest PDFs) for open-problem language.
5. Interpretation layer: `frontier_knowledge.py`, printed next to each data check. Verdicts are mechanical.
Limitations: keyword search misses synonyms; arXiv is not the whole literature (chemistry especially); the 2024-26 window ends at the crawl date; counts measure attention, not progress.
