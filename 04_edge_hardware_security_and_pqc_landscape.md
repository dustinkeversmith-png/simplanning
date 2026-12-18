# Edge Defense & Physical Hardware Security: Macro-Landscape Dossier

*Generated 2026-11-04 by `compile_frontier_synthesis.py` from `data/raw/security_papers.json` and arXiv volume telemetry. Sample: **65 unique preprints** across 9 sub-themes; 28 concept-pair intersections measured across the full arXiv corpus.*

## 0. Executive framing

With FIPS 203 (ML-KEM), FIPS 204 (ML-DSA) and FIPS 205 (SLH-DSA) final since August 2024 and migration deadlines set (CNSA 2.0 and national roadmaps toward 2030-2035), lattice cryptography is moving onto billions of microcontrollers. Mathematical security is no longer the frontier; physical security is. Power, EM and timing side channels, fault injection (voltage/clock glitch, EM pulse, laser) and the shift to open RISC-V cores define the attack surface. A largely unexplored defence layer is on-die, micro-watt, learning-based tamper sensing.

## 1. Measured landscape: volume, growth and maturity

arXiv preprint counts per time window (<=2016 / 2017-2020 / 2021-2023 / 2024-2026). `Growth` is the per-year rate in 2024-26 divided by the per-year rate in 2021-23. `Accel` is that growth divided by the 2017-20 to 2021-23 growth. Maturity labels are relative to this domain's median volume (40).

| Sub-theme | Windows | Total | Growth | Accel | Sampled | Maturity (measured) |
|---|---|---:|---:|---:|---:|---|
| `pqc_masking` | 42 / 30 / 33 / 96 | 201 | 3.06x | 2.09 | 8 | Crowded & accelerating (funded wave) |
| `neuromorphic_anomaly` | 2 / 14 / 11 / 46 | 73 | 4.4x | 4.2 | 8 | Crowded & accelerating (funded wave) |
| `dl_side_channel_attacks` | 1 / 15 / 19 / 24 | 59 | 1.33x | 0.79 | 8 | Crowded & accelerating (funded wave) |
| `fault_countermeasures` | 5 / 7 / 18 / 17 | 47 | 0.99x | 0.29 | 8 | Consensus core (saturating) |
| `tinyml_anomaly_edge` | 0 / 2 / 7 / 31 | 40 | 4.66x | 1.0 | 8 | Crowded & accelerating (funded wave) |
| `mlkem_side_channel` | 0 / 2 / 3 / 26 | 31 | 9.12x | 4.56 | 7 | Emerging frontier (small, accelerating) |
| `riscv_fault_injection` | 2 / 2 / 7 / 20 | 31 | 3.01x | 0.64 | 8 | Emerging frontier (small, accelerating) |
| `accelerator_side_channels` | 0 / 4 / 9 / 12 | 25 | 1.4x | 0.47 | 8 | Emerging frontier (small, accelerating) |
| `mldsa_side_channel_fault` | 0 / 1 / 3 / 18 | 22 | 6.32x | 1.58 | 6 | Emerging frontier (small, accelerating) |

**Sample year distribution:** 2014: 2, 2015: 1, 2018: 1, 2020: 5, 2021: 4, 2022: 2, 2023: 5, 2024: 3, 2025: 5, 2026: 37

**Dominant arXiv primary categories in sample:** `cs.CR` (43), `cs.LG` (9), `eess.SP` (2), `cs.NE` (2), `cs.AR` (2), `hep-lat` (1), `cs.CV` (1), `hep-ph` (1)

**Most frequent bigrams in sampled titles and abstracts (the domain's shared vocabulary):** *side-channel attacks* (18), *anomaly detection* (15), *fault injection* (13), *neural network* (13), *neural networks* (11), *deep learning* (8), *injection attacks* (7), *machine learning* (7), *side-channel leakage* (7), *post-quantum cryptography* (7), *side-channel attack* (6), *side channel* (6), *internet things* (6), *spiking neural* (6), *fault attacks* (5), *power side-channel* (5), *countermeasure against* (5), *deep learning-based* (5)

## 2. The Consensus Core: saturated, heavily funded or incremental

### Unprotected ML-KEM/ML-DSA implementations leak keys through side channels.

Single-trace and few-trace attacks on the NTT, message encoding/decoding, polynomial (de)compression and Fujisaki-Okamoto re-encryption (plaintext-checking oracles) are well documented. Deep-learning-profiled attacks have broken masked Kyber implementations up to high order in lab settings.

*Data check: **MIXED***. `mlkem_side_channel`: 31 preprints, growth 9.12x (Emerging frontier (small, accelerating)); `dl_side_channel_attacks`: 59 preprints, growth 1.33x (Crowded & accelerating (funded wave)); `mldsa_side_channel_fault`: 22 preprints, growth 6.32x (Emerging frontier (small, accelerating))

### First-order masking of lattice KEMs is solved in principle; higher-order masking is understood but costly.

Arithmetic and Boolean masking with A2B/B2A conversions, masked comparison and masked sampling have been built. Overheads grow steeply with order, and masked ML-DSA (rejection sampling, hint generation) is markedly harder than ML-KEM.

*Data check: **SUPPORTED***. `pqc_masking`: 201 preprints, growth 3.06x (Crowded & accelerating (funded wave))

### Deterministic signing is fault-fragile, so hedged signing is the default.

Single faults on deterministic Dilithium/ML-DSA, loop-abort and skip faults on the nonce/challenge, are known to leak keys. FIPS 204's hedged mode and redundancy checks are the accepted mitigations.

*Data check: **MIXED***. `mldsa_side_channel_fault`: 22 preprints, growth 6.32x (Emerging frontier (small, accelerating)); `fault_countermeasures`: 47 preprints, growth 0.99x (Consensus core (saturating))

### Instruction-skip fault models and simulation-based FI evaluation are standard for MCUs.

Fault simulators, instruction duplication/triplication and control-flow integrity are standard countermeasures on Arm and RISC-V MCUs.

*Data check: **MIXED***. `riscv_fault_injection`: 31 preprints, growth 3.01x (Emerging frontier (small, accelerating)); `fault_countermeasures`: 47 preprints, growth 0.99x (Consensus core (saturating))

## 3. The Uncharted Frontier

Each gap is tested against measured concept-pair intersections across all of arXiv. `obs` is the number of preprints containing both concepts. `exp` is the number expected if the concepts were independent within the domain universe, and `lift` = obs/exp. `coverage` is obs divided by the size of the smaller of the two literatures, i.e. the share of that field that ever mentions the other concept. An intersection counts as white space when obs < 15 or coverage < 1%.

### Masking proofs vs. real micro-architectural leakage on open RISC-V cores  - data verdict: **MIXED**

Probing-model security proofs assume independent leakage, but real cores leak through register overwrites, pipeline-register transitions, memory buses and glitches. Validated leakage models for specific open cores, and masked PQC verified against them, are a thin literature. Open RISC-V RTL makes this tractable for the first time.

*Why it stays unaddressed:* Closed Arm cores made gate-level leakage modelling impossible, and the habit persisted even after RTL became open.

| Intersection | obs | exp | lift | coverage | white space? |
|---|---:|---:|---:|---:|:---:|
| `riscv` x `masking` | 6 | 2.65 | 2.26 | 7.1% | yes |
| `masking` x `formal_verification` | 4 | 5.38 | 0.74 | 4.8% | yes |
| `side_channel` x `riscv` | 43 | 47.7 | 0.9 | 5.0% | no |

### Combined side-channel + fault attacks on masked PQC  - data verdict: **MIXED**

Countermeasures are designed and evaluated against SCA or FI separately. Combined attacks, where a fault unmasks a share and the side channel then reads it, have barely been studied for ML-KEM/ML-DSA on low-cost MCUs.

*Why it stays unaddressed:* A combined evaluation setup needs both laser/EM FI and SCA labs, and the threat model is harder to formalise.

| Intersection | obs | exp | lift | coverage | white space? |
|---|---:|---:|---:|---:|:---:|
| `side_channel` x `fault_injection` | 55 | 32.12 | 1.71 | 9.5% | no |
| `lattice_pqc` x `fault_injection` | 17 | 24.87 | 0.68 | 2.9% | no |
| `fault_injection` x `masking` | 11 | 1.79 | 6.16 | 13.1% | yes |

### Micro-watt learned tamper / fault-injection sensing  - data verdict: **MIXED**

Glitch detectors are mostly analog threshold circuits (voltage monitors, delay-line sensors). Spiking or event-driven classifiers watching on-die sensor streams for adversarially shaped glitches, EM pulses or laser hits are almost unexplored. Neuromorphic and TinyML anomaly detection focuses on network intrusion, not physical-layer tamper.

*Why it stays unaddressed:* The neuromorphic and hardware-security communities do not overlap, and the sensors' own fault tolerance raises a recursion question.

| Intersection | obs | exp | lift | coverage | white space? |
|---|---:|---:|---:|---:|:---:|
| `fault_injection` x `neuromorphic` | 16 | 255.63 | 0.06 | 2.8% | no |
| `side_channel` x `neuromorphic` | 5 | 667.11 | 0.01 | 0.3% | yes |
| `fault_injection` x `anomaly_detection` | 22 | 207.53 | 0.11 | 3.8% | no |

### PQC inside deterministic control and update paths  - data verdict: **SUPPORTED**

ML-DSA verification and ML-KEM encapsulation on 32-bit MCUs take milliseconds to tens of milliseconds. How these fit inside CAN-FD/TSN deadlines, secure-boot budgets and actuator loops, and how timing countermeasures interact with real-time scheduling, has received little study.

*Why it stays unaddressed:* Cryptographers benchmark cycles per operation, real-time engineers do not run PQC, and automotive migration is still ahead.

| Intersection | obs | exp | lift | coverage | white space? |
|---|---:|---:|---:|---:|:---:|
| `lattice_pqc` x `anomaly_detection` | 12 | 419.36 | 0.03 | 1.0% | yes |
| `lattice_pqc` x `formal_verification` | 3 | 74.95 | 0.04 | 0.3% | yes |

> **Analyst reading of the data check:** The concept pairs confirm white space, but the `pqc_in_control_loops` bridge query returns 487 preprints. Its terms ('real-time', 'robot') are broad and mostly catch PQC performance-benchmarking papers. Verdict: PQC *benchmarking* on embedded targets is established, while PQC *inside a scheduled hard-real-time loop* is still thin.

### 3.1 Data-discovered white space (lowest-coverage concept intersections)

These pairs were not hand-picked. They are the concept combinations with the lowest coverage, among concepts with at least 30 preprints each: two established literatures that almost never meet.

| Intersection | obs | smaller field size | coverage | lift |
|---|---:|---:|---:|---:|
| `lattice_pqc` x `neuromorphic` | 0 | 1170 | 0.00% | 0.0 |
| `lattice_pqc` x `formal_verification` | 3 | 1170 | 0.26% | 0.04 |
| `anomaly_detection` x `formal_verification` | 5 | 1745 | 0.29% | 0.01 |
| `side_channel` x `neuromorphic` | 5 | 1511 | 0.33% | 0.01 |
| `neuromorphic` x `formal_verification` | 7 | 1745 | 0.40% | 0.01 |
| `riscv` x `anomaly_detection` | 5 | 860 | 0.58% | 0.02 |
| `neuromorphic` x `anomaly_detection` | 73 | 9764 | 0.75% | 0.02 |
| `side_channel` x `formal_verification` | 12 | 1511 | 0.79% | 0.12 |

### 3.2 Verbatim limitation signals from the literature

Sentences from sampled abstracts that contain open-problem, bottleneck or limitation language (the most recent first, at most two per sub-theme):

- (2026, `tinyml_anomaly_edge`, [2604.08581](https://arxiv.org/abs/2604.08581)) "Future work includes extending the framework to incorporate additional lightweight models and multi-device learning scenarios."
- (2026, `riscv_fault_injection`, [2608.30435](https://arxiv.org/abs/2608.30435)) "To address the fundamental trade-off between monitoring granularity and area cost, we introduce three designs at decreasing monitoring granularity: Phase-Level Track-ing (PLT), which provides cycle-accurate fault localization across individual protocol phases; Channel-Level Tracking (CLT), which coalesces per-phase monitors into channel-level supervision; and ID-Level Tracking (ILT), which achieves sub-linear area scaling by monitoring only per-ID transaction boundaries."
- (2026, `riscv_fault_injection`, [2610.07820](https://arxiv.org/abs/2610.07820)) "The results demonstrate a practical acceleration-security tradeoff for RBLWE on off-the-shelf microcontrollers and reusable architecture-aware techniques for lightweight post-quantum implementations."
- (2025, `accelerator_side_channels`, [2501.14512](https://arxiv.org/abs/2501.14512)) "In addition, for the first time, we provide side-channel analysis on edge Large Language Model (LLM) implementations on the Raspberry Pi 5, showing that EM side channel leaks interaction data, and different LLM tokens can be distinguishable from the EM traces."
- (2024, `tinyml_anomaly_edge`, [2403.05106](https://arxiv.org/abs/2403.05106)) "Whilst previous work in this area has yielded the capabilities of on-device inferencing and training, there has yet to be an investigation into optimising the management of such capabilities using machine learning approaches, such as Reinforcement Learning (RL), to improve the deployment battery life of such systems."
- (2021, `fault_countermeasures`, [2103.12436](https://arxiv.org/abs/2103.12436)) "In our future work we plan to evaluate different methods of metal fillers placement, to select an effective one and to integrate it as additional design rules into automated design flows."

### 3.3 Full-text probes (PyMuPDF parse of the newest sampled preprints)

**Anomaly Detection on Resource-Constrained Devices with Reservoir Computing** ([2611.04835](https://arxiv.org/abs/2611.04835)), 5 limitation sentences extracted, e.g.:

> By defining target detection performance and measuring computational efficiency, the benchmark supports the evaluation of trade-offs between accuracy and deployment cost.

> However, its detection performance, computational cost, and memory footprint have not been evaluated on widely used TinyML benchmarks nor demonstrated in resource-constrained deployments.

> The receiver operating characteristic curve characterizes the tradeoff between the true positive rate and false positive rate over all possible detection thresholds [33], while AUC summarizes this curve as a single scalar value.

> MDRS could therefore be trained on the device after installation and updated continuously during operation, e.g., to adapt to an individual machine or to slow changes in its normal behavior; we leave this to future work.

**Q-BWE: Quantum Chaos-Informed Speech Bandwidth Extension** ([2611.02250](https://arxiv.org/abs/2611.02250)), 8 limitation sentences extracted, e.g.:

> Contribution: For the first time, we show that joined interactions among chaotic and other nonlinear features can be modeled with a single Quantum– Chaos Discriminator (QCD) with minimum computational overhead.

> Raised Cosine mask W(f) Residual prediction ΔM Mout Conv1D = 1D convolution Layer Norm = Layer Normalization Raised Cosine Mask Mx FFN = Feed Forward network Figure 1: Overall Q-BWE architecture with FiLM conditioning and raised cosine mask and QCD. first time, we design raised-cosine mask, which is combined with residual prediction to control where the generator may modify the input.

> This may be viewed as a deterministic exploitation–exploration trade-off.

> This trade-off cautions against treating one aggregate score as channel robustness.


## 4. Inter-Domain Cross-Pollination

| Bridge | Direction | arXiv volume (windows) | Total | Status | Recent growth |
|---|---|---|---:|---|---:|
| `prob_hw_lattice_sampling` | computing -> security | 1 / 1 / 4 / 9 | 15 | Nascent (11-60) | 2.37x |
| `memristor_side_channel_puf` | computing -> security | 0 / 3 / 6 / 6 | 15 | Nascent (11-60) | 1.05x |
| `neuromorphic_power_trace_monitor` | computing -> security | 0 / 2 / 8 / 17 | 27 | Nascent (11-60) | 2.24x |
| `fault_injection_cps` | security -> physical_ai | 1 / 13 / 14 / 43 | 71 | Developing (61-250) | 3.23x |
| `event_sensing_security` | physical_ai -> security | 5 / 19 / 18 / 36 | 78 | Developing (61-250) | 2.11x |
| `imc_for_pqc` | computing -> security | 16 / 7 / 34 / 91 | 148 | Developing (61-250) | 2.82x |
| `pqc_in_control_loops` | security -> physical_ai | 31 / 57 / 109 / 290 | 487 | Established (>250) | 2.80x |

- **`prob_hw_lattice_sampling`** (Nascent (11-60)): Lattice schemes need uniform, binomial or discrete-Gaussian sampling (Falcon/FN-DSA especially), and that sampling is a leading leakage source. Physical entropy devices could sample natively with less algorithmic leakage.
- **`memristor_side_channel_puf`** (Nascent (11-60)): Device stochasticity that ruins analog accuracy makes good PUF entropy. The same physics leaks weights through power, which matters for in-memory AI at the edge.
- **`neuromorphic_power_trace_monitor`** (Nascent (11-60)): The inverse of DL side-channel attacks: run the learned classifier on-die as a micro-watt defender that watches the same traces an attacker would.
- **`fault_injection_cps`** (Developing (61-250)): Physical fault attacks on perception and actuation compute (not just crypto) are a growing attack surface for autonomous systems.
- **`event_sensing_security`** (Developing (61-250)): Event sensors are both an attack surface (light-pattern spoofing) and an asynchronous tamper sensor for SEC-2.
- **`imc_for_pqc`** (Developing (61-250)): NTT-based polynomial multiplication dominates ML-KEM/ML-DSA cost. In-memory and photonic NTT engines are proposed, but analog leakage turns into a new side channel, so the bridge cuts both ways.
- **`pqc_in_control_loops`** (Established (>250)): PQC migration of vehicles, drones and robots needs signature and KEM operations that fit hard-real-time budgets, which links SEC-1/SEC-3 to PAI-3.

## 5. Breakout Research Vectors (falsifiable)

### SEC-1 - Can a second-order masked ML-KEM decapsulation, formally verified against a silicon-validated leakage model of an open RISC-V core, survive 10^6-trace TVLA and DL-profiled attacks at <5x cycle overhead?

- **Hypothesis:** Robust-probing verification with transition and glitch extensions, run on the core's actual RTL, captures the leakage that breaks 'proven' masked code on real cores, and fixing those leaks costs less than the order increase usually applied instead.
- **Kill criterion (falsifier):** If TVLA |t| > 4.5 persists at 10^6 traces, or DL attacks recover the key with fewer than 10^6 traces, in code that passes the verifier, the leakage model is insufficient and the approach fails.
- **Why it is high-leverage:** Gives the open-hardware ecosystem a provable and testable route to SCA-resistant PQC for the 2030-2035 migration of embedded fleets.
- **Feasibility / impact (analyst, 1-5):** 4 / 5; horizon 1-3 yr; priority score 20.5 (base 20 + white-space bonus 0.5)

### SEC-2 - Can an on-die spiking/event-driven monitor drawing under 10 uW detect voltage-glitch, clock-glitch and EM fault injection with >99% TPR at FPR <= 10^-4 before the faulted result is committed?

- **Hypothesis:** Event-encoded readings from distributed delay-line and supply sensors, classified by a tiny SNN, catch adversarially shaped glitches that sit below fixed analog thresholds while staying inside the static power budget of IoT-class silicon.
- **Kill criterion (falsifier):** If adaptive attackers (glitch-shape optimisation against the monitor) push the TPR below 90% with no more success cost than against a threshold detector, or the monitor needs >100 uW, the approach brings no advantage.
- **Why it is high-leverage:** Creates a new defence layer for cheap edge devices that cannot afford active shields or dual-rail logic.
- **Feasibility / impact (analyst, 1-5):** 3 / 4; horizon 1-3 yr; priority score 13.0 (base 12 + white-space bonus 1.0)
- **Bridges leveraged:** `neuromorphic_power_trace_monitor` (27 preprints, Nascent (11-60)), `event_sensing_security` (78 preprints, Developing (61-250))

### SEC-3 - Can RISC-V fault-tolerance extensions cut successful single-fault key-recovery attempts on ML-DSA signing below 10^-6 per attempt at <30% area overhead, validated with laser and EM injection on silicon?

- **Hypothesis:** Selective hardware redundancy on the rejection-sampling and challenge path, plus CFI and register-file parity, costs less than software triplication and closes the loop-abort/skip fault classes.
- **Kill criterion (falsifier):** If laser/EM campaigns of >=10^5 shots still yield exploitable faulty signatures at a rate >10^-4, or the area overhead exceeds 50%, the hypothesis is rejected.
- **Why it is high-leverage:** Hardware-rooted ML-DSA signing integrity for secure boot and firmware update on billions of devices.
- **Feasibility / impact (analyst, 1-5):** 3 / 4; horizon 3-5 yr; priority score 12.5 (base 12 + white-space bonus 0.5)
- **Bridges leveraged:** `fault_injection_cps` (71 preprints, Developing (61-250))

## Appendix A. Sampled corpus by sub-theme

**`mlkem_side_channel`**

- 2026: Exploring Side-Channel Protections in Hardware Implementations of PQC ML-KEM Verification ([2606.31681](https://arxiv.org/abs/2606.31681), `cs.CR`)
- 2026: Pinpointing Super-Quadratic Quantum Enumeration Speedups: Exact and Certified Evaluation of the Guessing-Moment Exponent under Product-Distribution Advice ([2609.28226](https://arxiv.org/abs/2609.28226), `cs.CR`)
- 2026: The Price of Peeking: Anytime-Valid Leakage Detection on ML-KEM EM Traces ([2609.33597](https://arxiv.org/abs/2609.33597), `cs.CR`)
- 2026: Side-Channel Attack Prevention for Post Quantum Cryptography Algorithms: A 3D-Shield Approach ([2611.01144](https://arxiv.org/abs/2611.01144), `cs.CR`)
- 2024: A Hardware-Friendly Shuffling Countermeasure Against Side-Channel Attacks for Kyber ([2407.02452](https://arxiv.org/abs/2407.02452), `cs.CR`)
- 2024: Ciphertext Malleability in Lattice-Based KEMs as a Countermeasure to Side Channel Analysis ([2409.16107](https://arxiv.org/abs/2409.16107), `cs.CR`)
- 2023: SCAR: Power Side-Channel Analysis at RTL-Level ([2310.06257](https://arxiv.org/abs/2310.06257), `cs.CR`)

**`mldsa_side_channel_fault`**

- 2026: Benchmarking NIST-Standardised ML-KEM and ML-DSA on ARM Cortex-M0+: Latency, Rejection-Sampling Variance, and Memory on the RP2040 ([2603.19340](https://arxiv.org/abs/2603.19340), `cs.CR`)
- 2026: From Regression to Prior-Aware Inference: Solving the ILWE Family in Randomness Leakage Attacks against ML-DSA ([2607.05921](https://arxiv.org/abs/2607.05921), `cs.CR`)
- 2026: Rank Ceiling for Twiddle-Perturbation Faults on the Forward NTT ([2610.30383](https://arxiv.org/abs/2610.30383), `cs.CR`)
- 2022: Signature Correction Attack on Dilithium Signature Scheme ([2203.00637](https://arxiv.org/abs/2203.00637), `cs.CR`)

**`pqc_masking`**

- 2026: Structural Dependency Analysis for Masked NTT Hardware: Scalable Pre-Silicon Verification of Post-Quantum Cryptographic Accelerators ([2604.15249](https://arxiv.org/abs/2604.15249), `cs.CR`)
- 2026: Machine-Checked Cardinality Bounds for Masked Barrett Reduction: A 1-Bit Side-Channel Leakage Barrier in Post-Quantum Cryptographic Hardware ([2604.24670](https://arxiv.org/abs/2604.24670), `cs.CR`)
- 2026: Prime-Field PINI: Machine-Checked Composition Theorems for Post-Quantum NTT Masking ([2604.25878](https://arxiv.org/abs/2604.25878), `cs.CR`)
- 2026: Syndrome Trellis Decryption in Post-Quantum Cryptography ([2610.39873](https://arxiv.org/abs/2610.39873), `cs.CR`)
- 2026: Q-BWE: Quantum Chaos-Informed Speech Bandwidth Extension ([2611.02250](https://arxiv.org/abs/2611.02250), `cs.SD`)
- 2023: On the Masking-Friendly Designs for Post-Quantum Cryptography ([2311.08040](https://arxiv.org/abs/2311.08040), `cs.CR`)
- 2015: Nuclear Parity Violation from Lattice QCD ([1511.02260](https://arxiv.org/abs/1511.02260), `hep-lat`)

**`riscv_fault_injection`**

- 2026: Glitch in the Sky: Exploiting Voltage Fault Injection in UAV Flight Controllers ([2604.16699](https://arxiv.org/abs/2604.16699), `cs.CR`)
- 2026: RISC-V Functional Safety for Autonomous Automotive Systems: An Analytical Framework and Research Roadmap for ML-Assisted Certification ([2604.17391](https://arxiv.org/abs/2604.17391), `cs.SE`)
- 2026: InjectV: Modeling Fault Injection Attacks in RISC-V Simulation Environment ([2606.12011](https://arxiv.org/abs/2606.12011), `cs.CR`)
- 2026: Scalable AXI4 Transaction Monitoring for Mixed-Criticality SoCs: From Phase-Level Precision to ID-Level Efficiency ([2608.30435](https://arxiv.org/abs/2608.30435), `cs.AR`)
- 2026: SIMT-Aware Lockstep Verification and Functional-Coverage Closure Methodology for an Open-Source RISC-V GPGPU: A UVM 1.2 Environment ([2609.13311](https://arxiv.org/abs/2609.13311), `cs.AR`)
- 2026: Efficient and Implementation-Hardened RBLWE on Commodity Cortex-M Microcontrollers ([2610.07820](https://arxiv.org/abs/2610.07820), `cs.CR`)
- 2023: MAFIA: Protecting the Microarchitecture of Embedded Systems Against Fault Injection Attacks ([2309.02255](https://arxiv.org/abs/2309.02255), `cs.CR`)
- 2014: Electromagnetic fault injection: towards a fault model on a 32-bit microcontroller ([1402.6421](https://arxiv.org/abs/1402.6421), `cs.CR`)

**`fault_countermeasures`**

- 2026: Constructions of LCPs and LCD codes from twisted Reed-Solomon codes ([2609.16921](https://arxiv.org/abs/2609.16921), `cs.IT`)
- 2026: CESBench: Benchmarking Large Language Models on Cryptographic Engineering Security for IoT Devices ([2609.21344](https://arxiv.org/abs/2609.21344), `cs.CR`)
- 2021: Metal Fillers as Potential Low Cost Countermeasure against Optical Fault Injection Attacks ([2103.12436](https://arxiv.org/abs/2103.12436), `cs.CR`)
- 2021: Programmable RO (PRO): A Multipurpose Countermeasure against Side-channel and Fault Injection Attack ([2106.13784](https://arxiv.org/abs/2106.13784), `cs.CR`)
- 2020: Voltage regulator assisted lightweight countermeasure against fault injection attacks ([2001.03230](https://arxiv.org/abs/2001.03230), `cs.CR`)
- 2020: Rewrite to Reinforce: Rewriting the Binary to Apply Countermeasures against Fault Injection ([2011.14067](https://arxiv.org/abs/2011.14067), `cs.CR`)
- 2014: Countermeasures Against High-Order Fault-Injection Attacks on CRT-RSA ([1412.0600](https://arxiv.org/abs/1412.0600), `cs.CR`)

**`dl_side_channel_attacks`**

- 2026: Securing Deep Learning Hardware: A Survey of Side-Channel Vulnerabilities and Countermeasures ([2607.04055](https://arxiv.org/abs/2607.04055), `cs.CR`)
- 2026: A Simple Transformer Pipeline for Full-Key Side-Channel Attacks on Uncropped Datasets ([2608.30105](https://arxiv.org/abs/2608.30105), `cs.CR`)
- 2026: CPU-Auth: Device Fingerprinting for Authentication via DVFS Side-Channel ([2610.10766](https://arxiv.org/abs/2610.10766), `cs.CR`)
- 2023: A Practical Deep Learning-Based Acoustic Side Channel Attack on Keyboards ([2308.01074](https://arxiv.org/abs/2308.01074), `cs.CR`)
- 2023: Investigating Efficient Deep Learning Architectures For Side-Channel Attacks on AES ([2309.13170](https://arxiv.org/abs/2309.13170), `cs.CR`)
- 2021: Towards Strengthening Deep Learning-based Side Channel Attacks with Mixup ([2103.05833](https://arxiv.org/abs/2103.05833), `cs.CR`)
- 2020: SCNet: A Neural Network for Automated Side-Channel Attack ([2008.00476](https://arxiv.org/abs/2008.00476), `cs.CR`)
- 2020: Adversarial Attack Based Countermeasures against Deep Learning Side-Channel Attacks ([2009.10568](https://arxiv.org/abs/2009.10568), `cs.CR`)

**`accelerator_side_channels`**

- 2026: ARMOR-IMC: Adaptive Resource Mapping for Operational Robustness via Secure In-Memory Computing ([2607.10938](https://arxiv.org/abs/2607.10938), `cs.CR`)
- 2026: SLAC: Access-Driven CPU-to-GPU Side-channel Attacks via System-Level Cache on Apple Silicon ([2608.09075](https://arxiv.org/abs/2608.09075), `cs.CR`)
- 2026: HAWC-Leak: Heterogeneous Architecture Workload Classification utilizing Side-Channel Leakage ([2610.30400](https://arxiv.org/abs/2610.30400), `cs.CR`)
- 2025: Real-world Edge Neural Network Implementations Leak Private Interactions Through Physical Side Channel ([2501.14512](https://arxiv.org/abs/2501.14512), `cs.CR`)
- 2025: Side-Channel Extraction of Dataflow AI Accelerator Hardware Parameters ([2506.15432](https://arxiv.org/abs/2506.15432), `cs.CR`)
- 2021: Physical Side-Channel Attacks on Embedded Neural Networks: A Survey ([2110.11290](https://arxiv.org/abs/2110.11290), `cs.CR`)
- 2020: Power Side-Channel Attacks on BNN Accelerators in Remote FPGAs ([2011.07603](https://arxiv.org/abs/2011.07603), `cs.CR`)
- 2018: I Know What You See: Power Side-Channel Attack on Convolutional Neural Network Accelerators ([1803.05847](https://arxiv.org/abs/1803.05847), `cs.CV`)

**`neuromorphic_anomaly`**

- 2026: Neuromorphic Graph Anomaly Detection via Adaptive STDP and Spiking Graph Neural Networks ([2605.13863](https://arxiv.org/abs/2605.13863), `cs.NE`)
- 2026: Event-Native Symbolic-Temporal Spike Encoding Framework for Heterogeneous Cyber Streams ([2609.15772](https://arxiv.org/abs/2609.15772), `cs.NE`)
- 2026: No Scale Left Behind: Multi-Scale Autoencoder with Bi-directional Attention for Time Series Anomaly Detection ([2609.38004](https://arxiv.org/abs/2609.38004), `cs.LG`)
- 2026: Correlation-Aware Reconstruction for Multivariate Time Series Anomaly Detection ([2610.15250](https://arxiv.org/abs/2610.15250), `cs.LG`)
- 2025: Anomaly detection with spiking neural networks for LHC physics ([2508.00063](https://arxiv.org/abs/2508.00063), `hep-ph`)
- 2025: Neuromorphic Cybersecurity with Semi-supervised Lifelong Learning ([2508.04610](https://arxiv.org/abs/2508.04610), `cs.LG`)
- 2025: Neuromorphic computing for anomaly detection in a laser powder bed fusion process ([2510.19309](https://arxiv.org/abs/2510.19309), `eess.SP`)
- 2022: Neuromorphic implementation of ECG anomaly detection using delay chains ([2209.01266](https://arxiv.org/abs/2209.01266), `eess.SP`)

**`tinyml_anomaly_edge`**

- 2026: TinyML for Acoustic Anomaly Detection in IoT Sensor Networks ([2603.26135](https://arxiv.org/abs/2603.26135), `cs.LG`)
- 2026: Fully Autonomous Z-Score-Based TinyML Anomaly Detection on Resource-Constrained MCUs Using Power Side-Channel Data ([2604.08581](https://arxiv.org/abs/2604.08581), `cs.LG`)
- 2026: K-Means Based TinyML Anomaly Detection and Distributed Model Reuse via the Distributed Internet of Learning (DIoL) ([2603.27393](https://arxiv.org/abs/2603.27393), `cs.LG`)
- 2026: Towards Resilient Intrusion Detection in CubeSats: Challenges, TinyML Solutions, and Future Directions ([2604.06411](https://arxiv.org/abs/2604.06411), `cs.CR`)
- 2026: Predictive Maintenance at the Edge: An Embedded Anomaly Detection Pipeline Trained with Quantum Optimization ([2610.40848](https://arxiv.org/abs/2610.40848), `quant-ph`)
- 2026: Robust Remote ECG Monitoring under Energy Constraints: Anomaly Filtering versus Predictive Uncertainty ([2611.01898](https://arxiv.org/abs/2611.01898), `cs.LG`)
- 2026: Anomaly Detection on Resource-Constrained Devices with Reservoir Computing ([2611.04835](https://arxiv.org/abs/2611.04835), `cs.LG`)
- 2024: Simulating Battery-Powered TinyML Systems Optimised using Reinforcement Learning in Image-Based Anomaly Detection ([2403.05106](https://arxiv.org/abs/2403.05106), `cs.LG`)

## Appendix B. Method

1. Sampling: 9 sub-theme queries x (5 most relevant + 3 most recent) via the arXiv API, deduplicated.
2. Volume telemetry: arXiv `totalResults` per query x 4 time windows; concept singles, pairs and their union.
3. Coverage = observed pair count / size of the smaller literature; lift = observed / (count_a x count_b / union count).
4. Limitation mining: regex over abstracts (and the full text of the 2 newest PDFs) for open-problem language.
5. Interpretation layer: `frontier_knowledge.py`, printed next to each data check. Verdicts are mechanical.
Limitations: keyword search misses synonyms; arXiv is not the whole literature (chemistry especially); the 2024-26 window ends at the crawl date; counts measure attention, not progress.
