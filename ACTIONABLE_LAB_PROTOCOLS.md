# ACTIONABLE LAB PROTOCOLS: Five Frontier Edge Cases

*Generated 2026-11-05. Each protocol is designed to **falsify** a specific hypothesis cheaply. Kill criteria are stated before any experiment, and every claim in the source catalog was first checked against journal-wide literature (see `dossiers/`).*

## Summary

| # | Edge case | Catalog claim verdicts | First decisive experiment | Time / cost |
|---|---|---|---|---|
| 1 | [Fluoropolymer-Free Radiative Cooling](dossiers/01_fluoropolymer_free_radiative_cooling.md) | CONFIRMED; OVERSTATED; CONFIRMED | 2,000 h xenon-arc race: 4 fluorine-free coatings vs. P(VdF-HFP), CIC-verified F content | Accelerated arm: 4 months, ~$60-120k with existing spectrometers |
| 2 | [Memristive & Spiking Ising / Combinatorial Systems](dossiers/02_memristive_ising_combinatorial_systems.md) | CONFIRMED; OVERSTATED; NOT ESTABLISHED | Hamiltonian-fidelity + TTS99 on G-set (N >= 800) on an existing RRAM chip vs. tuned GPU parallel tempering | 12-18 months with access to an existing RRAM test chip |
| 3 | [Closed Mass-Balance PFAS Mineralization](dossiers/03_closed_mass_balance_pfas_mineralization.md) | CONFIRMED; PARTLY CONFIRMED; CONFIRMED | TFA under HALT with sealed-headspace FTIR for CHF3 + four-compartment F balance | 6-9 months, ~$150-250k given access to 19F NMR and LC-HRMS |
| 4 | [PQC on RISC-V: Physical Leakage & Countermeasures](dossiers/04_pqc_riscv_physical_leakage_countermeasures.md) | PARTLY CONFIRMED; PARTLY CONFIRMED; OVERSTATED | TVLA at 10^6 traces on probing-secure masked ML-KEM on two RISC-V silicon targets | 9-12 months |
| 5 | [Deterministic Physical AI Control Stacks](dossiers/05_deterministic_physical_ai_control_stacks.md) | CONFIRMED; CONFIRMED; NOT TESTABLE FROM ABSTRACTS | Heavy-tailed delay injection between VLA and an MPC/CBF inner loop, 10^4 episodes | 6-9 months, ~$80-150k hardware (arm or drone fleet, Orin, real-time MCU boards, logic analyser) plus 1-2 FTE |

## Portfolio logic

- **Fastest information per dollar:** C (6-9 months; one decisive headspace measurement settles whether low-temperature TFA mineralisation is climate-positive) and D (the equipment is commodity ChipWhisperer-class gear, and TVLA results arrive within weeks).
- **Highest regulatory urgency:** A (the PFAS restriction timeline) and D (PQC migration deadlines, 2030-2035).
- **Highest technical risk / upside:** B. Most published advantages lack fair baselines, so expect the kill criterion to fire unless the ADC-free architecture holds at N >= 800.
- **Architecture, not model:** E. Safety comes from timing isolation and runtime assurance, and the experiment is designed to show the VLA can be arbitrarily late without a safety violation.

---

## 1. Fluoropolymer-Free Radiative Cooling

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

---

## 2. Memristive & Spiking Ising / Combinatorial Systems

**Objective.** Measure, not simulate, whether memristive crossbars solve combinatorial optimisation more efficiently than state-of-the-art GPU heuristics at meaningful sizes.

**Hypotheses under test.**

- **B-H1:** A continuous-time memristive Hopfield/Ising solver (nonvolatile 1T1R crossbar for J, comparator spins, tunable read-noise annealing, no ADC in the loop) reaches >=10x lower energy-to-solution than GPU parallel tempering at matched TTS99 on G-set Max-Cut instances with N >= 800. *Falsified if:* At N >= 800, energy-to-solution including peripheral and programming energy (amortised over the batch) is within 10x of an optimised GPU PT/SB baseline, or TTS99 diverges.
- **B-H2:** Hamiltonian fidelity, not annealing quality, limits memristive Ising accuracy. The residual energy gap correlates more strongly with conductance error in J (sigma_G/G) than with the annealing schedule. *Falsified if:* Under a sweep of programmed J error (sigma_G/G from 1% to 15%) and annealing schedules, the schedule explains more variance in the residual energy than J error does.
- **B-H3:** Volatile diffusive memristors used as stochastic spins (true-random, tunable bias) let a crossbar sample Boltzmann distributions with the effective sample size per joule >=10x that of digital pseudo-random p-bit emulation. *Falsified if:* Device-to-device and cycle-to-cycle bias drift requires per-spin calibration often enough that the calibration energy erases the advantage.

**Materials / systems.** 1T1R HfOx or TaOx RRAM crossbar test chip (>=128x128 tiles, multi-level), comparator-based spin array, programmable read-voltage noise control. Optional: Ag/SiO2 diffusive-memristor spin array for B-H3.

**Test rig.**

- Probe station or packaged test board with 128+ channel DAC/comparator interface (FPGA controller)
- Precision source-measure units for conductance programming and verification (write-verify loops)
- Power measurement: per-rail shunt + 1 MS/s DAQ to separate array, periphery and controller energy
- GPU baseline: tuned parallel tempering and simulated bifurcation on a current datacenter GPU, energy measured by NVML
- Benchmark set: G-set Max-Cut (G1-G22, N=800-2,000; tiled), Sherrington-Kirkpatrick instances with planted ground state, small weighted QUBO from power-grid unit commitment

**Procedure.**

1. Program J with write-verify, and record the conductance error distribution (sigma_G/G) per tile
2. Compute Hamiltonian fidelity: the brute-force or exact ground state of the programmed (read-back) J vs. the intended J
3. Run annealing with read-voltage noise schedules (linear, exponential, adaptive), 1,000 runs per instance
4. Measure TTS99, residual energy and energy-to-solution including programming energy amortised over a declared batch size
5. Run the GPU baselines on identical instances with equal-effort tuning budgets (documented hyperparameter search)
6. Sweep sigma_G/G deliberately (B-H2) and fit residual energy ~ f(sigma_G, schedule)

**Measured quantities.** TTS99 (s); Energy-to-solution (J) at 99% success; Residual energy vs. best known; Hamiltonian fidelity (ground-state overlap); sigma_G/G after write-verify; Programming energy per J update

**Failure metrics (kill criteria).**

- Energy-to-solution advantage < 10x vs. GPU PT/SB at N >= 800 (B-H1 rejected)
- Success probability < 1% at N >= 800 for any schedule
- Programmed-J ground state differs from the intended ground state in > 10% of instances (fidelity failure)
- Advantage disappears once programming energy is included at a realistic batch size (< 100 solves per program)

**Timeline / cost (order of magnitude).** 12-18 months with access to an existing RRAM test chip. ~$250-500k including GPU baseline engineering. A new tape-out adds 12 months and ~$1M.

**Why now (from the evidence).** Journal-wide: memristor x combinatorial/Ising = 103 vs. memristor x neural network = 7028 (ratio 1.5%), and 0.30% of all 34474 memristor papers. Spiking/neuromorphic x combinatorial = 331. The 0.3% figure was arXiv-specific; the order of magnitude holds.

---

## 3. Closed Mass-Balance PFAS Mineralization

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

---

## 4. PQC on RISC-V: Physical Leakage & Countermeasures

**Objective.** Measure the gap between probing-model-secure and silicon-secure masked ML-KEM on open RISC-V cores, and test netlist-verified masking plus hiding as a remedy.

**Hypotheses under test.**

- **D-H1:** A first-order masked ML-KEM decapsulation that passes a probing-model verifier but has NOT been verified at netlist level shows first-order TVLA leakage (|t| > 4.5) within 10^5 traces on real RISC-V silicon, caused by register-overwrite and forwarding transitions. *Falsified if:* No first-order leakage at 10^6 traces on two distinct RISC-V silicon targets (e.g., GD32VF103 Bumblebee and FE310 E31).
- **D-H2:** Netlist-level verification (Coco-style) scales to the full ML-KEM decapsulation critical path (masked decode/compare/A2B) on Ibex within 48 h of compute, and the verified code shows no first-order leakage at 10^6 traces on Ibex-on-FPGA and Ibex-based silicon. *Falsified if:* Verification fails to terminate in 7 days, or verified code still leaks at |t| > 4.5 (leakage outside the netlist model, e.g., coupling or power-network effects).
- **D-H3:** Clock randomisation or jitter raises DL-profiled attack trace counts by at most about 10x against an attacker with alignment preprocessing. It cannot replace masking. *Falsified if:* With jitter enabled, DL attacks with state-of-the-art alignment fail at 100x the traces needed without jitter.

**Materials / systems.** Targets: GD32VF103 (RISC-V Bumblebee), SiFive FE310 (CW308T-FE310), Ibex on Artix-7 (CW305), and OpenTitan Earl Grey silicon where available. Software: pqm4/pqriscv ML-KEM-768 reference and constant-time code, first- and second-order masked variants (ported), plus a netlist-verified variant.

**Test rig.**

- ChipWhisperer-Husky (or 1-5 GS/s oscilloscope) with shunt measurement on the core supply. CW308 UFO carrier
- Near-field EM probe (e.g., Langer RF-U 5-2) on an XYZ stage for localised EM
- Fault injection: ChipWhisperer crowbar voltage glitch, ChipSHOUTER EMFI. Optional laser station (1064 nm) on decapsulated parts
- Trace store >= 10^7 traces per target (fixed-vs-random and random-key sets)
- Verification: Coco or Coco-Alma flow on Ibex netlist (Yosys synthesis) and maskVerif for gadgets

**Procedure.**

1. Build each implementation with identical toolchain flags. Record cycle counts (overhead vs. unprotected)
2. TVLA first and second order, fixed-vs-random, 10^5 -> 10^6 -> 10^7 traces. Locate leaking cycles and map them to instructions
3. Profiled DL attacks (CNN/MLP, ASCAD-style) on message decode and the FO re-encryption compare. Report traces-to-key-rank-1
4. Run netlist verification on Ibex for the masked gadgets and then the full decapsulation path. Fix flagged instruction sequences and re-measure
5. Enable hiding (clock jitter, random delays, shuffling) and repeat the DL attacks with alignment preprocessing (D-H3)
6. Fault campaigns on the decapsulation (skip compare, corrupt re-encryption) and ML-DSA signing (loop abort), >=10^5 shots each. Log exploitable fault rate

**Measured quantities.** TVLA max |t| vs. trace count; Traces to key recovery (DL profiled); Cycle overhead (x); Verification time and outcome; Exploitable faults per 10^5 shots

**Failure metrics (kill criteria).**

- Netlist-verified code leaks |t| > 4.5 at <= 10^6 traces (D-H2 rejected, model incomplete)
- Masking overhead > 10x for first order (impractical for MCU deployment)
- Hiding raises DL attack traces < 10x (D-H3 confirmed: hiding is not a substitute)
- Exploitable fault rate > 10^-4 per shot on the decapsulation compare

**Timeline / cost (order of magnitude).** 9-12 months. ~$80-150k equipment (ChipWhisperer + EM + EMFI) plus 1.5 FTE. Laser FI adds ~$150k or a lab partnership.

**Why now (from the evidence).** Netlist-level verification of masked software on RISC-V already exists (Coco on Ibex, 2021), so the problem is known. Its application to full lattice PQC is thin: in the corpus, 93 lattice-PQC physical-security papers, of which 4.3% involve RISC-V (ARM 49.5%) and 12.9% involve formal verification or proofs. Journal-wide: 24 RISC-V vs. 159 ARM/Cortex-M papers.

---

## 5. Deterministic Physical AI Control Stacks

**Objective.** Show that safety in a learned-control stack can be guaranteed by architecture and timing isolation rather than by making the foundation model deterministic.

**Hypotheses under test.**

- **E-H1:** A three-tier stack (VLA at 2-10 Hz on GPU -> distilled linear/Koopman MPC at 500-1,000 Hz on a real-time core -> CBF filter on a lockstep MCU) keeps zero safety-constraint violations under injected VLA delays up to 500 ms, with task success degraded by less than 15%. *Falsified if:* Any constraint violation in >=10^4 episodes with injected delays, or task success drops by more than 30% at a 300 ms median injected delay.
- **E-H2:** On an embedded GPU SoC under co-runner memory contention, DNN inference p99.9999 latency is >=5x the median. Static-shape compilation plus memory-bandwidth partitioning brings it under 1.5x. *Falsified if:* Over 10^7 inferences, the p99.9999/median ratio stays below 2x without mitigation, so the tail problem is overstated for that SoC class, or stays above 3x with mitigation.
- **E-H3:** An MBPTA/EVT pWCET estimate derived from 10^6 samples bounds the observed maximum over a further 10^8 samples at 10^-9 exceedance. *Falsified if:* The observed maximum in the validation set exceeds the EVT bound, which happens when the timing behaviour violates i.i.d. or EVT assumptions.

**Materials / systems.** Platform: 7-DoF arm (or a Crazyflie-class quadrotor for the high-rate variant). Compute: Jetson AGX Orin (VLA + vision), real-time core (Cortex-R52 or Orin's safety island / STM32H7 / RISC-V real-time MCU) for MPC + CBF. Models: an open VLA (e.g., OpenVLA-class) and a distilled Koopman/linear surrogate fit on 10^5 transitions.

**Test rig.**

- GPIO timestamping at sensor capture, VLA output, MPC solve and actuator command, logged by a logic analyser (>=100 MHz)
- Interference generator: co-running DNN, stress-ng memory-bandwidth hogs, DVFS on/off, thermal chamber 25-70 C
- Delay/fault injector between the VLA and the planner: fixed, heavy-tailed (Pareto) and burst delays up to 1 s, plus dropped and stale messages
- Safety envelope: workspace keep-out zones, joint and torque limits, encoded as CBFs. Violations logged by an independent monitor MCU
- pWCET tooling: MBPTA-CV / EVT fitting on the timing logs

**Procedure.**

1. Characterise baseline latency distributions (10^7 samples per component) with and without interference. Compute p50/p99/p99.9999/max
2. Apply static-shape compilation (TensorRT fixed shapes) and memory partitioning. Re-measure (E-H2)
3. Fit EVT pWCET on 10^6 samples. Validate on 10^8 samples (E-H3)
4. Run 10^4 pick-place or obstacle-avoidance episodes per delay profile, logging task success, constraint violations and filter interventions
5. Ablate the CBF, then the MPC tier (VLA -> actuators directly), to show that the safety comes from the architecture
6. Run a model-mismatch monitor on the surrogate. Measure how often the system falls back to the conservative controller

**Measured quantities.** End-to-end latency p50/p99/p99.9999/max per tier; Deadline miss rate at 1 kHz; Constraint violations per 10^4 episodes; Task success vs. injected-delay profile; Filter intervention rate; pWCET bound vs. observed max

**Failure metrics (kill criteria).**

- >=1 safety violation in 10^4 episodes with the full stack (E-H1 rejected)
- Inner-loop deadline miss rate > 10^-6 at 1 kHz on the real-time core
- Observed max > pWCET bound in validation (E-H3 rejected)
- Task success < 70% of the no-delay baseline at a 300 ms median injected delay

**Timeline / cost (order of magnitude).** 6-9 months, ~$80-150k hardware (arm or drone fleet, Orin, real-time MCU boards, logic analyser) plus 1-2 FTE.

**Why now (from the evidence).** Of 8 abstracts stating a latency in ms, 12.5% mention tail, worst-case, jitter or deadline statistics. Median stated latency: 90.0 ms. 20.0% of stated values are <= 10 ms.

---

## Caveats

- Cost and timeline figures are order-of-magnitude planning estimates, not quotes.
- Prior-art pointers are orientation, not a systematic review. Run a targeted literature check before committing funds to each arm.
- Catalog figures not reproduced by this run (e.g., '1000x', '<10,000 traces', '300 ms spikes') are treated as hypotheses, and the protocols are built to measure them.
