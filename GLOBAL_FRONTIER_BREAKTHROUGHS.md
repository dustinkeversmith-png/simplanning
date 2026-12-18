# GLOBAL FRONTIER BREAKTHROUGHS: Master Executive Report

*Generated 2026-11-04. Corpus: 275 sampled preprints across 4 domains and 36 sub-themes, plus 356 arXiv-wide volume queries (growth curves, 112 concept intersections, 16 cross-domain bridges). Domain dossiers: [`01_climate_materials_and_remediation_landscape.md`](01_climate_materials_and_remediation_landscape.md), [`02_non_von_neumann_and_physics_computing_landscape.md`](02_non_von_neumann_and_physics_computing_landscape.md), [`03_physical_ai_and_spatial_systems_landscape.md`](03_physical_ai_and_spatial_systems_landscape.md), [`04_edge_hardware_security_and_pqc_landscape.md`](04_edge_hardware_security_and_pqc_landscape.md). Graph: [`macro_research_graph.json`](macro_research_graph.json).*

## 1. Bottom line

The four frontiers share one structural pattern. **The headline device or algorithm result is mature, but the system-level property that decides real-world impact has barely been measured.** Examples: radiative coolers without long-term durability data, PFAS 'destruction' without fluorine mass balance, analog accelerators without end-to-end energy figures, robot foundation models without worst-case latency bounds, masked PQC without silicon-validated leakage models. The highest-leverage work in every domain is measuring that system-level property honestly and then engineering against it.

Highest-priority vectors by composite score:

1. **CLM-2** (Advanced Climate Materials & Radical Remediations): Can alkali-amended near-critical water reach >90% fluoride recovery from short-chain PFAS with <1% of fluorine leaving as CF4/C2F6?
1. **SEC-1** (Edge Defense & Physical Hardware Security): Can a second-order masked ML-KEM decapsulation, formally verified against a silicon-validated leakage model of an open RISC-V core, survive 10^6-trace TVLA and DL-profiled attacks at <5x cycle overhead?
1. **CMP-1** (Domain-Native & Non-Von Neumann Computing): Does an analog in-memory accelerator beat a same-node digital accelerator by at least 10x in *system* energy at iso-accuracy on transformer inference?

## 2. Ranked breakthrough vectors

Priority = analyst impact x feasibility (each 1-5, max 25) + a data-derived white-space bonus (0-3). The bonus rewards domains whose claimed gaps the arXiv intersections confirm as empty, and vectors that rely on virgin or nascent cross-domain bridges.

| Rank | Vector | Domain | Impact | Feasibility | Horizon | Bonus | Priority |
|---:|---|---|---:|---:|---|---:|---:|
| 1 | **CLM-2**: Can alkali-amended near-critical water reach >90% fluoride recovery from short-chain PFAS with <1% of fluorine... | climate | 5 | 4 | 1-3 yr | 3.0 | **23.0** |
| 2 | **SEC-1**: Can a second-order masked ML-KEM decapsulation, formally verified against a silicon-validated leakage model of... | security | 5 | 4 | 1-3 yr | 0.5 | **20.5** |
| 3 | **CMP-1**: Does an analog in-memory accelerator beat a same-node digital accelerator by at least 10x in *system* energy a... | computing | 5 | 4 | 1-3 yr | 0.0 | **20.0** |
| 4 | **PAI-3**: Can a multimodal fusion + control stack on an edge SoC be given a certified worst-case latency of <=10 ms at a... | physical_ai | 5 | 4 | 1-3 yr | 0.0 | **20.0** |
| 5 | **CLM-1**: Can a fluorine-free polymer radiative cooler match P(VdF-HFP) on optical performance and on 3-year outdoor dur... | climate | 4 | 4 | 1-3 yr | 2.0 | **18.0** |
| 6 | **CMP-2**: Can p-bit or thermodynamic hardware deliver 100x lower energy per *effective* independent sample than a GPU on... | computing | 5 | 3 | 3-7 yr | 0.67 | **15.67** |
| 7 | **CLM-3**: Is there a fluoride-tolerant catalyst that cleaves aliphatic perfluorinated C-F bonds with a turnover number a... | climate | 5 | 2 | 3-7 yr | 3.0 | **13.0** |
| 8 | **SEC-2**: Can an on-die spiking/event-driven monitor drawing under 10 uW detect voltage-glitch, clock-glitch and EM faul... | security | 4 | 3 | 1-3 yr | 1.0 | **13.0** |
| 9 | **PAI-1**: Can structure-preserving learned simulators keep error bounded over 10^4 steps of contact-rich dynamics where ... | physical_ai | 4 | 3 | 1-3 yr | 0.5 | **12.5** |
| 10 | **SEC-3**: Can RISC-V fault-tolerance extensions cut successful single-fault key-recovery attempts on ML-DSA signing belo... | security | 4 | 3 | 3-5 yr | 0.5 | **12.5** |
| 11 | **PAI-2**: Can event-native perception-to-actuation (no frame conversion) reach <1 ms sensor-to-actuator latency at 10x l... | physical_ai | 3 | 3 | 1-3 yr | 0.0 | **9.0** |
| 12 | **CMP-3**: Can an analog network trained entirely in situ with a local rule reach within 2 points of backprop accuracy on... | computing | 4 | 2 | 3-7 yr | 0.0 | **8.0** |

### 2.1 Feasibility x impact quadrants

- **High impact / hard bet:** CLM-3, CMP-3
- **High impact / medium risk:** CMP-2, SEC-2, PAI-1, SEC-3
- **High impact / near-term feasible:** CLM-2, SEC-1, CMP-1, PAI-3, CLM-1
- **Moderate impact / medium risk:** PAI-2

## 3. Top vectors in detail

### CLM-2 - Can alkali-amended near-critical water reach >90% fluoride recovery from short-chain PFAS with <1% of fluorine leaving as CF4/C2F6?

*Advanced Climate Materials & Radical Remediations - priority 23.0*

- **Hypothesis:** Excess hydroxide below 400 C diverts perfluoroalkyl radicals to stepwise HF elimination and decarboxylation, so they do not recombine into perfluorocarbons. The fluorine mass balance closes when fluoride (IC), residual organofluorine (19F-NMR, TOF/CIC) and off-gas (FTIR/GC-MS) are measured together.
- **Kill criterion:** If closed fluorine balances on PFBA/TFA show >5% fluorine unaccounted for or >1% as volatile PFCs at any tested residence time, the hypothesis is rejected.
- **Real-world leverage:** Makes 'destruction' auditable. Without closure, PFAS treatment cannot be certified, and short-chain PFAS (the regulatory replacement chemistry) cannot be destroyed with confidence.

### SEC-1 - Can a second-order masked ML-KEM decapsulation, formally verified against a silicon-validated leakage model of an open RISC-V core, survive 10^6-trace TVLA and DL-profiled attacks at <5x cycle overhead?

*Edge Defense & Physical Hardware Security - priority 20.5*

- **Hypothesis:** Robust-probing verification with transition and glitch extensions, run on the core's actual RTL, captures the leakage that breaks 'proven' masked code on real cores, and fixing those leaks costs less than the order increase usually applied instead.
- **Kill criterion:** If TVLA |t| > 4.5 persists at 10^6 traces, or DL attacks recover the key with fewer than 10^6 traces, in code that passes the verifier, the leakage model is insufficient and the approach fails.
- **Real-world leverage:** Gives the open-hardware ecosystem a provable and testable route to SCA-resistant PQC for the 2030-2035 migration of embedded fleets.

### CMP-1 - Does an analog in-memory accelerator beat a same-node digital accelerator by at least 10x in *system* energy at iso-accuracy on transformer inference?

*Domain-Native & Non-Von Neumann Computing - priority 20.0*

- **Hypothesis:** Yes, but only with three conditions: static projection and MLP weights in analog, attention in digital, and ADC precision of 6 bits or less, recovered with hardware-aware training and per-column calibration.
- **Kill criterion:** If a full energy breakdown (MVM + ADC/DAC + digital ops + SRAM/DRAM traffic + recalibration amortised) at <1% accuracy loss shows less than 3x advantage over a same-node INT8 systolic array, the analog-for-LLM thesis fails at that node.
- **Real-world leverage:** Settles where analog IMC belongs in the AI datacenter and edge roadmap.

### PAI-3 - Can a multimodal fusion + control stack on an edge SoC be given a certified worst-case latency of <=10 ms at a deadline-miss rate of 10^-6 or lower, with a learned high-level policy inside a runtime-assured envelope?

*Physical AI & Real-Time Cyber-Physical Systems - priority 20.0*

- **Hypothesis:** Static-shape compiled networks on a timing-isolated accelerator partition, combined with a Simplex-style verified fallback controller and a control-barrier safety filter, make learned components certifiable without proving the network itself correct.
- **Kill criterion:** If measured latency over >=10^7 frames under realistic interference exceeds the statically derived bound, or the miss rate cannot be pushed below 10^-4 without disabling the accelerator, the approach fails.
- **Real-world leverage:** This is the gate between VLA-style intelligence and safety-certified deployment in vehicles, aircraft, surgery and industrial automation.

### CLM-1 - Can a fluorine-free polymer radiative cooler match P(VdF-HFP) on optical performance and on 3-year outdoor durability?

*Advanced Climate Materials & Radical Remediations - priority 18.0*

- **Hypothesis:** Hierarchically porous polyolefin or silicone matrices with UV-screening inorganic scatterers (e.g., Al2O3/BaSO4/hBN) can keep solar reflectance >=0.95 and 8-13 um emissivity >=0.90, with less than 2% absolute reflectance loss, after 2,000 h ASTM G155 exposure plus 24 months in three Koppen zones (incl. one humid tropical site).
- **Kill criterion:** If no fluorine-free formulation keeps a reflectance loss below 3% after 2,000 h of accelerated weathering while the fluoropolymer control stays below 1%, the hypothesis is rejected.
- **Real-world leverage:** Removes the regulatory time bomb under the largest deployable passive-cooling material class, and lets PDRC scale under PFAS restrictions.

### CMP-2 - Can p-bit or thermodynamic hardware deliver 100x lower energy per *effective* independent sample than a GPU on a practically relevant sampling task?

*Domain-Native & Non-Von Neumann Computing - priority 15.67*

- **Hypothesis:** For sparse Boltzmann-type distributions (molecular configuration ensembles, lattice/discrete Gaussian sampling, Bayesian posteriors), parallel asynchronous stochastic devices mix fast enough that their per-flip energy advantage (fJ against pJ) survives correction for autocorrelation.
- **Kill criterion:** If integrated-autocorrelation-corrected energy per effective sample is within 10x of GPU parallel tempering at matched KL/total-variation, or the advantage shrinks as N grows, the hypothesis is rejected.
- **Real-world leverage:** Would open a new computing class for sampling-heavy science (chemistry, materials, cryptographic sampling, probabilistic AI).

## 4. Saturation vs. frontier map (measured)

| Domain | Consensus / crowded sub-themes | Emerging or thin sub-themes |
|---|---|---|
| climate | `atmospheric_window_emitters`, `passive_heat_dissipation`, `cf_bond_activation`, `supercritical_systems`, `carbon_capture_sorbents`, `ml_materials_discovery` | `pdrc_polymers`, `pfas_destruction`, `co2_electroreduction` |
| computing | `thermodynamic_probabilistic`, `ising_machines`, `rram_nonidealities`, `neuromorphic_silicon`, `reversible_landauer` | `photonic_matrix_accel`, `analog_in_memory`, `on_chip_learning`, `physical_neural_networks` |
| physical_ai | `neural_physics_simulators`, `world_models_robotics`, `event_based_sensing`, `sim_to_real`, `vision_language_action` | `differentiable_physics`, `realtime_multimodal_fusion`, `safe_learning_control`, `deterministic_inference_wcet` |
| security | `pqc_masking`, `fault_countermeasures`, `dl_side_channel_attacks`, `neuromorphic_anomaly`, `tinyml_anomaly_edge` | `mlkem_side_channel`, `mldsa_side_channel_fault`, `riscv_fault_injection`, `accelerator_side_channels` |

Fastest-accelerating sub-themes overall (per-year growth, 2024-26 vs 2021-23, minimum 20 preprints):

- `physical_ai/vision_language_action`: 384.96x (windows 2 / 0 / 7 / 2560)
- `physical_ai/world_models_robotics`: 15.8x (windows 15 / 21 / 74 / 1111)
- `security/mlkem_side_channel`: 9.12x (windows 0 / 2 / 3 / 26)
- `security/mldsa_side_channel_fault`: 6.32x (windows 0 / 1 / 3 / 18)
- `security/tinyml_anomaly_edge`: 4.66x (windows 0 / 2 / 7 / 31)
- `security/neuromorphic_anomaly`: 4.4x (windows 2 / 14 / 11 / 46)
- `climate/co2_electroreduction`: 4.21x (windows 1 / 5 / 4 / 16)
- `computing/physical_neural_networks`: 3.68x (windows 12 / 17 / 38 / 133)

Slowest (stalled or saturating):

- `climate/pdrc_polymers`: 0.79x (windows 1 / 13 / 16 / 12)
- `climate/supercritical_systems`: 0.88x (windows 18 / 16 / 25 / 21)
- `climate/pfas_destruction`: 0.94x (windows 8 / 5 / 18 / 16)
- `security/fault_countermeasures`: 0.99x (windows 5 / 7 / 18 / 17)
- `computing/reversible_landauer`: 1.11x (windows 215 / 117 / 97 / 102)
- `climate/atmospheric_window_emitters`: 1.17x (windows 36 / 10 / 9 / 10)

## 5. Cross-domain bridges: where one field's principle could unblock another

| Bridge | From -> To | Total preprints | Status | Recent growth |
|---|---|---:|---|---:|
| `ising_inverse_photonic_design` | computing -> climate | 10 | Virgin (<=10 preprints) | 4.21x |
| `prob_hw_lattice_sampling` | computing -> security | 15 | Nascent (11-60) | 2.37x |
| `memristor_side_channel_puf` | computing -> security | 15 | Nascent (11-60) | 1.05x |
| `ml_for_pfas` | physical_ai -> climate | 19 | Nascent (11-60) | 0.58x |
| `prob_hw_for_molecular_sampling` | computing -> climate | 21 | Nascent (11-60) | 1.75x |
| `neuromorphic_power_trace_monitor` | computing -> security | 27 | Nascent (11-60) | 2.24x |
| `neural_operator_reactors` | physical_ai -> climate | 39 | Nascent (11-60) | 4.51x |
| `radiative_cooling_ml_design` | physical_ai -> climate | 46 | Nascent (11-60) | 2.89x |
| `fault_injection_cps` | security -> physical_ai | 71 | Developing (61-250) | 3.23x |
| `event_sensing_security` | physical_ai -> security | 78 | Developing (61-250) | 2.11x |
| `analog_mpc` | computing -> physical_ai | 141 | Developing (61-250) | 1.58x |
| `imc_for_pqc` | computing -> security | 148 | Developing (61-250) | 2.82x |
| `neuromorphic_event_robotics` | computing -> physical_ai | 170 | Developing (61-250) | 2.89x |
| `thermodynamic_hw_for_physics_sim` | computing -> physical_ai | 216 | Developing (61-250) | 2.07x |
| `rc_for_compute_thermal` | climate -> computing | 240 | Developing (61-250) | 1.45x |
| `pqc_in_control_loops` | security -> physical_ai | 487 | Established (>250) | 2.80x |

**8 of 16 bridges are virgin or nascent.** These are the cheapest places to stake out new ground, because each one combines two individually mature fields:

- **`ising_inverse_photonic_design`** (10): Multilayer and metasurface emitters for the 8-13 um window are discrete combinatorial design problems (material choice and thickness per layer) and map naturally to QUBO. A cheap test bed for Ising hardware on a problem with real value.
- **`prob_hw_lattice_sampling`** (15): Lattice schemes need uniform, binomial or discrete-Gaussian sampling (Falcon/FN-DSA especially), and that sampling is a leading leakage source. Physical entropy devices could sample natively with less algorithmic leakage.
- **`memristor_side_channel_puf`** (15): Device stochasticity that ruins analog accuracy makes good PUF entropy. The same physics leaks weights through power, which matters for in-memory AI at the edge.
- **`ml_for_pfas`** (19): ML interatomic potentials trained on C-F scission transition states and fluoride binding can screen catalysts (CLM-3) and predict products of incomplete destruction (CLM-2).
- **`prob_hw_for_molecular_sampling`** (21): Catalyst discovery for C-F cleavage is bottlenecked by sampling rare, high-barrier configurations (fluoride-bound intermediates, solvent shells at supercritical density). Physics-native samplers cut the cost per configuration sample. The bridge is real only if CMP-2 holds.
- **`neuromorphic_power_trace_monitor`** (27): The inverse of DL side-channel attacks: run the learned classifier on-die as a micro-watt defender that watches the same traces an attacker would.
- **`neural_operator_reactors`** (39): SCWO reactors fail by salt plugging and corrosion, which are fast, nonlinear and multiphase events. Neural-operator surrogates running inside the control loop are the bridge from physical AI to remediation engineering.
- **`radiative_cooling_ml_design`** (46): Calibration bridge: ML inverse design of radiative coolers is expected to be well populated.

### 5.1 Data surprises: white space the analysts did not pre-specify

The lowest-coverage concept intersections per domain, found mechanically from the co-occurrence matrix:

- **climate:** `radiative_cooling` x `cf_bond` (0 preprints, 0.00% of the smaller field); `cf_bond` x `durability` (0 preprints, 0.00% of the smaller field); `cf_bond` x `life_cycle` (0 preprints, 0.00% of the smaller field)
- **computing:** `neuromorphic` x `combinatorial_opt` (12 preprints, 0.32% of the smaller field); `in_memory` x `combinatorial_opt` (13 preprints, 0.34% of the smaller field); `photonic_nn` x `probabilistic` (2 preprints, 0.50% of the smaller field)
- **physical_ai:** `event_camera` x `formal_verification` (0 preprints, 0.00% of the smaller field); `learned_sim` x `formal_verification` (1 preprints, 0.04% of the smaller field); `event_camera` x `world_model` (1 preprints, 0.07% of the smaller field)
- **security:** `lattice_pqc` x `neuromorphic` (0 preprints, 0.00% of the smaller field); `lattice_pqc` x `formal_verification` (3 preprints, 0.26% of the smaller field); `anomaly_detection` x `formal_verification` (5 preprints, 0.29% of the smaller field)

The computing result stands out. Neuromorphic, in-memory and memristive substrates almost never target combinatorial optimisation, even though they run the same analog relaxation physics that Ising machines use for it. Repurposing existing neuromorphic/IMC silicon as optimisation or sampling engines is an unclaimed, low-capex route that complements CMP-2.

## 6. Knowledge-graph analytics

Graph size: 409 nodes, 790 edges. Node kinds: breakout_vector=12, concept=32, consensus_claim=16, cross_domain_bridge=16, domain=4, frontier_gap=18, paper=275, subtheme=36.

Keystone nodes (highest betweenness centrality outside the paper layer). These are the ideas that connect the most otherwise-separate parts of the map:

- `bridge:prob_hw_for_molecular_sampling` - 0.077
- `bridge:ml_for_pfas` - 0.062
- `bridge:event_sensing_security` - 0.060
- `bridge:neural_operator_reactors` - 0.060
- `bridge:fault_injection_cps` - 0.055
- `bridge:rc_for_compute_thermal` - 0.051
- `bridge:ising_inverse_photonic_design` - 0.051
- `bridge:pqc_in_control_loops` - 0.050
- `bridge:prob_hw_lattice_sampling` - 0.049
- `bridge:neuromorphic_power_trace_monitor` - 0.048

## 7. Data-vs-narrative audit

Each analyst claim was checked mechanically against the arXiv telemetry:

| Domain | Consensus claims supported | Frontier gaps confirmed as white space | Gaps challenged (populated) |
|---|---|---|---|
| climate | 0/4 (mixed 3) | 5/5 (mixed 0) | - |
| computing | 2/4 (mixed 1) | 0/5 (mixed 1) | System-level energy accounting in analog IMC; Analog hardware for attention / dynamic-weight workloads; Fair scaling benchmarks for Ising and probabilistic hardware; In-situ physical learning |
| physical_ai | 3/4 (mixed 1) | 0/4 (mixed 3) | Asynchronous multimodal fusion under a <10 ms budget |
| security | 1/4 (mixed 3) | 1/4 (mixed 3) | - |

A *challenged* gap does not mean the gap is false. It means the topic pair is already being published on, so the open problem is one of depth (unsolved despite attention) rather than neglect. The dossiers note this case by case.

## 8. Recommended portfolio

- **Do now (1-3 yr, high confidence):** CLM-2, SEC-1, CMP-1, PAI-3, CLM-1. These are measurement-and-engineering programmes with clear kill criteria, and they de-risk regulatory or migration deadlines (PFAS restrictions, PQC 2030-35 timelines, safety certification of learned control).
- **Seed as options (3-7 yr, asymmetric upside):** CMP-2, CLM-3, SEC-2, PAI-1, SEC-3, PAI-2, CMP-3. Fund small falsification experiments first, since each kill criterion can be tested for well under 10% of the full programme cost.
- **Cross-domain moonshot:** physics-native samplers (CMP-2) are the hub. If they work, they feed catalyst discovery (CLM-3), lattice-crypto sampling (security), and stochastic physics simulation (PAI-1). If they fail their kill criterion, three bridges close at once, so this experiment carries the most information of any on the map.

## 9. Method and limitations

See `macro_landscape_mapper.py` (crawler), `frontier_knowledge.py` (analyst layer) and `compile_frontier_synthesis.py` (fusion). Volume counts come from arXiv keyword search and measure attention, not truth. Synonyms are missed, chemistry is under-indexed, and the 2024-26 window is partial. The climate white-space bonus is partly inflated by that chemistry under-indexing, so read the climate ranking as 'confirmed neglected on the physical-science and computational side'. Feasibility and impact scores are expert judgments made explicit so they can be argued with. Re-running both scripts refreshes every number in this report.

## 10. Physical-sciences extension (deep_physics_frontier.py)

*Added 2026-11-05. Five physical-sciences domains mapped across OpenAlex, Crossref and arXiv (430 relevant papers). Dossiers in [`dossiers/physics/`](dossiers/physics/). Graph: `data/master_physics_graph.json`.*

Ranking is by **viability-gap score** (0-5): how rarely each domain's abstracts report long-duration, system-efficiency and reliability metrics. A high score means the deployment-deciding numbers are mostly missing, so a measurement programme there has the most new information to add.

| Domain | Papers | Long-duration | System efficiency | Reliability | Relative-only claims | Simulation-only | Gap score |
|---|---:|---:|---:|---:|---:|---:|---:|
| [Supercritical Geothermal & Extreme Subsurface Materials](dossiers/physics/01_supercritical_geothermal_materials.md) | 85 | 16.5% | 3.5% | 32.9% | 0.0% | 15.3% | **4.12** |
| [Long-Duration Non-Lithium Grid Storage Chemistry](dossiers/physics/02_long_duration_grid_storage_chemistry.md) | 97 | 19.6% | 3.1% | 41.2% | 2.1% | 6.2% | **3.94** |
| [Analog Photonic PDE Solvers](dossiers/physics/03_analog_photonic_pde_solvers.md) | 76 | 2.6% | 2.6% | 17.1% | 0.0% | 21.1% | **4.63** |
| [MHD Liquid-Metal Pumping & Metering for Industrial Heat](dossiers/physics/04_magnetohydrodynamic_liquid_metal_transport.md) | 87 | 10.3% | 1.1% | 24.1% | 1.1% | 17.2% | **4.41** |
| [Ultra-Wide-Bandgap Power Semiconductors](dossiers/physics/05_ultrawide_bandgap_power_semiconductors.md) | 85 | 8.2% | 2.4% | 35.3% | 1.2% | 7.1% | **4.23** |

### Ranked falsifiable vectors

| Rank | ID | Domain | Hypothesis | Gap score |
|---:|---|---|---|---:|
| 1 | **PDE-H1** | Analog Photonic PDE Solvers | A photonic linear solver used as a preconditioner inside a digital iterative solver reduces iteration count by more than 3x for a 2D Poisson problem, with total energy below the digital-only baseline when laser wall-plug and conversion energy are included. | 4.63 |
| 2 | **PDE-H2** | Analog Photonic PDE Solvers | Closed-loop optical feedback calibration holds effective solver precision above 6 bits over 8 hours under +/-2 C ambient swings without per-iteration digital recalibration. | 4.63 |
| 3 | **MHD-H1** | MHD Liquid-Metal Pumping & Metering for Industrial Heat | An annular linear induction pump with high-temperature ceramic-insulated coils reaches over 30% wire-to-fluid efficiency on a liquid-tin loop at 600 C without active coil cooling. | 4.41 |
| 4 | **MHD-H2** | MHD Liquid-Metal Pumping & Metering for Industrial Heat | A waveguide ultrasonic transit-time flowmeter stays within 2% of a reference (calorimetric or EM) flow measurement over 1,000 h at 600 C. | 4.41 |
| 5 | **UWBG-H1** | Ultra-Wide-Bandgap Power Semiconductors | Ga2O3 MOSFETs on bonded Ga2O3-on-SiC or diamond composite substrates sustain at least 2x the continuous current density of bulk-substrate devices at the same junction temperature. | 4.23 |
| 6 | **UWBG-H2** | Ultra-Wide-Bandgap Power Semiconductors | NiO/Ga2O3 heterojunction diodes show less than 10% leakage-current increase after 1,000 h high-temperature reverse bias (HTRB) at 80% rated voltage, 150 C. | 4.23 |
| 7 | **GEO-H1** | Supercritical Geothermal & Extreme Subsurface Materials | Corrosion rate of candidate alloys (HEA, Ni-superalloy, Ti grade) in synthetic acidic chloride/H2S brine at 400 C / 25 MPa is at least 5x higher than in deionised supercritical water. | 4.12 |
| 8 | **GEO-H2** | Supercritical Geothermal & Extreme Subsurface Materials | A SiC JFET signal-conditioning circuit with high-temperature packaging (sintered-Ag or Au die attach, ceramic hermetic housing) operates continuously for 1,000 h at 400 C with less than 10% gain drift and no active cooling. | 4.12 |
| 9 | **LDES-H1** | Long-Duration Non-Lithium Grid Storage Chemistry | Iron anodes with sulfide additives lose less than 1% capacity per week to self-discharge over a 12-week rest, while additive-free controls lose more than 5% per week. | 3.94 |
| 10 | **LDES-H2** | Long-Duration Non-Lithium Grid Storage Chemistry | HER current measured by gas chromatography during rest correlates with capacity loss (r > 0.8), so in-situ H2 measurement can replace months-long capacity tests as a screening metric. | 3.94 |
