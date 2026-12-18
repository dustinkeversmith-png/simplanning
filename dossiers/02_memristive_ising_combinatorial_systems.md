# Memristive & Spiking Ising / Combinatorial Systems: Deep Edge-Case Dossier

*Generated 2026-11-05 by `deep_edge_dossier.py`. Corpus: 198 relevant papers (from 215 retrieved; Semantic Scholar most-cited + most-recent, plus arXiv), 5 open-access full texts read, 10 journal-wide volume probes. Evidence types: unspecified 49, measured 55, simulation 47, both 47.*

## 1. The catalog claim under test

> Only ~0.3% of neuromorphic/in-memory literature targets combinatorial optimisation. Memristive crossbars and spiking neurons naturally have Ising-like stochastic settling, and mapping NP-hard problems onto them could reach ~1000x GPU energy efficiency.

### Verdicts (computed from the evidence below)

| Claim | Verdict | Evidence |
|---|---|---|
| Only ~0.3% of neuromorphic/in-memory work targets combinatorial optimisation | **CONFIRMED** | Journal-wide: memristor x combinatorial/Ising = 103 vs. memristor x neural network = 7028 (ratio 1.5%), and 0.30% of all 34474 memristor papers. Spiking/neuromorphic x combinatorial = 331. The 0.3% figure was arXiv-specific; the order of magnitude holds. |
| The space is a void (no one is doing this) | **OVERSTATED** | 62 papers on memristive Hopfield optimisation and 244 on volatile/diffusive memristors for stochastic computing exist, alongside prior art such as memristor Hopfield Max-Cut with intrinsic noise (Nature Electronics 2020). The corpus holds 78 memristive-substrate papers, 51.3% with measured hardware. Thin, not empty. |
| ~1000x GPU energy efficiency is achievable | **NOT ESTABLISHED** | 9 abstracts state a numeric speed or energy advantage (median speed-up 50.0x, median energy advantage -), but only 22.2% name a GPU baseline and 0.0% report time-to-solution or success probability. Median problem size: measured 120.0 vs. simulation-only 1214.0. This is a hypothesis to test (B-H1), not a finding. |

## 2. Measured evidence

### 2.1 Journal-wide volume probes (Semantic Scholar bulk-search totals)

| Probe | Papers | Query |
|---|---:|---|
| `memristor_all` | 34474 | `(memristor | memristive | RRAM | ReRAM)` |
| `memristor_x_neural_network` | 7028 | `(memristor | memristive | RRAM) + ("neural network" | "deep learning")` |
| `memristor_x_combinatorial` | 103 | `(memristor | memristive | RRAM) + ("combinatorial optimization" | Ising | "max-cut" | "maxcut" | QUBO | "traveling salesman" | "travelling salesman")` |
| `memristor_x_hopfield_opt` | 62 | `(memristor | memristive) + Hopfield + (optimization | "max-cut" | annealing)` |
| `spiking_x_combinatorial` | 331 | `(spiking | neuromorphic) + ("combinatorial optimization" | Ising | "constraint satisfaction" | QUBO | "max-cut")` |
| `pcm_x_ising` | 270 | `("phase-change memory" | "phase change memory") + (Ising | annealing | "combinatorial optimization")` |
| `ising_machine_all` | 1222 | `("Ising machine" | "Ising machines")` |
| `pbit_all` | 986 | `("p-bit" | "p-bits" | "probabilistic bit" | "probabilistic computing")` |
| `volatile_memristor_x_stochastic` | 244 | `("diffusive memristor" | "threshold switching" | "volatile memristor") + (stochastic | annealing | "random number" | Ising)` |
| `imc_x_adc_overhead` | 474 | `("in-memory computing" | "compute-in-memory") + (ADC) + (overhead | energy)` |

### 2.2 Quantitative claims extracted from abstracts

| Substrate | papers |  | Problem class | papers |
|---|---:|---|---|---:|
| oscillator | 82 |  | maxcut | 22 |
| memristor_rram | 73 |  | spin_glass_sk | 10 |
| spiking_neuromorphic | 43 |  | sudoku_csp | 9 |
| optical_cim | 35 |  | sat | 6 |
| spintronic_pbit | 33 |  | graph_coloring | 6 |
| digital_cmos_fpga | 15 |  | tsp | 4 |
| volatile_diffusive | 8 |  | factorization | 4 |
| phase_change | 5 |  | scheduling | 4 |
| ferroelectric | 2 |  | qubo_general | 3 |
|  |  |  | power_grid | 1 |
|  |  |  | portfolio | 1 |
|  |  |  | protein_folding | 1 |

| Evidence type | papers with size | median problem size | max problem size |
|---|---:|---:|---:|
| measured | 15 | 120.0 | 100000.0 |
| simulation | 6 | 1214.0 | 5000.0 |
| both | 7 | 800.0 | 1000000.0 |

- Memristive subset (78 papers): measured hardware 51.3%. Median size, measured: 100.0 vs. simulation: -. Device noise used as a resource in 14.1%, ADC discussed in 0.0%.
- Time-to-solution or success probability reported in 3.0% of all abstracts.

Publication years in corpus: 2015: 3, 2016: 10, 2017: 5, 2018: 4, 2019: 13, 2020: 7, 2021: 8, 2022: 10, 2023: 11, 2024: 8, 2025: 4, 2026: 96, 2027: 1

## 3. Prior art the catalog must account for

- Memristor Hopfield networks that use intrinsic device noise for Max-Cut annealing (Cai et al., Nature Electronics 2020).
- Stochastic magnetic tunnel junction p-bits for integer factorisation and sampling (Borders et al., Nature 2019), and later p-computer FPGA/sMTJ hybrids.
- Oscillator-based Ising machines (Wang & Roychowdhury), CMOS and digital annealers, coherent Ising machines, and simulated bifurcation (Goto et al., 2019).
- Transiently chaotic and volatile (diffusive) memristor neurons used as stochastic annealing elements.

## 4. Contradictions: claims vs. physical measurement

### Binary spins remove the ADC tax, but only if the loop stays analog

Analog DNN accelerators lose most of their advantage to multi-bit ADCs. Ising/Hopfield spins are binary, so readout can be a 1-bit comparator. That structural advantage is real, but any design that digitises the local field every iteration gives it back. Counts of 'ADC' mentions in the memristive subset (Section 2) show how often this is even discussed.

### Device noise is a feature for annealing but a bug for the Hamiltonian

Read noise can drive annealing, but conductance variation and drift corrupt the stored coupling matrix J. The hardware then anneals a *different* problem. Papers seldom report Hamiltonian fidelity (does the hardware's ground state match the intended one?).

### '1000x' needs a fair baseline

Claimed advantages are typically against CPU simulated annealing or generic solvers on small instances. Against GPU parallel tempering or simulated bifurcation at N >= 1,000 on time-to-solution (TTS99) and energy-to-solution, published hardware advantages shrink substantially. The extracted baseline and size statistics in Section 2 quantify this.

### Problem size of hardware demos vs. simulation

Fabricated memristive Ising demos are typically tens to a few hundred spins, while simulation papers claim thousands to millions. The measured-vs-simulation size gap is reported in Section 2.

## 5. Full-text reading (open-access PDFs, PyMuPDF)

**Self-directed channel memristor for high temperature operation** (2016, 132 citations, full-text evidence type: both)

> Ge-S-Ag) to a desired stoichiometry [16], or by photodoping and/or thermally annealing the Ag or Cu metal into the active amorphous material matrix [9, 10, 13,16, 21-23].

> Boise, ID 83725 email: kriscampbell@boisestate.edu M 2 The SDC device, Fig. 1, uses a Ge-rich chalcogenide glass, Ge2Se3, and no photodoping or thermal annealing.

> No photodoping or thermal annealing is required, saving time, money, and handling risks. 3.

*Stated limitation:* "However, in the CBRAM device a Cu or Ag metal layer in contact with the chalcogenide layer is the source of Cu or Ag metal ions generated by an applied potential across the device."

**Conduction Channel Formation and Dissolution Due to Oxygen Thermophoresis/Diffusion in Hafnium Oxide Memristors.** (2016, 121 citations, full-text evidence type: both)

> In order to map the relative oxygen concentration across the cell, we calculated the logarithmic ratio of images obtained at a pre-O K-edge energy (522 eV) and at a post-O K-edge energy (570 eV) (Figure 2f).

> The flat curve (‘CC’) is the current compliance of the measurement setup. (b) X-ray transmission intensity map of the same crosspoint cell under study at an energy of 570 eV.

> STXM maps of the annealed cell (Figures 3a-3b) obtained using identical mapping parameters as those in Figure 2b-2c do not display the dark ring with the bright center seen before.

*Stated limitation:* "This also is possibly the origin of a trade-off between retention time and switching power between the TaOx and HfOx.32 In conclusion, using STXM to examine operating HfOx memristor cells, we directly observed conduction channel formation after electroforming and switching by localized radial oxygen migration, and successfully modeled the phenomenon by the competition between thermophoresis and Fick diffusion."

**Autonomous Probabilistic Coprocessing With Petaflips per Second** (2019, 67 citations, full-text evidence type: both)

> We note that such an autonomous architecture in the absence of any clocking arXiv:1907.09664v2 [cs.ET] 22 Aug 2020 2 circuitry that controls the updating p-bits has recently been demonstrated in small scale using 8 magnetic tunnel junction based p-bits [26].

> With this experimental demonstration of an 8 p-bit design, it is important to understand if such a system can scale effectively.

> Herein we use FPGA emulation to demonstrate the operation of a scaled version of such an autonomous computer up to 8100 (90×90) p-bits with all the necessary peripheral circuitry, including programmable synapses that are used to map different problems to the co-processor.

*Stated limitation:* "With sequential updating, the p-bit update rate, given as the number of ﬂips per second (f), is limited by the clock speed of a given implementation."

**Programmable memristive circuits for reconfigurable collective pseudomagnetic ordering, transport, and learning** (2026, 0 citations, full-text evidence type: both)

> Electrically writable pseudospins Each memristive unit encodes an electrically writable Ising-type pseudospin through its two conductance state (Fig. 2a–c), mi =      +1, GM,i = GH, −1, GM,i = GL, (1) where GM,i = 1/RM,i is the conductance of the i-th memristive element.

> Each pixel represents the fraction of 200 independently noise-perturbed initial conditions classified as annihilated. j,k, Representative evolution showing domain-wall annihilation and pinning, respectively.

> A trajectory is counted as successfully recovered only when its final configuration exactly matches the original uncorrupted target, corresponding to Q = 1.

*Stated limitation:* "Memristive devices combine writable states with nonlinear dynamics, but translating these local properties into reconfigurable collective order and symmetry-governed transport remains challenging."

**Combinatorial optimization solving by coherent Ising machines based on spiking neural networks** (2022, None citations, full-text evidence type: both)

> The problem in the complexity class NP could be formulated as an Ising problem with only polynomial overhead, and the loss functions can be mapped to the Ising model to complete the search from the initial state to the ground state, which has been implemented by several physical systems such as quantum annealing [5, 6], optical oscillators [7], nanomagnetic-net arrays [8, 9].

> Among them, oscillator-based coherent Ising machines (CIM) are widely studied due to the advantages [10] of high speed, programmability, and parallel search.

> As a hardware solver, CIM has excellent performance on small-scale combinatorial optimization problems [7, 10, 13], but on large-scale problems, an important technicality would arise in the model which is that the amplitude of the oscillators is not equal.

*Stated limitation:* "However, the eigenvalues would become complex conjugated when T 2 −4∆< 0."


## 6. Limitation and contradiction sentences from abstracts

- (2026, [doi:10.1109/LED.2026.3736465](https://doi.org/10.1109/LED.2026.3736465)) "However, probabilistic bits (p-bits) based on stochastic devices typically suffer from a limited control voltage range ( $\Delta {V}_{\text {ctrl}}\text {)}$ , leading to performance degradation and increasing hardware overhead."
- (2026, [doi:10.1002/advs.78461](https://doi.org/10.1002/advs.78461)) "However, its accuracy for edge vision tasks is critically bottlenecked by the inherent non‐linearity and asymmetry of conductance updates in analog memristive synapses."
- (2026, [doi:10.1021/acsami.6c14552](https://doi.org/10.1021/acsami.6c14552)) "However, uncontrolled oxygen-vacancy concentrations can lead to unstable charge transport and switching variability, limiting reliable device operation."
- (2026, [arXiv:2610.15346](https://arxiv.org/abs/2610.15346)) "Memristive devices combine writable states with nonlinear dynamics, but translating these local properties into reconfigurable collective order and symmetry-governed transport remains challenging."
- (2026, [doi:10.1109/TCAD.2026.3661893](https://doi.org/10.1109/TCAD.2026.3661893)) "However, discrete memristive neural networks with grid multi-structure/scroll-like attractors have not been reported."
- (2026, [doi:10.3390/electronics15194513](https://doi.org/10.3390/electronics15194513)) "However, most existing memristive HNN models suffer from limited controllability of the number of coexisting attractors, insufficient dimensional complexity of chaotic dynamics, and weak adaptability to industrial grayscale image encryption scenarios."
- (2026, [doi:10.1021/acsami.6c11473](https://doi.org/10.1021/acsami.6c11473)) "Hopfield networks offer a hardware-friendly framework for energy-efficient associative memory, yet their practical realization in memristor crossbar arrays is critically hindered by device-to-device (D2D) variability, which prevents reliable parallel programming."
- (2026, [doi:10.1021/acsami.6c11473](https://doi.org/10.1021/acsami.6c11473)) "Here, we address this bottleneck through systematic composition engineering of the Ge-Te solid electrolyte in conductive bridge random access memory (CBRAM) devices."
- (2026, [doi:10.3390/electronics15184188](https://doi.org/10.3390/electronics15184188)) "However, the mechanisms governing multistability and offset-controlled attractors in memristive Hopfield neural networks remain insufficiently understood."
- (2026, [doi:10.1002/smll.75739](https://doi.org/10.1002/smll.75739)) "However, tunneling-based FGMEM faces high operating voltage, slow programming, low on/off ratio, and a small memory window."
- (2026, [doi:10.1002/smll.75550](https://doi.org/10.1002/smll.75550)) "Memristor-based hardware security primitives have attracted attention owing to their intrinsic variability and stochastic switching dynamics; however, most prior demonstrations implement physical unclonable functions (PUFs), true random number generators (TRNGs), and cryptographic operations as functionally separated modules."
- (2026, [doi:10.1002/cpe.70946](https://doi.org/10.1002/cpe.70946)) "As a special class of memristor‐based chaotic systems, the memristive Hopfield neural network (M‐HNN) has attracted considerable attention in recent years; however, research on the synchronization of the M‐HNNs remains limited."
- (2026, [doi:10.1002/aelm.202600012](https://doi.org/10.1002/aelm.202600012)) "The use of passive RRAM arrays is hindered by sneak‐path issues, programmability challenges, and concerns regarding reliability and robustness."
- (2026, [doi:10.1088/1402-4896/ae94ba](https://doi.org/10.1088/1402-4896/ae94ba)) "However, most existing studies adopt fixed synaptic weights for modeling, neglecting the independent regulatory role of variable synapses, and lack dynamic analysis under the coupling of electromagnetic radiation (EMR), time delays and multiple types of variable synapses."

## 7. Saturated depth gaps vs. genuinely neglected opportunities

- **Saturated:** optical/coherent Ising machines and digital annealers dominate citations, and Max-Cut benchmarking on small instances is crowded.
- **Depth gap:** fair benchmarking. Few papers report time-to-solution against GPU baselines at N >= 1,000.
- **Neglected:** Hamiltonian fidelity under device variation, ADC-free continuous-time memristive loops, and volatile memristors as calibrated stochastic spins at array scale.
- **Reframe:** the advantage case is the binary readout (1-bit comparator, no ADC), not 'noise is free annealing'. Test it with programming energy included.

## 8. Falsifiable hypotheses

### B-H1
- **Hypothesis:** A continuous-time memristive Hopfield/Ising solver (nonvolatile 1T1R crossbar for J, comparator spins, tunable read-noise annealing, no ADC in the loop) reaches >=10x lower energy-to-solution than GPU parallel tempering at matched TTS99 on G-set Max-Cut instances with N >= 800.
- **Falsified if:** At N >= 800, energy-to-solution including peripheral and programming energy (amortised over the batch) is within 10x of an optimised GPU PT/SB baseline, or TTS99 diverges.

### B-H2
- **Hypothesis:** Hamiltonian fidelity, not annealing quality, limits memristive Ising accuracy. The residual energy gap correlates more strongly with conductance error in J (sigma_G/G) than with the annealing schedule.
- **Falsified if:** Under a sweep of programmed J error (sigma_G/G from 1% to 15%) and annealing schedules, the schedule explains more variance in the residual energy than J error does.

### B-H3
- **Hypothesis:** Volatile diffusive memristors used as stochastic spins (true-random, tunable bias) let a crossbar sample Boltzmann distributions with the effective sample size per joule >=10x that of digital pseudo-random p-bit emulation.
- **Falsified if:** Device-to-device and cycle-to-cycle bias drift requires per-spin calibration often enough that the calibration energy erases the advantage.

The full experimental protocol is in [`ACTIONABLE_LAB_PROTOCOLS.md`](../ACTIONABLE_LAB_PROTOCOLS.md).

## Appendix: most-cited papers in corpus

- 2002: Glassy dynamics of kinetically constrained models (-, 689 cit., [arXiv:cond-mat/0210382](https://arxiv.org/abs/cond-mat/0210382), evidence: unspecified)
- 2022: Ising machines as hardware solvers of combinatorial optimization problems (Nature Reviews Physics, 674 cit., [arXiv:2204.00276](https://arxiv.org/abs/2204.00276), evidence: unspecified)
- 2014: Network of time-multiplexed optical parametric oscillators as a coherent Ising machine (Nature Photonics, 539 cit., [arXiv:1407.2871](https://arxiv.org/abs/1407.2871), evidence: unspecified)
- 2019: Combinatorial optimization by simulating adiabatic bifurcations in nonlinear Hamiltonian systems (Science Advances, 464 cit., [doi:10.1126/sciadv.aav2372](https://doi.org/10.1126/sciadv.aav2372), evidence: both)
- 2018: Experimental investigation of performance differences between coherent Ising machines and a quantum annealer (Science Advances, 387 cit., [arXiv:1805.05217](https://arxiv.org/abs/1805.05217), evidence: measured)
- 2018: Thermal camouflage based on the phase-changing material GST (Light: Science & Applications, 384 cit., [doi:10.1038/s41377-018-0038-5](https://doi.org/10.1038/s41377-018-0038-5), evidence: measured)
- 2013: Coherent Ising machine based on degenerate optical parametric oscillators (-, 377 cit., [arXiv:1311.2696](https://arxiv.org/abs/1311.2696), evidence: simulation)
- 2021: 100,000-spin coherent Ising machine (Science Advances, 373 cit., [doi:10.1126/sciadv.abh0952](https://doi.org/10.1126/sciadv.abh0952), evidence: measured)
- 2020: Brain-inspired computing with memristors: Challenges in devices, circuits, and systems (-, 328 cit., [doi:10.1063/1.5124027](https://doi.org/10.1063/1.5124027), evidence: unspecified)
- 2014: An Optimization Spiking Neural P System for Approximately Solving Combinatorial Optimization Problems (International Journal of Neural Systems, 299 cit., [doi:10.1142/S0129065714400061](https://doi.org/10.1142/S0129065714400061), evidence: measured)
- 2022: Volatile and Nonvolatile Memristive Devices for Neuromorphic Computing (Advanced Electronic Materials, 270 cit., [doi:10.1002/aelm.202101127](https://doi.org/10.1002/aelm.202101127), evidence: simulation)
- 2013: Searching for Collective Behavior in a Large Network of Sensory Neurons (PLoS Comput. Biol., 267 cit., [arXiv:1306.3061](https://arxiv.org/abs/1306.3061), evidence: measured)
- 2021: Massively parallel probabilistic computing with sparse Ising machines (Nature Electronics, 264 cit., [arXiv:2110.02481](https://arxiv.org/abs/2110.02481), evidence: measured)
- 2015: Associative memory realized by a reconfigurable memristive Hopfield neural network (Nature Communications, 255 cit., [doi:10.1038/ncomms8522](https://doi.org/10.1038/ncomms8522), evidence: measured)
- 2009: Collective dynamics in human and monkey sensorimotor cortex: predicting single neuron spikes (Nature Neuroscience, 241 cit., [doi:10.1038/nn.2455](https://doi.org/10.1038/nn.2455), evidence: unspecified)
- 2019: OIM: Oscillator-based Ising Machines for Solving Combinatorial Optimisation Problems (International Conference on Unconventional Computation and Natural Computation, 235 cit., [arXiv:1903.07163](https://arxiv.org/abs/1903.07163), evidence: both)
- 2016: Large-scale Ising spin network based on degenerate optical parametric oscillators (Nature Photonics, 227 cit., [arXiv:1604.08288](https://arxiv.org/abs/1604.08288), evidence: simulation)
- 2015: Bifurcation-based adiabatic quantum computation with a nonlinear oscillator network (Scientific Reports, 227 cit., [arXiv:1510.02566](https://arxiv.org/abs/1510.02566), evidence: simulation)
- 2019: A poor man’s coherent Ising machine based on opto-electronic feedback systems for solving optimization problems (Nature Communications, 225 cit., [doi:10.1038/s41467-019-11484-3](https://doi.org/10.1038/s41467-019-11484-3), evidence: measured)
- 2019: Analog Coupled Oscillator Based Weighted Ising Machine (Scientific Reports, 202 cit., [arXiv:1906.06312](https://arxiv.org/abs/1906.06312), evidence: both)
- 2020: A Multi-Stable Memristor and its Application in a Neural Network (IEEE Transactions on Circuits and Systems - II - Express Briefs, 198 cit., [doi:10.1109/TCSII.2020.3000492](https://doi.org/10.1109/TCSII.2020.3000492), evidence: simulation)
- 2023: Privacy Protection of Medical Data Based on Multi-Scroll Memristive Hopfield Neural Network (IEEE Transactions on Network Science and Engineering, 181 cit., [doi:10.1109/TNSE.2022.3223930](https://doi.org/10.1109/TNSE.2022.3223930), evidence: unspecified)
- 2017: Coexisting Behaviors of Asymmetric Attractors in Hyperbolic-Type Memristor based Hopfield Neural Network (Frontiers in Computational Neuroscience, 181 cit., [doi:10.3389/fncom.2017.00081](https://doi.org/10.3389/fncom.2017.00081), evidence: simulation)
- 2021: Reconfigurable training and reservoir computing in an artificial spin-vortex ice via spin-wave fingerprinting (Nature Nanotechnology, 180 cit., [arXiv:2107.08941](https://arxiv.org/abs/2107.08941), evidence: measured)
- 2009: Qubit-oscillator dynamics in the dispersive regime: Analytical theory beyond the rotating-wave approximation (-, 170 cit., [arXiv:0907.3516](https://arxiv.org/abs/0907.3516), evidence: unspecified)

## Method notes

Volume probes are Semantic Scholar bulk-search totals (title/abstract keyword match) and include residual keyword collisions. The corpus is relevance-filtered by regex. Quantitative claims are regex-extracted from abstracts, so they are approximate and biased toward papers that state numbers in the abstract. Evidence type (measured / simulation / both) is keyword-based. All raw records are in `data/edge_raw/`.
