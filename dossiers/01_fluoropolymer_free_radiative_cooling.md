# Fluoropolymer-Free Radiative Cooling: Deep Edge-Case Dossier

*Generated 2026-11-05 by `deep_edge_dossier.py`. Corpus: 174 relevant papers (from 202 retrieved; Semantic Scholar most-cited + most-recent, plus arXiv), 5 open-access full texts read, 9 journal-wide volume probes. Evidence types: measured 86, both 39, simulation 18, unspecified 31.*

## 1. The catalog claim under test

> Top sub-ambient radiative coolers rely almost exclusively on PVDF/PTFE/fluorinated backbones, and virtually no paper addresses radiative cooling and PFAS compliance together.

### Verdicts (computed from the evidence below)

| Claim | Verdict | Evidence |
|---|---|---|
| Virtually no paper addresses radiative cooling and PFAS compliance together | **CONFIRMED** | Semantic Scholar: 2 papers match radiative cooling AND PFAS/forever-chemicals/restriction, out of 3597 daytime/passive radiative-cooling papers. In the corpus, 28.6% of fluorinated-material abstracts mention PFAS, toxicity or regulation. |
| Top radiative coolers rely almost exclusively on fluorinated polymers | **OVERSTATED** | 8.0% of radiative-cooling abstracts name a fluorinated material, and 17.9% of the 39 abstracts reporting solar reflectance >= 0.96. Journal-wide, 183 papers mention fluoropolymers vs. 328 bio-based and 227 inorganic/ceramic matrices. Fluoropolymers are a prominent family, not the only route to top optics. |
| Durability and humid-climate performance are under-reported (deployment-viability gap) | **CONFIRMED** | Durability/weathering is mentioned in 31.0% of abstracts and humidity/tropical conditions in 11.5%. The longest outdoor duration stated in any abstract is 6.0 months. |

## 2. Measured evidence

### 2.1 Journal-wide volume probes (Semantic Scholar bulk-search totals)

| Probe | Papers | Query |
|---|---:|---|
| `pdrc_all` | 3597 | `"radiative cooling" + (daytime | "sub-ambient" | passive | coating | film | paint | textile | building)` |
| `pdrc_x_pfas_regulation` | 2 | `"radiative cooling" + (PFAS | perfluoroalkyl | "forever chemicals" | "PFAS restriction")` |
| `pdrc_x_fluoropolymer` | 183 | `"radiative cooling" + (PVDF | PTFE | "P(VdF-HFP)" | "PVDF-HFP" | fluoropolymer | polytetrafluoroethylene | "poly(vinylidene fluoride)")` |
| `pdrc_x_fluorine_free` | 8 | `"radiative cooling" + ("fluorine-free" | "fluorine free" | "non-fluorinated")` |
| `pdrc_x_biodegradable` | 328 | `"radiative cooling" + (biodegradable | "polylactic acid" | PLA | polyhydroxyalkanoate | PHA | cellulose | wood | silk | chitosan)` |
| `pdrc_x_inorganic_paint` | 227 | `"radiative cooling" + (BaSO4 | "barium sulfate" | CaCO3 | Al2O3 | ceramic | "hollow silica")` |
| `pdrc_x_outdoor_durability` | 565 | `"radiative cooling" + (weathering | "UV aging" | "outdoor durability" | "long-term stability" | "accelerated aging")` |
| `pdrc_x_humid_tropical` | 595 | `"radiative cooling" + (humid | tropical | "precipitable water")` |
| `pdrc_x_end_of_life` | 202 | `"radiative cooling" + ("life cycle" | recyclable | "end-of-life" | LCA)` |

### 2.2 Quantitative claims extracted from abstracts

| Material group | n | median R_solar | max R_solar | median eps | median dT (C) | median power (W/m2) | durability mentioned |
|---|---:|---:|---:|---:|---:|---:|---:|
| fluorinated | 14 | 0.963 | 0.99 | 0.918 | 8.0 | 95.78 | 50.0% |
| non_fluorinated | 160 | 0.95 | 0.991 | 0.95 | 7.2 | 103.3 | 29.4% |
| cellulose_wood_bio | 76 | 0.95 | 0.99 | 0.95 | 7.35 | 98.74 | 35.5% |
| inorganic_paint_ceramic | 45 | 0.955 | 0.991 | 0.95 | 7.05 | 106.85 | 44.4% |
| silica_glass | 43 | 0.953 | 0.991 | 0.951 | 8.6 | 106.65 | 32.6% |
| silicone_pdms | 16 | 0.946 | 0.9812000000000001 | 0.943 | 7.7 | 130.145 | 25.0% |
| acrylic_pmma | 10 | 0.952 | 0.981 | 0.96 | 4.75 | 85.0 | 20.0% |
| polyester_nylon_other | 10 | 0.95 | 0.956 | 0.918 | 10.2 | 142.9 | 40.0% |
| biodegradable_polyester | 9 | 0.953 | 0.9812000000000001 | 0.959 | 10.3 | 116.29 | 44.4% |
| polyolefin | 5 | 0.945 | 0.95 | 0.863 | 4.0 | - | 0.0% |

- Biodegradable-claim papers: 9, of which 33.3% also discuss durability. The longest stated outdoor duration is 3.0 months.
- Median cooling power by evidence type: simulation-only 89.99, measured 84.9, both 116.29 W/m2.

Publication years in corpus: 2016: 1, 2018: 7, 2019: 7, 2020: 14, 2021: 22, 2022: 11, 2023: 20, 2024: 20, 2025: 9, 2026: 63

## 3. Prior art the catalog must account for

- Fluorine-free high performers already exist: ultra-white BaSO4-acrylic paint (Li, Ruan et al., ACS Appl. Mater. Interfaces 2021, ~98% solar reflectance); cooling wood (Li et al., Science 2019); porous polymer and porous PMMA/PE films; porous Al2O3 'cooling ceramic' (Science 2023).
- Fluoropolymer benchmarks: hierarchically porous P(VdF-HFP) (Mandal et al., Science 2018); PTFE and PVDF-based films and fibrous membranes.
- Regulatory context: the ECHA universal PFAS restriction proposal (2023, under evaluation) covers fluoropolymers. It proposes concentration limits including ~50 ppm total PFAS (polymeric PFAS included), with derogations still under discussion.

## 4. Contradictions: claims vs. physical measurement

### Biodegradable vs. outdoor-durable

A material designed to biodegrade (PLA, PHA, cellulose) is by construction a poor candidate for multi-year UV, humidity and microbial exposure on a roof. 'Biodegradable' and 'weatherable' pull in opposite directions. The defensible goal is *benign at end of life* (mineral, siloxane or recyclable polyolefin), not biodegradable.

### Optical figure of merit vs. field figure of merit

Reflectance and emissivity are measured fresh, in the lab, on small coupons. Cooling power is often reported from clear, dry sites. The quantities that decide deployment (reflectance after soiling and UV, performance at high precipitable water vapour) are reported far less often. See the durability and humidity shares in Section 2.

### Silicone as the escape route

PDMS/siloxanes are a natural fluorine-free, UV-stable matrix, but cyclic siloxanes (D4/D5/D6) are themselves under EU REACH restriction, so residual-cyclics specifications must be part of any 'compliant' claim.

## 5. Full-text reading (open-access PDFs, PyMuPDF)

**Full Daytime Sub-ambient Radiative Cooling in Commercial-like Paints with High Figure of Merit** (2020, 357 citations, full-text evidence type: both)

> Our paint shows the highest solar reflectance of 95.5% among paints and a high skywindow emissivity of 0.94.

> Field tests show cooling power exceeding 37 W/m2 and lower surface temperature more than 1.7˚C below ambient at noon.

> This is enabled by several innovative approaches: CaCO3 nanoparticle fillers to minimizes the absorption in the ultraviolet band; a high particle concentration with a broad particle size distribution to enable efficient broadband reflection of the sunlight.

*Stated limitation:* "Although highly desired, full daytime sub-ambient radiative cooling in commercial-like single-layer particlematrix paints is yet to be achieved."

**Optical wood with switchable solar transmittance for all-round thermal management** (2023, 53 citations, full-text evidence type: both)

> After delignification, the OW 2 shows a high solar reflectance (94.9%) in the visible and high broadband emissivity (0.93) in the infrared region (2.5–25 μm).

> The switchable OW exhibits efficient radiative cooling to 4.5 °C below ambient temperature in summer (cooling power 81.4 W m-2), and daylight heating to 5.6 °C above the temperature of natural wood in winter (heating power 229.5 W m-2), suggesting its promising role as a low-cost and sustainable solution to all-season thermal management applications.

> Daytime radiative cooling has recently emerged as passive source of cooling power using outer space as a cold sink by dumping thermal radiation through the transparent atmospheric window (8 3 13 µm) [6,7], driving a broad effort worldwide to model and develop new materials with high solar reflectance and thermal emissivity [5,8–17].

*Stated limitation:* "Despite recent progress demonstrated with passively cooling polymer coatings, however, it remains challenging to combine also a passive heat gain mechanism into a single substrate for all-round thermal management."

**Remarkable Daytime Sub-ambient Radiative Cooling in BaSO4 Nanoparticle Films and Paints** (2020, None citations, full-text evidence type: both)

> BaSO4 has a high electron bandgap for low solar absorptance and phonon resonance at 9 µm for high sky window emissivity.

> With an appropriate particle size and a broad particle size distribution, BaSO4 nanoparticle film reaches an ultra-high solar reflectance of 97.6% and high sky window emissivity of 0.96.

> During field tests, BaSO4 film stays more than 4.5°C below ambient temperature or achieves average cooling power of 117 W/m2.

*Stated limitation:* "However, these approaches are limited in one or more aspects such as complicated structure, involvement of metallic layer, and large thickness, preventing them from many applications."

**Radiative cooling of colored paint based on Fe3+ doped Y2Ce2O7** (2021, None citations, full-text evidence type: both)

> With a bandgap at 375.7 nm, the prepared Y2Ce2O7 shows a high solar reflectance of 91%, while with lattice strain and distortion of various bonds (e.g., Y-O, Ce-O), it also shows a high emittance of 0.96 in MIR band.

> More attracting, the aesthetics performance of Y2Ce2O7 can be modified by doping Fe3+ ions to change its color from ivory white to light yellow or red with high NIR reflection and MIR emission, indicating that the Y2Ce2-xFexO7 shows a better cooling performance than a common paint with a similar color.

> A classic DPRC material consists of a bottom opaque metallic layer (e.g., Al or Ag) [9, 11, 12, 20, 21], which can reflect incident sunlight, and a rest top structure which shows a high emittance in the atmospheric transparency window and doesn’t absorb sunlight as well.

*Stated limitation:* "In these researches however, a definite nanofabrication process is required usually [10, 22]."

**Design of radiative cooling paint coating and insights into its sub-ambient cooling behaviour** (2024, None citations, full-text evidence type: both)

> The resulting paint exhibits a high solar reflectivity of 88.2 % (more than 94% in visible and NIR) and an emissivity of 92.4 %.

> Materials such as TiO2 [13], SiO2 [7], CaCO3 [8], BaSO4 [9], ZrO2 [10], and Al2O3 [12], have been used to achieve high solar reflection.

> A high pigment volume concentration in a paint increases the cost and the consequent decrease in polymer (binder) concentration also negatively affects the paint properties viz. its stress/strain tolerance, water resistivity, durability[14].

*Stated limitation:* "Outdoor testing demonstrates a maximum reduction of 7.9 ◦C in the internal temperature of an RC paint-coated aluminium (Al) box compared to a bare Al box but in contrast to other studies, no sub-ambient cooling have been observed."


## 6. Limitation and contradiction sentences from abstracts

- (2026, [doi:10.1021/acsami.6c18411](https://doi.org/10.1021/acsami.6c18411)) "However, the inherent porosity of polymeric cooling materials renders them highly flammable, which facilitates rapid flame spread and poses severe safety hazards in practical applications."
- (2026, [doi:10.1021/acsami.6c14868](https://doi.org/10.1021/acsami.6c14868)) "Passive radiative cooling (PRC) materials require efficient solar scattering, high thermal emissivity, and mechanical compliance, yet constructing hierarchical pore-interface architectures that simultaneously enhance particle scattering, interface scattering, and flexibility within a single polymer system remains challenging."
- (2026, [doi:10.3390/buildings16214242](https://doi.org/10.3390/buildings16214242)) "Switchable albedo radiative cooling roofs may mitigate this seasonal trade-off by switching between cooling and heating states."
- (2026, [doi:10.3390/buildings16214242](https://doi.org/10.3390/buildings16214242)) "However, their annual building energy effects across different climates remain insufficiently quantified."
- (2026, [doi:10.1002/adma.75417](https://doi.org/10.1002/adma.75417)) "Fabrication of PRC materials with intrinsic extensibility/dimensional stability and efficient healability that can adapt to irregular shapes with prolonged lifetime remains a significant challenge."
- (2026, [doi:10.1021/acsami.6c15726](https://doi.org/10.1021/acsami.6c15726)) "Existing anti-glare or radiative cooling coatings typically either reduce visible transmittance or fail to combine high haze with high infrared emissivity."
- (2026, [doi:10.1021/acsami.6c17750](https://doi.org/10.1021/acsami.6c17750)) "However, traditional PSLC films suffer from issues such as weak mechanical strength, difficulty in simultaneously optimizing electro-optical performance and mechanical properties, and insufficient near-infrared light shielding ability."
- (2026, [doi:10.1038/s41377-026-02485-1](https://doi.org/10.1038/s41377-026-02485-1)) "However, high operating temperatures, driven by Joule heating and solar radiation, critically limit the ampacity of overhead transmission lines, particularly under extreme climate conditions."
- (2026, [doi:10.1680/jgrma.26.00089](https://doi.org/10.1680/jgrma.26.00089)) "The goal is to optimize the trade-offs between daylight preservation, investment cost, and cooling energy reduction considering air pollution effects on received solar irradiance."
- (2026, [doi:10.1002/admi.70686](https://doi.org/10.1002/admi.70686)) "
 
 Persistent Luminescent (PersL) materials have found applications in several fields; their integration into passive daytime radiative cooling systems remains largely unexplored."
- (2026, [doi:10.1002/appl.70213](https://doi.org/10.1002/appl.70213)) "NePCM systems demonstrate improved thermal response and faster energy exchange; however, trade‐offs in reduced latent heat storage capacity, long‐term stability, and cost are evident."
- (2026, [doi:10.1039/d6mh01470d](https://doi.org/10.1039/d6mh01470d)) "However, concurrent changes in filler composition and structure complicate this relationship."
- (2026, [doi:10.1002/smll.76156](https://doi.org/10.1002/smll.76156)) "Adaptive thermal regulation across diurnal and seasonal cycles remains a critical challenge for energy-efficient buildings."
- (2026, [doi:10.3390/polym18202591](https://doi.org/10.3390/polym18202591)) "Developing high-performance passive radiative cooling coatings (PRCC) with high thermal conductivity for fast heat dissipation from self-heating objects remains a significant challenge."

## 7. Saturated depth gaps vs. genuinely neglected opportunities

- **Saturated:** initial optics. In this run's corpus, fluorinated and fluorine-free materials have near-identical median optics (R_solar 0.963 vs. 0.950; emissivity 0.92 vs. 0.95), and fluorine-free cellulose, ceramic and silica systems all reach R_solar ~0.99. Another formulation with 0.5 points more reflectance is incremental.
- **Where fluoropolymers actually lead:** durability *claims*. 50% of fluorinated-material abstracts discuss weathering/durability vs. 29% of fluorine-free ones. The real substitution barrier is demonstrated lifetime, not optics, which is why protocol A targets 2,000 h + 24-month data.
- **Depth gap:** durability. It is widely mentioned but rarely quantified beyond months, and accelerated-to-outdoor correlation is essentially unreported.
- **Neglected:** regulatory compliance as a design constraint (total-F verification, PFAS-restriction-aware material selection), humid-tropics performance, and benign end of life.
- **Reframe:** the opportunity is not 'biodegradable cooler' (a self-contradiction outdoors) but 'mineral/siloxane cooler with verified F < 50 mg/kg and 3-year field data'.

## 8. Falsifiable hypotheses

### A-H1
- **Hypothesis:** Mineral-dominated porous coatings (BaSO4, Al2O3 or hBN at >=60 vol% in a silicone or acrylic binder) match P(VdF-HFP) on initial optics (R_solar >= 0.95, eps_8-13 >= 0.92) AND on accelerated weathering (dR_solar <= 2% abs after 2,000 h xenon arc).
- **Falsified if:** Every fluorine-free formulation tested loses more than 3% absolute solar reflectance after 2,000 h, while the fluoropolymer control loses less than 1%.

### A-H2
- **Hypothesis:** Biodegradable matrices (PLA/PHA/cellulose) cannot hold dR_solar <= 3% beyond 12 months outdoors without a non-biodegradable protective top coat, which voids the biodegradability claim.
- **Falsified if:** An uncoated PLA/PHA/cellulose radiative cooler keeps dR_solar <= 3% and its mechanical integrity after 12 months outdoors at a humid subtropical site.

### A-H3
- **Hypothesis:** In humid tropical climates (PWV > 4 cm), selective 8-13 um emitters lose their advantage over broadband emitters for sub-ambient cooling, so fluoropolymers' sharp IR selectivity is not needed where cooling demand is highest.
- **Falsified if:** Side-by-side field rigs at PWV > 4 cm show selective emitters at least 15% ahead of broadband emitters in net cooling power.

The full experimental protocol is in [`ACTIONABLE_LAB_PROTOCOLS.md`](../ACTIONABLE_LAB_PROTOCOLS.md).

## Appendix: most-cited papers in corpus

- 2018: Hierarchically porous polymer coatings for highly efficient passive daytime radiative cooling (Science, 2021 cit., [doi:10.1126/science.aat9513](https://doi.org/10.1126/science.aat9513), evidence: measured)
- 2019: A radiative cooling structural material (Science, 1457 cit., [doi:10.1126/science.aau9101](https://doi.org/10.1126/science.aau9101), evidence: unspecified)
- 2021: Scalable thermochromic smart windows with passive radiative cooling regulation (Science, 947 cit., [doi:10.1126/science.abg0291](https://doi.org/10.1126/science.abg0291), evidence: both)
- 2021: A structural polymer for highly efficient all-day passive radiative cooling (Nature Communications, 778 cit., [doi:10.1038/s41467-020-20646-7](https://doi.org/10.1038/s41467-020-20646-7), evidence: measured)
- 2021: Temperature-adaptive radiative coating for all-season household thermal regulation (Science, 666 cit., [doi:10.1126/science.abf7136](https://doi.org/10.1126/science.abf7136), evidence: both)
- 2021: Ultrawhite BaSO4 Paints and Films for Remarkable Daytime Subambient Radiative Cooling. (ACS Applied Materials and Interfaces, 565 cit., [doi:10.1021/acsami.1c02368](https://doi.org/10.1021/acsami.1c02368), evidence: measured)
- 2023: Hierarchically structured passive radiative cooling ceramic with high solar reflectivity (Science, 527 cit., [doi:10.1126/science.adi4725](https://doi.org/10.1126/science.adi4725), evidence: measured)
- 2020: Biologically inspired flexible photonic films for efficient passive radiative cooling (Proceedings of the National Academy of Sciences of the United States of America, 479 cit., [doi:10.1073/pnas.2001802117](https://doi.org/10.1073/pnas.2001802117), evidence: measured)
- 2023: A solution-processed radiative cooling glass (Science, 462 cit., [doi:10.1126/science.adi2224](https://doi.org/10.1126/science.adi2224), evidence: measured)
- 2020: Creating an Eco‐Friendly Building Coating with Smart Subambient Radiative Cooling (Advances in Materials, 448 cit., [doi:10.1002/adma.201906751](https://doi.org/10.1002/adma.201906751), evidence: simulation)
- 2019: Scalable Flexible Hybrid Membranes with Photonic Structures for Daytime Radiative Cooling (Advanced Functional Materials, 444 cit., [doi:10.1002/adfm.201907562](https://doi.org/10.1002/adfm.201907562), evidence: measured)
- 2021: 3D porous polymer film with designed pore architecture and auto-deposited SiO2 for highly efficient passive radiative cooling (-, 421 cit., [doi:10.1016/j.nanoen.2020.105600](https://doi.org/10.1016/j.nanoen.2020.105600), evidence: measured)
- 2020: Full Daytime Sub-ambient Radiative Cooling in Commercial-like Paints with High Figure of Merit (Cell Reports Physical Science, 357 cit., [arXiv:2008.03372](https://arxiv.org/abs/2008.03372), evidence: measured)
- 2022: Durable radiative cooling against environmental aging (Nature Communications, 346 cit., [doi:10.1038/s41467-022-32409-7](https://doi.org/10.1038/s41467-022-32409-7), evidence: both)
- 2020: Colored and paintable bilayer coatings with high solar-infrared reflectance for efficient cooling (Science Advances, 339 cit., [doi:10.1126/sciadv.aaz5413](https://doi.org/10.1126/sciadv.aaz5413), evidence: unspecified)
- 2019: Porous Polymers with Switchable Optical Transmittance for Optical and Thermal Regulation (-, 331 cit., [doi:10.1016/j.joule.2019.09.016](https://doi.org/10.1016/j.joule.2019.09.016), evidence: measured)
- 2016: Control over emissivity of zero-static-power thermal emitters based on phase-changing material GST (Light: Science & Applications, 322 cit., [arXiv:1611.04662](https://arxiv.org/abs/1611.04662), evidence: measured)
- 2021: Thermo‐Optically Designed Scalable Photonic Films with High Thermal Conductivity for Subambient and Above‐Ambient Radiative Cooling (Advanced Functional Materials, 317 cit., [doi:10.1002/adfm.202109542](https://doi.org/10.1002/adfm.202109542), evidence: both)
- 2024: A photoluminescent hydrogen-bonded biomass aerogel for sustainable radiative cooling (Science, 308 cit., [doi:10.1126/science.adn5694](https://doi.org/10.1126/science.adn5694), evidence: unspecified)
- 2019: Selection of polymers with functional groups for daytime radiative cooling (Materials today physics, 300 cit., [doi:10.1016/J.MTPHYS.2019.100127](https://doi.org/10.1016/J.MTPHYS.2019.100127), evidence: measured)
- 2018: A Multilayer Film Based Selective Thermal Emitter for Infrared Stealth Technology (Advanced Optical Materials, 296 cit., [doi:10.1002/adom.201801006](https://doi.org/10.1002/adom.201801006), evidence: measured)
- 2023: Dual-Mode Porous Polymeric Films with Coral-like Hierarchical Structure for All-Day Radiative Cooling and Heating. (ACS Nano, 272 cit., [doi:10.1021/acsnano.2c07293](https://doi.org/10.1021/acsnano.2c07293), evidence: both)
- 2024: Subambient daytime radiative cooling of vertical surfaces. (Science, 266 cit., [doi:10.1126/science.adn2524](https://doi.org/10.1126/science.adn2524), evidence: measured)
- 2020: Cellulose-Based Hybrid Structural Material for Radiative Cooling. (Nano letters (Print), 258 cit., [doi:10.1021/acs.nanolett.0c03738](https://doi.org/10.1021/acs.nanolett.0c03738), evidence: measured)
- 2022: Protecting ice from melting under sunlight via radiative cooling (Science Advances, 240 cit., [doi:10.1126/sciadv.abj9756](https://doi.org/10.1126/sciadv.abj9756), evidence: measured)

## Method notes

Volume probes are Semantic Scholar bulk-search totals (title/abstract keyword match) and include residual keyword collisions. The corpus is relevance-filtered by regex. Quantitative claims are regex-extracted from abstracts, so they are approximate and biased toward papers that state numbers in the abstract. Evidence type (measured / simulation / both) is keyword-based. All raw records are in `data/edge_raw/`.
