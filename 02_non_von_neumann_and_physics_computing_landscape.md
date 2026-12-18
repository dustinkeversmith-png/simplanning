# Domain-Native & Non-Von Neumann Computing: Macro-Landscape Dossier

*Generated 2026-11-04 by `compile_frontier_synthesis.py` from `data/raw/computing_papers.json` and arXiv volume telemetry. Sample: **70 unique preprints** across 9 sub-themes; 28 concept-pair intersections measured across the full arXiv corpus.*

## 0. Executive framing

Non-von-Neumann computing has split into (i) analog in-memory and photonic matrix engines that attack the data-movement cost of dense linear algebra for neural networks; (ii) physics-native solvers (Ising machines, coherent/oscillator networks, p-bits and thermodynamic or stochastic processors) that use device physics for optimisation and sampling; (iii) neuromorphic event-driven silicon; and (iv) a small revival of reversible/adiabatic logic and in-situ physical learning. The headline device results are mature. The open question is whether system-level advantages survive once peripheral circuits, conversion, calibration and programmability are counted.

## 1. Measured landscape: volume, growth and maturity

arXiv preprint counts per time window (<=2016 / 2017-2020 / 2021-2023 / 2024-2026). `Growth` is the per-year rate in 2024-26 divided by the per-year rate in 2021-23. `Accel` is that growth divided by the 2017-20 to 2021-23 growth. Maturity labels are relative to this domain's median volume (288).

| Sub-theme | Windows | Total | Growth | Accel | Sampled | Maturity (measured) |
|---|---|---:|---:|---:|---:|---|
| `neuromorphic_silicon` | 30 / 160 / 183 / 341 | 714 | 1.96x | 1.29 | 8 | Crowded & accelerating (funded wave) |
| `reversible_landauer` | 215 / 117 / 97 / 102 | 531 | 1.11x | 1.0 | 8 | Legacy field (pre-2017 peak, now reviving or dormant) |
| `ising_machines` | 14 / 56 / 121 / 256 | 447 | 2.23x | 0.77 | 8 | Crowded & accelerating (funded wave) |
| `thermodynamic_probabilistic` | 71 / 67 / 85 / 193 | 416 | 2.39x | 1.41 | 8 | Crowded & accelerating (funded wave) |
| `rram_nonidealities` | 44 / 58 / 65 / 121 | 288 | 1.96x | 1.31 | 8 | Crowded & accelerating (funded wave) |
| `physical_neural_networks` | 12 / 17 / 38 / 133 | 200 | 3.68x | 1.24 | 7 | Emerging frontier (small, accelerating) |
| `analog_in_memory` | 0 / 25 / 53 / 116 | 194 | 2.3x | 0.82 | 8 | Emerging frontier (small, accelerating) |
| `photonic_matrix_accel` | 5 / 11 / 45 / 72 | 133 | 1.68x | 0.31 | 8 | Emerging frontier (small, accelerating) |
| `on_chip_learning` | 1 / 22 / 18 / 34 | 75 | 1.99x | 1.82 | 8 | Emerging frontier (small, accelerating) |

**Sample year distribution:** 2016: 3, 2017: 1, 2018: 2, 2019: 1, 2020: 3, 2021: 8, 2022: 2, 2023: 6, 2024: 10, 2025: 4, 2026: 30

**Dominant arXiv primary categories in sample:** `cs.NE` (15), `cs.ET` (14), `cs.AR` (8), `cond-mat.mes-hall` (4), `cs.LG` (4), `physics.optics` (3), `quant-ph` (2), `physics.app-ph` (2)

**Most frequent bigrams in sampled titles and abstracts (the domain's shared vocabulary):** *neural networks* (21), *neural network* (18), *energy efficiency* (15), *spiking neural* (11), *ising machine* (8), *orders magnitude* (8), *machine learning* (8), *in-memory computing* (8), *ising machines* (7), *neuromorphic hardware* (7), *analog in-memory* (7), *on-chip learning* (6), *deep learning* (6), *physical neural* (6), *artificial intelligence* (6), *combinatorial optimization* (5), *reversible computing* (5), *networks snns* (5)

## 2. The Consensus Core: saturated, heavily funded or incremental

### Analog in-memory inference on PCM/RRAM works at chip scale.

Multi-core PCM and RRAM chips have run CNN, RNN and small transformer inference near software accuracy using hardware-aware training. The non-idealities (read noise, conductance drift, IR drop, stuck devices) and their mitigations (noise injection, drift compensation, redundancy) are well characterised.

*Data check: **MIXED***. `analog_in_memory`: 194 preprints, growth 2.3x (Emerging frontier (small, accelerating)); `rram_nonidealities`: 288 preprints, growth 1.96x (Crowded & accelerating (funded wave))

### Photonic matrix-vector multiplication is demonstrated and commercialised.

MZI meshes, microring weight banks and diffractive layers perform MVMs at high throughput. New work mostly varies the architecture. Effective precision of about 4-8 bits is the accepted operating point.

*Data check: **CHALLENGED***. `photonic_matrix_accel`: 133 preprints, growth 1.68x (Emerging frontier (small, accelerating))

> **Analyst reading of the data check:** Volume is below the domain median, but growth is a modest 1.68x, the lowest of the accelerator sub-themes. Commercialisation has shifted photonic MVM work toward interconnect, and the research frontier has moved to nonlinearity and in-situ training.

### Neuromorphic chips deliver large energy gains on sparse, event-driven workloads.

Loihi-class, SpiNNaker2 and commercial edge SNN chips show 10-1000x energy advantages on sparse temporal tasks. The advantage disappears on dense workloads. That workload dependence is now itself consensus.

*Data check: **SUPPORTED***. `neuromorphic_silicon`: 714 preprints, growth 1.96x (Crowded & accelerating (funded wave))

### Ising machines can find good MaxCut/QUBO solutions quickly.

Coherent Ising machines, simulated-bifurcation hardware, digital annealers and oscillator networks are benchmarked mainly on MaxCut, SK and planted-solution instances.

*Data check: **SUPPORTED***. `ising_machines`: 447 preprints, growth 2.23x (Crowded & accelerating (funded wave))

## 3. The Uncharted Frontier

Each gap is tested against measured concept-pair intersections across all of arXiv. `obs` is the number of preprints containing both concepts. `exp` is the number expected if the concepts were independent within the domain universe, and `lift` = obs/exp. `coverage` is obs divided by the size of the smaller of the two literatures, i.e. the share of that field that ever mentions the other concept. An intersection counts as white space when obs < 15 or coverage < 1%.

### System-level energy accounting in analog IMC  - data verdict: **CHALLENGED**

ADC/DAC and peripheral circuits often take most of the energy and area of an analog IMC macro. Most papers report macro-level TOPS/W. End-to-end energy at matched accuracy, including conversion, digital non-linear ops, data movement and recalibration, is rarely published, so advantage claims cannot be compared.

*Why it stays unaddressed:* Full-system numbers usually shrink the headline gain from about 100x to below 10x, which makes for a weaker paper.

| Intersection | obs | exp | lift | coverage | white space? |
|---|---:|---:|---:|---:|:---:|
| `in_memory` x `transformer_llm` | 1072 | 3677.61 | 0.29 | 27.8% | no |
| `memristive` x `transformer_llm` | 77 | 1603.82 | 0.05 | 4.6% | no |

> **Analyst reading of the data check:** The IMC x transformer intersection is large (about 1,000 preprints, roughly 28% coverage), so attention is plentiful. What the corpus lacks is *full-system energy reporting*, which keyword counts cannot see. The limitation sentences (e.g., ADC resolution selection 'remains challenging', 2611.01707) back the depth-gap reading. Note that `transformer` also matches power-electronics transformers and inflates this count.

### Analog hardware for attention / dynamic-weight workloads  - data verdict: **CHALLENGED**

Transformer attention multiplies two activation-dependent matrices (QK^T, AV), so they would have to be rewritten for every token. Analog crossbars are built for static weights and NVM write energy and endurance (10^6-10^9 cycles) rule out per-token writes. The dominant AI workload is therefore structurally misaligned with the dominant analog substrate, and only a thin literature tackles it head-on (e.g., gain-cell or capacitive dynamic arrays).

*Why it stays unaddressed:* Easier wins come from mapping the static projection and MLP weights and leaving attention digital.

| Intersection | obs | exp | lift | coverage | white space? |
|---|---:|---:|---:|---:|:---:|
| `in_memory` x `transformer_llm` | 1072 | 3677.61 | 0.29 | 27.8% | no |
| `photonic_nn` x `transformer_llm` | 107 | 1055.52 | 0.1 | 9.7% | no |
| `memristive` x `transformer_llm` | 77 | 1603.82 | 0.05 | 4.6% | no |

> **Analyst reading of the data check:** Memristive x transformer coverage is only 4.6% and photonic x transformer 9.7%, against 28% for generic IMC. Device-level (NVM, photonic) work on attention is far thinner than architecture-level work, so the gap holds at the device layer.

### Fair scaling benchmarks for Ising and probabilistic hardware  - data verdict: **CHALLENGED**

Speed-ups are usually measured against weak baselines (unoptimised SA, generic solvers) on small instances. Time-to-target scaling against GPU-parallel tempering or tuned heuristics, on real constrained industrial problems with embedding overhead included, is rare. Whether there is any asymptotic advantage is still an open question.

*Why it stays unaddressed:* Strong baselines erase most published speed-ups, and constrained problems need penalty terms that degrade solution quality.

| Intersection | obs | exp | lift | coverage | white space? |
|---|---:|---:|---:|---:|:---:|
| `ising` x `combinatorial_opt` | 183 | 6.7 | 27.3 | 40.9% | no |
| `probabilistic` x `combinatorial_opt` | 31 | 5.95 | 5.21 | 7.8% | no |
| `ising` x `transformer_llm` | 29 | 426.98 | 0.07 | 6.5% | no |

> **Analyst reading of the data check:** Ising machines are dense on combinatorial optimisation (41% coverage), so the problem is benchmark *quality*, not attention. The data-discovered white space (Section 3.1) points somewhere more interesting: neuromorphic, in-memory and memristive substrates almost never target combinatorial optimisation (0.3-0.5% coverage), even though they share the physics that makes Ising machines work.

### Thermodynamic computing beyond toy demonstrations  - data verdict: **MIXED**

Stochastic processing units and p-bit arrays have shown Gaussian sampling, matrix inversion and small Boltzmann-machine training. Nobody has yet reported energy per *effective independent sample* against GPUs on a practically important sampling workload, nor quantified the mixing-time cost.

*Why it stays unaddressed:* The field is young and hardware-limited, and commercial teams publish selectively.

| Intersection | obs | exp | lift | coverage | white space? |
|---|---:|---:|---:|---:|:---:|
| `neuromorphic` x `probabilistic` | 20 | 5.48 | 3.65 | 5.0% | no |
| `memristive` x `probabilistic` | 6 | 2.47 | 2.42 | 1.5% | yes |
| `in_memory` x `probabilistic` | 6 | 5.67 | 1.06 | 1.5% | yes |

### In-situ physical learning  - data verdict: **CHALLENGED**

Local learning rules (equilibrium propagation, coupled learning, Hebbian/three-factor) can in principle train physical networks without a digital twin. Experiments stop at resistor networks and small optical systems, and no hardware has shown competitive accuracy on a non-trivial benchmark under realistic device variation.

*Why it stays unaddressed:* Device update non-linearity and asymmetry, plus the lack of fabrication access for theory groups.

| Intersection | obs | exp | lift | coverage | white space? |
|---|---:|---:|---:|---:|:---:|
| `memristive` x `neuromorphic` | 515 | 23.16 | 22.24 | 30.7% | no |

> **Analyst reading of the data check:** Memristive x neuromorphic is a large intersection (515), but it is dominated by inference and STDP device demos. The 'physical_neural_networks' sub-theme is the fastest-accelerating in the domain (3.68x), and the 2025 sampled work names the open question explicitly: universality of physical networks 'hinders further progress' (2509.05420). Depth gap, rapidly drawing entrants.

### 3.1 Data-discovered white space (lowest-coverage concept intersections)

These pairs were not hand-picked. They are the concept combinations with the lowest coverage, among concepts with at least 30 preprints each: two established literatures that almost never meet.

| Intersection | obs | smaller field size | coverage | lift |
|---|---:|---:|---:|---:|
| `neuromorphic` x `combinatorial_opt` | 12 | 3715 | 0.32% | 0.22 |
| `in_memory` x `combinatorial_opt` | 13 | 3850 | 0.34% | 0.23 |
| `photonic_nn` x `probabilistic` | 2 | 397 | 0.50% | 1.23 |
| `memristive` x `combinatorial_opt` | 9 | 1679 | 0.54% | 0.36 |
| `photonic_nn` x `combinatorial_opt` | 8 | 1105 | 0.72% | 0.48 |
| `ising` x `photonic_nn` | 5 | 447 | 1.12% | 2.73 |
| `photonic_nn` x `memristive` | 14 | 1105 | 1.27% | 2.03 |
| `memristive` x `probabilistic` | 6 | 397 | 1.51% | 2.42 |

### 3.2 Verbatim limitation signals from the literature

Sentences from sampled abstracts that contain open-problem, bottleneck or limitation language (the most recent first, at most two per sub-theme):

- (2026, `photonic_matrix_accel`, [2604.12278](https://arxiv.org/abs/2604.12278)) "LightMat-HP adopts block floating-point (BFP) arithmetic to reduce computational complexity while enabling flexible precision-performance tradeoffs."
- (2026, `thermodynamic_probabilistic`, [2606.25313](https://arxiv.org/abs/2606.25313)) "Below it, residual energy still decays as a power law but with a reduced exponent, turning parallelism into a quantifiable throughput-accuracy tradeoff."
- (2026, `thermodynamic_probabilistic`, [2606.25313](https://arxiv.org/abs/2606.25313)) "A theoretical cluster mean-field model reproduces the same behavior, showing that this tradeoff is a universal property of partitioned stochastic dynamics."
- (2026, `photonic_matrix_accel`, [2610.10404](https://arxiv.org/abs/2610.10404)) "However, inverse-designed devices have been limited by costly and time-consuming fabrication iterations, simulation-reality gaps, and the fixed nature of etched devices."
- (2026, `reversible_landauer`, [2610.24435](https://arxiv.org/abs/2610.24435)) "Under limited memory and in finite time, however, choosing reversible cleanup over erasure requires additional dissipative operations, creating a semi-reversible energy--memory--time tradeoff."
- (2026, `reversible_landauer`, [2610.24435](https://arxiv.org/abs/2610.24435)) "We formulate this tradeoff at a fixed operating point of an externally clocked thermally coupled computer, where reversible checkpoint moves and local irreversible erasures have specified effective prices $ε_R$ and $ε_I$."
- (2026, `ising_machines`, [2610.35245](https://arxiv.org/abs/2610.35245)) "Here, we show that this bottleneck can be overcome by SiC substrates."
- (2026, `rram_nonidealities`, [2610.39688](https://arxiv.org/abs/2610.39688)) "Hardware-accelerated spiking neural networks (SNNs) implemented on memristive crossbar arrays offer significant gains in energy efficiency, while device variability and analog noise are sometimes assumed to hinder information extraction."
- (2026, `rram_nonidealities`, [2610.39688](https://arxiv.org/abs/2610.39688)) "However, whether these hardware effects improve, preserve, or degrade privacy after deployment remains largely unexplored."
- (2026, `analog_in_memory`, [2611.01707](https://arxiv.org/abs/2611.01707)) "Mixed ADC resolution allows IMC modules to choose between high- and low-resolution ADC modes with different energy costs, offering a compelling accuracy-energy trade-off."
- (2026, `analog_in_memory`, [2611.01707](https://arxiv.org/abs/2611.01707)) "However, selecting ADC resolutions across IMC units while respecting hardware granularity constraints remains challenging."
- (2025, `physical_neural_networks`, [2509.05420](https://arxiv.org/abs/2509.05420)) "While their computational capabilities were long limited by the linearity of optical materials, nonlinear computations have recently been demonstrated through modified input encoding."
- (2025, `physical_neural_networks`, [2509.05420](https://arxiv.org/abs/2509.05420)) "Despite this breakthrough, our inability to determine if physical neural networks can learn arbitrary relationships between data -- a key requirement for deep learning known as universality -- hinders further progress."
- (2021, `neuromorphic_silicon`, [2109.12308](https://arxiv.org/abs/2109.12308)) "Developing intelligent neuromorphic solutions remains a challenging endeavour."
- (2020, `on_chip_learning`, [2010.04351](https://arxiv.org/abs/2010.04351)) "Long training time hinders the potential of the deep, large-scale Spiking Neural Network (SNN) with the on-chip learning capability to be realized on the embedded systems hardware."

### 3.3 Full-text probes (PyMuPDF parse of the newest sampled preprints)

**Continuous Kinetic Model of Counterion-Mediated Redox Switching in 14-Bit Molecular Memristors for Analog In-Memory Computing** ([2611.02520](https://arxiv.org/abs/2611.02520)), 10 limitation sentences extracted, e.g.:

> However, integrating these nanoscale kinetics into macroscale circuit simulators has remained bottlenecked by derivative discontinuities and solver convergence failures.

> Conventional digital architectures execute these operations with high latency and energy overhead due to the von Neumann bottleneck, where repeated data transfers between memory hierarchies and processing cores substantially throttle throughput [4, 5].

> Despite the architectural promise of such crossbar arrays, widespread adoption remains bottlenecked by a “Hardware Wall” rooted in the physical limitations of conventional NVM devices.

> Re-examining classical continuous state assumptions of memristive systems [13–15], Goswami and coworkers [16–19] demonstrated that charge disproportionation in baseline [RuIIL2](BF4)2 bis-azo-aromatic complexes (with mobile BF− 4 counterions, r = 2.18 Å) resolves this bottleneck alongside related molecular computing architectures [20].

**HyVox: Rethinking Low-Power Voice Intelligence towards Neuromorphic-von Neumann Edge Computing** ([2611.03735](https://arxiv.org/abs/2611.03735)), 9 limitation sentences extracted, e.g.:

> Two questions remain open: how to learn a speaker embedding that generalizes to unseen speakers within this fixed hardware budget, and how to design a system that combines the low-energy inference of a neuromorphic chip with the general-purpose compute that open-set recognition requires.

> Each of these steps removes speaker information that training must recover. • The gap between the trained network and the chip.

> HTA mitigates this bottleneck with two projected skip connections.

> Fixed timescales also force a trade-off between the two metrics.


## 4. Inter-Domain Cross-Pollination

| Bridge | Direction | arXiv volume (windows) | Total | Status | Recent growth |
|---|---|---|---:|---|---:|
| `ising_inverse_photonic_design` | computing -> climate | 2 / 3 / 1 / 4 | 10 | Virgin (<=10 preprints) | 4.21x |
| `prob_hw_lattice_sampling` | computing -> security | 1 / 1 / 4 / 9 | 15 | Nascent (11-60) | 2.37x |
| `memristor_side_channel_puf` | computing -> security | 0 / 3 / 6 / 6 | 15 | Nascent (11-60) | 1.05x |
| `prob_hw_for_molecular_sampling` | computing -> climate | 4 / 1 / 6 / 10 | 21 | Nascent (11-60) | 1.75x |
| `neuromorphic_power_trace_monitor` | computing -> security | 0 / 2 / 8 / 17 | 27 | Nascent (11-60) | 2.24x |
| `analog_mpc` | computing -> physical_ai | 6 / 20 / 46 / 69 | 141 | Developing (61-250) | 1.58x |
| `imc_for_pqc` | computing -> security | 16 / 7 / 34 / 91 | 148 | Developing (61-250) | 2.82x |
| `neuromorphic_event_robotics` | computing -> physical_ai | 2 / 22 / 39 / 107 | 170 | Developing (61-250) | 2.89x |
| `thermodynamic_hw_for_physics_sim` | computing -> physical_ai | 20 / 27 / 57 / 112 | 216 | Developing (61-250) | 2.07x |
| `rc_for_compute_thermal` | climate -> computing | 107 / 33 / 42 / 58 | 240 | Developing (61-250) | 1.45x |

- **`ising_inverse_photonic_design`** (Virgin (<=10 preprints)): Multilayer and metasurface emitters for the 8-13 um window are discrete combinatorial design problems (material choice and thickness per layer) and map naturally to QUBO. A cheap test bed for Ising hardware on a problem with real value.
- **`prob_hw_lattice_sampling`** (Nascent (11-60)): Lattice schemes need uniform, binomial or discrete-Gaussian sampling (Falcon/FN-DSA especially), and that sampling is a leading leakage source. Physical entropy devices could sample natively with less algorithmic leakage.
- **`memristor_side_channel_puf`** (Nascent (11-60)): Device stochasticity that ruins analog accuracy makes good PUF entropy. The same physics leaks weights through power, which matters for in-memory AI at the edge.
- **`prob_hw_for_molecular_sampling`** (Nascent (11-60)): Catalyst discovery for C-F cleavage is bottlenecked by sampling rare, high-barrier configurations (fluoride-bound intermediates, solvent shells at supercritical density). Physics-native samplers cut the cost per configuration sample. The bridge is real only if CMP-2 holds.
- **`neuromorphic_power_trace_monitor`** (Nascent (11-60)): The inverse of DL side-channel attacks: run the learned classifier on-die as a micro-watt defender that watches the same traces an attacker would.
- **`analog_mpc`** (Developing (61-250)): MPC solves a small QP every control cycle. Analog/in-memory or Ising-style solvers can do this in microseconds with fixed latency, which is exactly the determinism that PAI-3 needs.
- **`imc_for_pqc`** (Developing (61-250)): NTT-based polynomial multiplication dominates ML-KEM/ML-DSA cost. In-memory and photonic NTT engines are proposed, but analog leakage turns into a new side channel, so the bridge cuts both ways.
- **`neuromorphic_event_robotics`** (Developing (61-250)): Calibration bridge: event-camera + neuromorphic is the expected strong overlap and anchors the scale for the other bridges.
- **`thermodynamic_hw_for_physics_sim`** (Developing (61-250)): Langevin-type stochastic hardware integrates SDEs natively, a candidate accelerator for stochastic physics simulators and diffusion-policy sampling.
- **`rc_for_compute_thermal`** (Developing (61-250)): Edge compute in outdoor enclosures (telecom, roadside units, solar-powered sensors) can reject heat to the sky. At 60-90 C broadband emitters beat 8-13 um-selective ones, so this is a separate design target from building cooling.

## 5. Breakout Research Vectors (falsifiable)

### CMP-1 - Does an analog in-memory accelerator beat a same-node digital accelerator by at least 10x in *system* energy at iso-accuracy on transformer inference?

- **Hypothesis:** Yes, but only with three conditions: static projection and MLP weights in analog, attention in digital, and ADC precision of 6 bits or less, recovered with hardware-aware training and per-column calibration.
- **Kill criterion (falsifier):** If a full energy breakdown (MVM + ADC/DAC + digital ops + SRAM/DRAM traffic + recalibration amortised) at <1% accuracy loss shows less than 3x advantage over a same-node INT8 systolic array, the analog-for-LLM thesis fails at that node.
- **Why it is high-leverage:** Settles where analog IMC belongs in the AI datacenter and edge roadmap.
- **Feasibility / impact (analyst, 1-5):** 4 / 5; horizon 1-3 yr; priority score 20.0 (base 20 + white-space bonus 0.0)

### CMP-2 - Can p-bit or thermodynamic hardware deliver 100x lower energy per *effective* independent sample than a GPU on a practically relevant sampling task?

- **Hypothesis:** For sparse Boltzmann-type distributions (molecular configuration ensembles, lattice/discrete Gaussian sampling, Bayesian posteriors), parallel asynchronous stochastic devices mix fast enough that their per-flip energy advantage (fJ against pJ) survives correction for autocorrelation.
- **Kill criterion (falsifier):** If integrated-autocorrelation-corrected energy per effective sample is within 10x of GPU parallel tempering at matched KL/total-variation, or the advantage shrinks as N grows, the hypothesis is rejected.
- **Why it is high-leverage:** Would open a new computing class for sampling-heavy science (chemistry, materials, cryptographic sampling, probabilistic AI).
- **Feasibility / impact (analyst, 1-5):** 3 / 5; horizon 3-7 yr; priority score 15.67 (base 15 + white-space bonus 0.67)
- **Bridges leveraged:** `prob_hw_for_molecular_sampling` (21 preprints, Nascent (11-60)), `prob_hw_lattice_sampling` (15 preprints, Nascent (11-60)), `thermodynamic_hw_for_physics_sim` (216 preprints, Developing (61-250))

### CMP-3 - Can an analog network trained entirely in situ with a local rule reach within 2 points of backprop accuracy on CIFAR-10 while tolerating >=10% device variation?

- **Hypothesis:** Equilibrium-propagation-style contrastive rules absorb device variation into the learned parameters, so variation becomes harmless when it would be fatal for weights transferred from a digital model.
- **Kill criterion (falsifier):** If accuracy loss grows faster with device variation under in-situ training than under hardware-aware transfer training, or stays more than 5 points from backprop, the hypothesis is rejected.
- **Why it is high-leverage:** Removes the digital-twin bottleneck and enables self-calibrating, ageing-tolerant physical learning machines.
- **Feasibility / impact (analyst, 1-5):** 2 / 4; horizon 3-7 yr; priority score 8.0 (base 8 + white-space bonus 0.0)

## Appendix A. Sampled corpus by sub-theme

**`thermodynamic_probabilistic`**

- 2026: Programmable Probabilistic Computer with 1,000,000 p-bits ([2606.25313](https://arxiv.org/abs/2606.25313), `cs.DC`)
- 2026: Local Leakage Resilience of Shamir Secret Sharing: Below Half Threshold Rate ([2610.17711](https://arxiv.org/abs/2610.17711), `cs.CR`)
- 2026: High Precision Multiplicative-Error Approximation of $\#$SAC$^1$ Functions in Logspace Uniform AC$^1$ ([2610.25623](https://arxiv.org/abs/2610.25623), `cs.CC`)
- 2026: First hardware demonstration of a continuous-state probabilistic computer with programmable energy-defined sampling ([2610.31339](https://arxiv.org/abs/2610.31339), `cs.NE`)
- 2025: A Novel P-bit-based Probabilistic Computing Approach for Solving the 3-D Protein Folding Problem ([2502.20050](https://arxiv.org/abs/2502.20050), `physics.app-ph`)
- 2025: Polymer-based probabilistic bits for thermodynamic computing ([2509.21372](https://arxiv.org/abs/2509.21372), `cond-mat.soft`)
- 2023: A full-stack view of probabilistic computing with p-bits: devices, architectures and algorithms ([2302.06457](https://arxiv.org/abs/2302.06457), `cs.ET`)
- 2021: Probabilistic computing with p-bits ([2108.09836](https://arxiv.org/abs/2108.09836), `cs.ET`)

**`ising_machines`**

- 2026: High-Q, high-power spin Hall nano-oscillators with thick NiFe layers enabled by SiC substrates ([2610.35245](https://arxiv.org/abs/2610.35245), `cond-mat.mes-hall`)
- 2026: p-DCIM: A 28nm Probabilistic SRAM DCIM based Ising Machine for Near-Memory Context Selection in LLM-RAG Pipeline ([2610.37033](https://arxiv.org/abs/2610.37033), `cs.AR`)
- 2026: Dynamic Powergrid Optimization with FPGA-based Neuromorphic Higher-order Ising Machines ([2610.40522](https://arxiv.org/abs/2610.40522), `cs.NE`)
- 2023: Evaluating spintronics-compatible implementations of Ising machines ([2304.04177](https://arxiv.org/abs/2304.04177), `cond-mat.other`)
- 2023: Self-contained relaxation-based dynamical Ising machines ([2305.06414](https://arxiv.org/abs/2305.06414), `cs.ET`)
- 2023: Training an Ising Machine with Equilibrium Propagation ([2305.18321](https://arxiv.org/abs/2305.18321), `cs.NE`)
- 2023: Global biasing using a Hardware-based artificial Zeeman term in Spinwave Ising Machines ([2308.07718](https://arxiv.org/abs/2308.07718), `cond-mat.mes-hall`)
- 2017: Oscillator-based Ising Machine ([1709.08102](https://arxiv.org/abs/1709.08102), `cs.ET`)

**`photonic_matrix_accel`**

- 2026: LightMat-HP: A Photonic-Electronic System for Accelerating General Matrix Multiplication With Configurable Precision ([2604.12278](https://arxiv.org/abs/2604.12278), `cs.ET`)
- 2026: Hardware Trojan Threats to Multi-Chiplet Photonic Neural Network Accelerators ([2609.06796](https://arxiv.org/abs/2609.06796), `cs.AR`)
- 2026: Lithography-free in situ photonic inverse design ([2610.10404](https://arxiv.org/abs/2610.10404), `physics.optics`)
- 2026: Green Light: Carbon-Aware Design of Photonic Transformer Accelerators at the Edge ([2610.27376](https://arxiv.org/abs/2610.27376), `cs.AR`)
- 2024: Inverse-designed Photonic Computing Core for Parallel Matrix-vector Multiplication ([2402.13447](https://arxiv.org/abs/2402.13447), `physics.optics`)
- 2022: PhotoFourier: A Photonic Joint Transform Correlator-Based Neural Network Accelerator ([2211.05276](https://arxiv.org/abs/2211.05276), `cs.AR`)
- 2021: CrossLight: A Cross-Layer Optimized Silicon Photonic Neural Network Accelerator ([2102.06960](https://arxiv.org/abs/2102.06960), `cs.LG`)
- 2018: PCNNA: A Photonic Convolutional Neural Network Accelerator ([1807.08792](https://arxiv.org/abs/1807.08792), `cs.ET`)

**`analog_in_memory`**

- 2026: Local learning with imperfect analog synapses ([2610.27910](https://arxiv.org/abs/2610.27910), `cs.ET`)
- 2026: SMART-AIMC: Sensitivity-Aware Mixed ADC Resolution with Fine-Grained Tunability for Analog In-Memory Computing ([2611.01707](https://arxiv.org/abs/2611.01707), `cs.AR`)
- 2026: Continuous Kinetic Model of Counterion-Mediated Redox Switching in 14-Bit Molecular Memristors for Analog In-Memory Computing ([2611.02520](https://arxiv.org/abs/2611.02520), `cs.AR`)
- 2024: Analog In-Memory Computing with Uncertainty Quantification for Efficient Edge-based Medical Imaging Segmentation ([2403.08796](https://arxiv.org/abs/2403.08796), `eess.IV`)
- 2024: Analog or Digital In-memory Computing? Benchmarking through Quantitative Modeling ([2405.14978](https://arxiv.org/abs/2405.14978), `eess.SP`)
- 2024: Kernel Approximation using Analog In-Memory Computing ([2411.03375](https://arxiv.org/abs/2411.03375), `cs.LG`)
- 2023: Analog, In-memory Compute Architectures for Artificial Intelligence ([2302.06417](https://arxiv.org/abs/2302.06417), `cs.AR`)
- 2022: MRAM-based Analog Sigmoid Function for In-memory Computing ([2204.09918](https://arxiv.org/abs/2204.09918), `cs.ET`)

**`rram_nonidealities`**

- 2026: State-Dependent Memristor Dynamics for Device-Informed Spike-Timing-Dependent Plasticity in Spiking Neural Networks ([2611.00119](https://arxiv.org/abs/2611.00119), `cs.NE`)
- 2026: Hardware-Aware Model Inversion in Memristive Spiking Neural Networks ([2610.39688](https://arxiv.org/abs/2610.39688), `cs.CR`)
- 2021: Analog Neural Computing with Super-resolution Memristor Crossbars ([2105.04614](https://arxiv.org/abs/2105.04614), `cs.ET`)
- 2021: Nonideality-Aware Training for Accurate and Robust Low-Power Memristive Neural Networks ([2112.06887](https://arxiv.org/abs/2112.06887), `cs.ET`)
- 2016: TiO2 based Nanostructured Memristor for RRAM and Neuromorphic Applications: A Simulation Approach ([1601.06503](https://arxiv.org/abs/1601.06503), `cond-mat.mtrl-sci`)
- 2016: Investigating Reliability Aspects of Memristor based RRAM with Reference to Write Voltage and Frequency ([1602.01947](https://arxiv.org/abs/1602.01947), `cs.ET`)
- 2016: Non-ideal memristors for a non-ideal world ([1611.05072](https://arxiv.org/abs/1611.05072), `cond-mat.mes-hall`)

**`neuromorphic_silicon`**

- 2026: The More the Merrier: Running Multiple Neuromorphic Components On-Chip for Robotic Control ([2602.13747](https://arxiv.org/abs/2602.13747), `cs.RO`)
- 2026: HippocamFLEX: FPGA Prototyping of Hippocampus-Inspired Architecture for Context-Aware Sequence Prediction ([2610.40932](https://arxiv.org/abs/2610.40932), `cs.AR`)
- 2026: Input-dependent Neuromodulation Enhances Mixed-Signal Neuromorphic Hardware ([2610.41265](https://arxiv.org/abs/2610.41265), `cs.NE`)
- 2026: HyVox: Rethinking Low-Power Voice Intelligence towards Neuromorphic-von Neumann Edge Computing ([2611.03735](https://arxiv.org/abs/2611.03735), `cs.NE`)
- 2024: Solving QUBO on the Loihi 2 Neuromorphic Processor ([2408.03076](https://arxiv.org/abs/2408.03076), `cs.NE`)
- 2021: Brian2Loihi: An emulator for the neuromorphic chip Loihi using the spiking neural network simulator Brian ([2109.12308](https://arxiv.org/abs/2109.12308), `cs.NE`)
- 2020: An Astrocyte-Modulated Neuromorphic Central Pattern Generator for Hexapod Robot Locomotion on Intel's Loihi ([2006.04765](https://arxiv.org/abs/2006.04765), `cs.NE`)
- 2020: Robust trajectory generation for robotic control on the neuromorphic research chip Loihi ([2008.11642](https://arxiv.org/abs/2008.11642), `cs.NE`)

**`on_chip_learning`**

- 2026: Efficient Perception in Automotive Detection and Tracking Using Neuromorphic Computing ([2607.04921](https://arxiv.org/abs/2607.04921), `cs.CV`)
- 2026: Toward On-Chip Training of Spiking Neural Networks for Dense Event-Based Vision ([2609.32405](https://arxiv.org/abs/2609.32405), `cs.CV`)
- 2026: An FPGA-Based Spiking Neural Network for Spatiotemporal Pattern Learning and Classification ([2610.17463](https://arxiv.org/abs/2610.17463), `cs.AI`)
- 2025: NeuroCoreX: An Open-Source FPGA-Based Spiking Neural Network Emulator with On-Chip Learning ([2506.14138](https://arxiv.org/abs/2506.14138), `cs.NE`)
- 2024: The Ouroboros of Memristors: Neural Networks Facilitating Memristor Programming ([2403.06712](https://arxiv.org/abs/2403.06712), `cs.ET`)
- 2024: On-Chip Learning with Memristor-Based Neural Networks: Assessing Accuracy and Efficiency Under Device Variations, Conductance Errors, and Input Noise ([2408.14680](https://arxiv.org/abs/2408.14680), `cs.NE`)
- 2020: Connection Pruning for Deep Spiking Neural Networks with On-Chip Learning ([2010.04351](https://arxiv.org/abs/2010.04351), `cs.NE`)
- 2019: On-chip learning in a conventional silicon MOSFET based Analog Hardware Neural Network ([1907.00625](https://arxiv.org/abs/1907.00625), `cs.NE`)

**`reversible_landauer`**

- 2026: Classical Reversible Computation by Quantum Coherence ([2607.06219](https://arxiv.org/abs/2607.06219), `cond-mat.mes-hall`)
- 2026: Energy-optimal scheduling for clocked reversible computing ([2610.24435](https://arxiv.org/abs/2610.24435), `cond-mat.stat-mech`)
- 2026: The Thermodynamic Complexity of Circuits ([2610.33193](https://arxiv.org/abs/2610.33193), `cs.CC`)
- 2026: Approaching Landauer's limit in a single superconducting vortex memory bit ([2610.37753](https://arxiv.org/abs/2610.37753), `cond-mat.stat-mech`)
- 2024: Compositional Reversible Computation ([2405.20842](https://arxiv.org/abs/2405.20842), `cs.LO`)
- 2021: Quantum Foundations of Classical Reversible Computing ([2105.00065](https://arxiv.org/abs/2105.00065), `quant-ph`)
- 2021: Quantum logic as reversible computing ([2111.07431](https://arxiv.org/abs/2111.07431), `quant-ph`)
- 2018: Generalized Reversible Computing ([1806.10183](https://arxiv.org/abs/1806.10183), `cs.ET`)

**`physical_neural_networks`**

- 2026: Nonlinear Dynamical Systems as Scalable and Efficient Physical Neural Networks ([2610.40471](https://arxiv.org/abs/2610.40471), `cs.LG`)
- 2026: Optimizing Physical Neural Networks through Device Variable Selection ([2610.33522](https://arxiv.org/abs/2610.33522), `cs.ET`)
- 2026: Personalised 3D Mnemonics for Vocabulary Learning in Context ([2610.40760](https://arxiv.org/abs/2610.40760), `cs.HC`)
- 2025: Universality of physical neural networks with multivariate nonlinearity ([2509.05420](https://arxiv.org/abs/2509.05420), `physics.optics`)
- 2024: Multistable Physical Neural Networks ([2406.00082](https://arxiv.org/abs/2406.00082), `cs.NE`)
- 2024: Physical Neural Networks with Self-Learning Capabilities ([2408.05464](https://arxiv.org/abs/2408.05464), `physics.app-ph`)
- 2021: Deep physical neural networks enabled by a backpropagation algorithm for arbitrary physical systems ([2104.13386](https://arxiv.org/abs/2104.13386), `cs.LG`)

## Appendix B. Method

1. Sampling: 9 sub-theme queries x (5 most relevant + 3 most recent) via the arXiv API, deduplicated.
2. Volume telemetry: arXiv `totalResults` per query x 4 time windows; concept singles, pairs and their union.
3. Coverage = observed pair count / size of the smaller literature; lift = observed / (count_a x count_b / union count).
4. Limitation mining: regex over abstracts (and the full text of the 2 newest PDFs) for open-problem language.
5. Interpretation layer: `frontier_knowledge.py`, printed next to each data check. Verdicts are mechanical.
Limitations: keyword search misses synonyms; arXiv is not the whole literature (chemistry especially); the 2024-26 window ends at the crawl date; counts measure attention, not progress.
