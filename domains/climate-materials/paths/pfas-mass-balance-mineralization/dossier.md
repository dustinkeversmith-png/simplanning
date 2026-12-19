# Closed Mass-Balance PFAS Mineralization: Deep Edge-Case Dossier

*Generated 2026-11-05. Corpus: 181 relevant papers (from 199 retrieved; Semantic Scholar most-cited + most-recent, plus arXiv), 5 open-access full texts read, 11 journal-wide volume probes. Evidence types: measured 56, unspecified 95, both 14, simulation 16.*

## 1. The catalog claim under test

> Many 'more than 99% PFAS destruction' claims track only parent disappearance. Fragments (TFA, PFPrA) and volatile perfluorocarbons (CF4) escape the balance. The goal is low-temperature catalytic mineralisation of short chains with more than 95% F- recovery and no gas-phase fluorocarbons.

### Verdicts (computed from the evidence below)

| Claim | Verdict | Evidence |
|---|---|---|
| High-destruction claims rarely close the fluorine balance | **CONFIRMED** | Of 20 abstracts claiming >=90% degradation/removal, 0.0% report a mass balance, TOF, 19F NMR or CIC, 30.0% give a defluorination number and 0.0% mention gas-phase products. Corpus-wide: defluorination reported in 54.7%, mass-balance tools in 7.7%, gas phase in 5.5%. Journal-wide: 529 mass-balance papers vs. 4100 degradation papers. |
| Parent disappearance overstates mineralisation | **PARTLY CONFIRMED** | In 25 abstracts reporting both numbers, median degradation is 53.0% vs. median defluorination 60.0% (median gap 3.0 points; 32.0% of pairs differ by >20 points). |
| Volatile fluorocarbons (CF4) are a blind spot | **CONFIRMED** | Journal-wide, 68 PFAS papers mention CF4/fluoroform/volatile organofluorine/products of incomplete destruction (1.7% of degradation papers). Note: the dominant volatile risk for TFA is CHF3 (fluoroform, GWP100 12,400-14,600), not CF4. |

## 2. Measured evidence

### 2.1 Journal-wide volume probes (Semantic Scholar bulk-search totals)

| Probe | Papers | Query |
|---|---:|---|
| `pfas_degradation` | 4100 | `(PFAS | PFOA | PFOS | perfluoroalkyl) + (degradation | destruction | decomposition)` |
| `pfas_defluorination` | 771 | `(PFAS | PFOA | PFOS | perfluoroalkyl) + (defluorination | "fluoride release" | "fluoride yield")` |
| `pfas_mass_balance` | 529 | `(PFAS | PFOA | PFOS | perfluoroalkyl) + ("mass balance" | "fluorine balance" | "total organic fluorine" | "19F NMR" | "combustion ion chromatography")` |
| `pfas_x_cf4_volatiles` | 68 | `(PFAS | PFOA | PFOS | perfluoroalkyl) + (CF4 | tetrafluoromethane | "volatile organofluorine" | "products of incomplete" | fluoroform | CHF3)` |
| `tfa_degradation` | 427 | `("trifluoroacetic acid" | trifluoroacetate) + (defluorination | mineralization | degradation) + (water | aqueous | environmental)` |
| `short_chain_destruction` | 434 | `("short-chain PFAS" | "short-chain perfluoroalkyl" | "ultrashort-chain" | PFBA | PFPrA | "perfluoropropanoic" | PFBS) + (degradation | destruction | defluorination)` |
| `pfas_scwo` | 40 | `(PFAS | PFOA | PFOS) + ("supercritical water" | SCWO)` |
| `pfas_halt` | 227 | `(PFAS | PFOA | PFOS) + ("hydrothermal alkaline" | HALT | "subcritical water" | hydrothermal)` |
| `pfas_hydrated_electron` | 166 | `(PFAS | PFOA | PFOS) + ("hydrated electron" | "UV/sulfite" | "UV-sulfite")` |
| `pfas_electrochemical` | 204 | `(PFAS | PFOA | PFOS) + ("electrochemical oxidation" | "boron-doped diamond" | BDD)` |
| `pfas_plasma` | 141 | `(PFAS | PFOA | PFOS) + ("non-thermal plasma" | "plasma treatment" | "plasma reactor" | "electrical discharge" | "plasma-based")` |

### 2.2 Quantitative claims extracted from abstracts

| Method | n | median defluorination % | mass-balance tools | gas phase | short-chain as target |
|---|---:|---:|---:|---:|---:|
| electrochemical | 39 | 50.045 | 0.0% | 2.6% | 10.3% |
| photocatalysis | 28 | 82.0 | 0.0% | 3.6% | 14.3% |
| biological | 26 | 33.0 | 3.8% | 0.0% | 23.1% |
| hydrated_electron | 23 | 46.4 | 0.0% | 0.0% | 17.4% |
| persulfate_aop | 22 | 68.5 | 0.0% | 0.0% | 4.5% |
| plasma | 16 | 50.0 | 25.0% | 0.0% | 12.5% |
| thermal_incineration | 13 | 53.0 | 46.2% | 15.4% | 23.1% |
| halt_hydrothermal | 7 | 64.665 | 28.6% | 14.3% | 14.3% |
| sonolysis | 6 | 100.0 | 0.0% | 0.0% | 16.7% |
| mechanochemical | 5 | 65.0 | 20.0% | 0.0% | 0.0% |
| scwo | 3 | - | 0.0% | 0.0% | 33.3% |
| dmso_naoh_ltha | 1 | - | 0.0% | 0.0% | 100.0% |

- Substrates named in abstracts: PFOA (87), PFOS (48), PFBS (14), TFA (13), PFBA (13), GenX_HFPO (12), AFFF (6), fluoropolymer (6), PFHxS (6), PFPrA (3)
- Short-chain PFAS as the *starting* substrate: 19.3% of abstracts. Short-chain *products* mentioned: 58.0%.

Publication years in corpus: 2015: 2, 2016: 2, 2017: 3, 2018: 5, 2019: 10, 2020: 21, 2021: 10, 2022: 15, 2023: 10, 2024: 1, 2025: 4, 2026: 93

## 3. Prior art the catalog must account for

- Hydrothermal alkaline treatment (HALT): near-complete defluorination of PFOS/PFCAs in concentrated NaOH at ~350 C subcritical (Wu et al., ES&T Letters 2019; Hao et al., ES&T 2021, Strathmann group).
- Low-temperature NaOH/DMSO mineralisation of perfluorocarboxylic acids (Trang et al., Science 2022). Effective for PFCAs, not sulfonates.
- UV/sulfite hydrated-electron reduction (e.g., Bentel et al., ES&T Letters 2019, structure-reactivity). Short chains and TFA are markedly slower.
- SCWO pilots (several vendors) and EPA work on thermal treatment and products of incomplete destruction. CF4 needs very high temperature (>1,400 C) for destruction.
- GWP100 values for context: CF4 6,630 (IPCC AR5) / 7,380 (AR6); CHF3 (fluoroform) 12,400 (AR5) / 14,600 (AR6).

## 4. Contradictions: claims vs. physical measurement

### 'Degradation %' is not 'defluorination %'

Parent decay and fluoride release are different quantities. Section 2 quantifies the gap where abstracts report both.

### TFA decarboxylation makes fluoroform, not fluoride

The obvious low-temperature route for TFA (decarboxylation, CF3COO- -> CF3- + CO2) produces CHF3 on protonation, a greenhouse gas about twice as potent as CF4. A short-chain 'mineralisation' claim without CHF3 headspace analysis can hide a climate-negative outcome. Whether strong alkali hydrolyses CF3- to formate + 3F- fast enough to beat protonation is the decisive kinetic question.

### Mass balance needs four compartments

Fluoride (IC) + residual organofluorine (19F NMR/CIC) + gas (FTIR/GC-MS) + wall/solids (reactor rinse, CaF2 precipitate). Most papers report one or two of these. The shares are in Section 2.

### Short chains are the regulatory endgame

Destruction of long chains generates short chains, and TFA is the terminal, most mobile and most widespread product, yet it is rarely the *starting* substrate (Section 2, short-chain-as-target share).

## 5. Saturated depth gaps vs. genuinely neglected opportunities

- **Saturated:** long-chain (PFOA/PFOS) parent-decay studies across every advanced oxidation/reduction route.
- **Depth gap:** defluorination is increasingly reported, but four-compartment fluorine balances (aqueous F-, organic F, gas, solids/walls) remain rare.
- **Neglected:** TFA/PFPrA as starting substrates, fluoroform (CHF3) as the volatile product of TFA decarboxylation, and corrosion data for alkaline/HF supercritical service.
- **Reframe:** HALT-type chemistry already achieves high long-chain defluorination. The open, decisive question is the fate of CF3- at high pH (C-H1).

## 6. Falsifiable hypotheses

### C-H1
- **Hypothesis:** Under HALT conditions (>=2 M NaOH, 300-350 C), TFA and PFPrA defluorinate to >=95% F- with <1% of F as CHF3/CF4, because hydroxide hydrolysis of the CF3- intermediate outcompetes protonation at high pH.
- **Falsified if:** Closed four-compartment balances show >=1% of substrate F as CHF3 in the headspace at any NaOH concentration tested, or F- recovery < 90% at 350 C / 2 h.

### C-H2
- **Hypothesis:** At matched parent degradation (>=99%), routes that act at the head group (hydrated electron, electro-oxidation, plasma) leave >=10% of the fluorine as short-chain PFCAs, while hydrothermal alkaline routes leave <2%.
- **Falsified if:** With 19F NMR + targeted LC-HRMS on the same feed, head-group routes close to less than 2% organic F as well.

### C-H3
- **Hypothesis:** Adding Ca2+ (as Ca(OH)2) captures fluoride as CaF2 in situ, cuts HF/fluoride corrosion of nickel alloys by >=5x and keeps the defluorination yield unchanged.
- **Falsified if:** Ca2+ addition reduces defluorination by more than 10 points (fluoride sink inhibits the mechanism) or does not reduce coupon corrosion rates.

The full experimental protocol is in [`protocol.md`](protocol.md).

## Appendix: most-cited papers in corpus

- 2022: Per- and polyfluoroalkyl substances in the environment (Science, 1880 cit., [doi:10.1126/science.abg9065](https://doi.org/10.1126/science.abg9065), evidence: measured)
- 2018: Short-chain perfluoroalkyl acids: environmental concerns and a regulatory strategy under REACH (Environmental Sciences Europe, 693 cit., [doi:10.1186/s12302-018-0134-4](https://doi.org/10.1186/s12302-018-0134-4), evidence: unspecified)
- 2021: A review of the occurrence, transformation, and removal of poly- and perfluoroalkyl substances (PFAS) in wastewater treatment plants. (Water Research, 641 cit., [doi:10.1016/j.watres.2021.117187](https://doi.org/10.1016/j.watres.2021.117187), evidence: measured)
- 2020: Short-chain per- and polyfluoroalkyl substances in aquatic systems: Occurrence, impacts and treatment (Chemical Engineering Journal, 612 cit., [doi:10.1016/J.CEJ.2019.122506](https://doi.org/10.1016/J.CEJ.2019.122506), evidence: unspecified)
- 2019: Defluorination of Per- and Polyfluoroalkyl Substances (PFASs) with Hydrated Electrons: Structural Dependence and Implications to PFAS Remediation and Management. (Environmental Science and Technology, 560 cit., [doi:10.1021/acs.est.8b06648](https://doi.org/10.1021/acs.est.8b06648), evidence: both)
- 2020: Destruction of Per- and Polyfluoroalkyl Substances (PFAS) with Advanced Reduction Processes (ARPs): A Critical Review. (Environmental Science and Technology, 470 cit., [doi:10.1021/acs.est.9b05565](https://doi.org/10.1021/acs.est.9b05565), evidence: unspecified)
- 2019: Defluorination of Perfluorooctanoic Acid (PFOA) and Perfluorooctane Sulfonate (PFOS) by Acidimicrobium sp. Strain A6. (Environmental Science and Technology, 451 cit., [doi:10.1021/acs.est.9b04047](https://doi.org/10.1021/acs.est.9b04047), evidence: unspecified)
- 2019: Breakdown Products from Perfluorinated Alkyl Substances (PFAS) Degradation in a Plasma-Based Water Treatment Process. (Environmental Science and Technology, 390 cit., [doi:10.1021/acs.est.8b07031](https://doi.org/10.1021/acs.est.8b07031), evidence: unspecified)
- 2006: Perfluorooctanesulfonate and related fluorochemicals in human blood samples from China. (Environmental Science and Technology, 341 cit., [doi:10.1021/ES052067Y](https://doi.org/10.1021/ES052067Y), evidence: measured)
- 2022: Low-temperature mineralization of perfluorocarboxylic acids (Science, 333 cit., [doi:10.1126/science.abm8868](https://doi.org/10.1126/science.abm8868), evidence: unspecified)
- 2021: PFAS and their substitutes in groundwater: Occurrence, transformation and remediation. (Journal of Hazardous Materials, 299 cit., [doi:10.1016/J.JHAZMAT.2021.125159](https://doi.org/10.1016/J.JHAZMAT.2021.125159), evidence: unspecified)
- 2016: Perfluoroalkyl substances (PFAS) in river and ground/drinking water of the Ganges River basin: Emissions and implications for human exposure. (Environmental Pollution, 285 cit., [doi:10.1016/j.envpol.2015.10.050](https://doi.org/10.1016/j.envpol.2015.10.050), evidence: unspecified)
- 2023: Physicochemical properties and interactions of perfluoroalkyl substances (PFAS) - Challenges and opportunities in sensing and remediation. (Science of the Total Environment, 275 cit., [doi:10.1016/j.scitotenv.2023.166764](https://doi.org/10.1016/j.scitotenv.2023.166764), evidence: unspecified)
- 2019: Physico-Chemical Processes for the Treatment of Per- And Polyfluoroalkyl Substances (PFAS): A review (Critical reviews in environmental science and technology, 268 cit., [doi:10.1080/10643389.2018.1542916](https://doi.org/10.1080/10643389.2018.1542916), evidence: unspecified)
- 2015: The Madrid Statement on Poly- and Perfluoroalkyl Substances (PFASs) (Environmental Health Perspectives, 263 cit., [doi:10.1289/ehp.1509934](https://doi.org/10.1289/ehp.1509934), evidence: measured)
- 2021: Comparison of currently available PFAS remediation technologies in water: A review. (Journal of Environmental Management, 257 cit., [doi:10.1016/j.jenvman.2021.111977](https://doi.org/10.1016/j.jenvman.2021.111977), evidence: unspecified)
- 2022: A review of microbial degradation of per- and polyfluoroalkyl substances (PFAS): Biotransformation routes and enzymes. (Science of the Total Environment, 254 cit., [doi:10.1016/j.scitotenv.2022.160010](https://doi.org/10.1016/j.scitotenv.2022.160010), evidence: unspecified)
- 2020: Persulfate-based degradation of perfluorooctanoic acid (PFOA) and perfluorooctane sulfonate (PFOS) in aqueous solution: Review on influences, mechanisms and prospective. (Journal of Hazardous Materials, 251 cit., [doi:10.1016/j.jhazmat.2020.122405](https://doi.org/10.1016/j.jhazmat.2020.122405), evidence: unspecified)
- 2020: Facing the Challenge of Poly- and Perfluoroalkyl Substances in Water: Is Electrochemical Oxidation the Answer? (Environmental Science and Technology, 235 cit., [doi:10.1021/acs.est.0c06212](https://doi.org/10.1021/acs.est.0c06212), evidence: measured)
- 2020: Biotransformation of perfluoroalkyl acid precursors from various environmental systems: advances and perspectives. (Environmental Pollution, 232 cit., [doi:10.1016/j.envpol.2020.115908](https://doi.org/10.1016/j.envpol.2020.115908), evidence: unspecified)
- 2022: Critical Review of Thermal Decomposition of Per- and Polyfluoroalkyl Substances: Mechanisms and Implications for Thermal Treatment Processes. (Environmental Science and Technology, 231 cit., [doi:10.1021/acs.est.2c02251](https://doi.org/10.1021/acs.est.2c02251), evidence: unspecified)
- 2018: Photocatalytic degradation and mineralization of perfluorooctanoic acid (PFOA) using a composite TiO2 -rGO catalyst. (Journal of Hazardous Materials, 223 cit., [doi:10.1016/j.jhazmat.2017.11.048](https://doi.org/10.1016/j.jhazmat.2017.11.048), evidence: unspecified)
- 2023: Occurrence, Fate, and Related Health Risks of PFAS in Raw and Produced Drinking Water (Environmental Science and Technology, 222 cit., [doi:10.1021/acs.est.2c06015](https://doi.org/10.1021/acs.est.2c06015), evidence: unspecified)
- 2022: The role of dissolved organic matter during Per- and Polyfluorinated Substance (PFAS) adsorption, degradation, and plant uptake: A review. (Journal of Hazardous Materials, 197 cit., [doi:10.1016/j.jhazmat.2022.129139](https://doi.org/10.1016/j.jhazmat.2022.129139), evidence: unspecified)
- 2022: Accelerated Degradation of Perfluorosulfonates and Perfluorocarboxylates by UV/Sulfite + Iodide: Reaction Mechanisms and System Efficiencies (Environmental Science and Technology, 196 cit., [doi:10.1021/acs.est.1c07608](https://doi.org/10.1021/acs.est.1c07608), evidence: unspecified)

## Method notes

Volume probes are Semantic Scholar bulk-search totals (title/abstract keyword match) and include residual keyword collisions. The corpus is relevance-filtered by regex. Quantitative claims are regex-extracted from abstracts, so they are approximate and biased toward papers that state numbers in the abstract. Evidence type (measured / simulation / both) is keyword-based. All raw records are in `data/edge_raw/`.
