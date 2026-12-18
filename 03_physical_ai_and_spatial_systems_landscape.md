# Physical AI & Real-Time Cyber-Physical Systems: Macro-Landscape Dossier

*Generated 2026-11-04 by `compile_frontier_synthesis.py` from `data/raw/physical_ai_papers.json` and arXiv volume telemetry. Sample: **72 unique preprints** across 9 sub-themes; 28 concept-pair intersections measured across the full arXiv corpus.*

## 0. Executive framing

Physical AI is where learned models meet hard physical time. The money is concentrated in robot foundation models (vision-language-action), world models and large-scale sim-to-real. A quieter, technically decisive layer sits underneath: learned and differentiable physics simulators, event-driven sensors, latency-bounded multimodal fusion and safety-filtered control. The structural tension is that the funded models are large, stochastic and run at 1-10 Hz, while the physical loops they command need deterministic responses at 100 Hz-1 kHz.

## 1. Measured landscape: volume, growth and maturity

arXiv preprint counts per time window (<=2016 / 2017-2020 / 2021-2023 / 2024-2026). `Growth` is the per-year rate in 2024-26 divided by the per-year rate in 2021-23. `Accel` is that growth divided by the 2017-20 to 2021-23 growth. Maturity labels are relative to this domain's median volume (901).

| Sub-theme | Windows | Total | Growth | Accel | Sampled | Maturity (measured) |
|---|---|---:|---:|---:|---:|---|
| `vision_language_action` | 2 / 0 / 7 / 2560 | 2569 | 384.96x | 41.25 | 8 | Crowded & accelerating (funded wave) |
| `sim_to_real` | 2 / 143 / 458 / 1601 | 2204 | 3.68x | 0.86 | 8 | Crowded & accelerating (funded wave) |
| `event_based_sensing` | 7 / 136 / 351 / 866 | 1360 | 2.6x | 0.75 | 8 | Crowded & accelerating (funded wave) |
| `world_models_robotics` | 15 / 21 / 74 / 1111 | 1221 | 15.8x | 3.36 | 8 | Crowded & accelerating (funded wave) |
| `neural_physics_simulators` | 60 / 107 / 212 / 522 | 901 | 2.59x | 0.98 | 8 | Crowded & accelerating (funded wave) |
| `safe_learning_control` | 0 / 28 / 147 / 399 | 574 | 2.86x | 0.41 | 8 | Emerging frontier (small, accelerating) |
| `differentiable_physics` | 3 / 39 / 151 / 378 | 571 | 2.64x | 0.51 | 8 | Emerging frontier (small, accelerating) |
| `deterministic_inference_wcet` | 4 / 78 / 112 / 179 | 373 | 1.68x | 0.88 | 8 | Emerging frontier (small, accelerating) |
| `realtime_multimodal_fusion` | 0 / 7 / 9 / 26 | 42 | 3.04x | 1.77 | 8 | Emerging frontier (small, accelerating) |

**Sample year distribution:** 2017: 1, 2019: 1, 2020: 5, 2021: 2, 2022: 1, 2023: 6, 2024: 6, 2025: 11, 2026: 39

**Dominant arXiv primary categories in sample:** `cs.RO` (30), `cs.CV` (15), `cs.LG` (9), `eess.SP` (4), `eess.SY` (2), `cs.SE` (2), `cs.NI` (2), `q-bio.QM` (1)

**Most frequent bigrams in sampled titles and abstracts (the domain's shared vocabulary):** *reinforcement learning* (14), *vision-language-action vla* (10), *neural network* (9), *event cameras* (7), *control barrier* (7), *differentiable simulation* (7), *deep learning* (6), *sim-to-real transfer* (6), *barrier functions* (6), *github com* (6), *source code* (5), *neural networks* (5), *graph neural* (5), *real world* (5), *robot manipulation* (5), *success rate* (5), *sensor fusion* (5), *safety filter* (5)

## 2. The Consensus Core: saturated, heavily funded or incremental

### Learned simulators are much faster than numerical solvers in-distribution.

GNN-based particle and mesh simulators and neural operators reproduce fluids, cloth and rigid-body dynamics 10-100x faster than classical solvers inside the training distribution.

*Data check: **MIXED***. `neural_physics_simulators`: 901 preprints, growth 2.59x (Crowded & accelerating (funded wave)); `differentiable_physics`: 571 preprints, growth 2.64x (Emerging frontier (small, accelerating))

### Domain randomisation plus massively parallel simulation makes sim-to-real work for locomotion and dexterity.

Legged locomotion and in-hand manipulation transfer reliably. Sim-to-real is now an engineering pipeline, not a research question, for rigid-body tasks.

*Data check: **SUPPORTED***. `sim_to_real`: 2204 preprints, growth 3.68x (Crowded & accelerating (funded wave))

### Robot foundation models (VLA) scale with data.

Vision-language-action models built on VLM backbones with action tokenisation or flow/diffusion heads generalise across tasks and embodiments. Growth here is the fastest in the domain.

*Data check: **SUPPORTED***. `vision_language_action`: 2569 preprints, growth 384.96x (Crowded & accelerating (funded wave)); `world_models_robotics`: 1221 preprints, growth 15.8x (Crowded & accelerating (funded wave))

### Event cameras give microsecond-latency, high-dynamic-range sensing.

Asynchronous per-pixel brightness-change sensing is established for optical flow, SLAM and high-speed tracking.

*Data check: **SUPPORTED***. `event_based_sensing`: 1360 preprints, growth 2.6x (Crowded & accelerating (funded wave))

## 3. The Uncharted Frontier

Each gap is tested against measured concept-pair intersections across all of arXiv. `obs` is the number of preprints containing both concepts. `exp` is the number expected if the concepts were independent within the domain universe, and `lift` = obs/exp. `coverage` is obs divided by the size of the smaller of the two literatures, i.e. the share of that field that ever mentions the other concept. An intersection counts as white space when obs < 15 or coverage < 1%.

### Latency determinism of learned components  - data verdict: **MIXED**

Worst-case execution time analysis for deep networks on GPUs and NPUs is close to absent. Dynamic shapes, caches, DVFS and shared memory controllers make timing stochastic. Robotics papers report mean latency, but safety cases need tail bounds of order 10^-6 to 10^-9.

*Why it stays unaddressed:* ML and real-time-systems communities barely overlap, and GPU vendors do not expose timing-predictable modes.

| Intersection | obs | exp | lift | coverage | white space? |
|---|---:|---:|---:|---:|:---:|
| `formal_verification` x `latency` | 128 | 1766.93 | 0.07 | 5.5% | no |
| `formal_verification` x `foundation_robot` | 6 | 66.31 | 0.09 | 0.3% | yes |
| `latency` x `foundation_robot` | 442 | 2200.86 | 0.2 | 15.3% | no |

### Long-horizon stability of learned simulators under contact and stiffness  - data verdict: **MIXED**

Rollout error compounds. Contact-rich, stiff and multiphysics regimes push learned simulators out of distribution within hundreds of steps, and conservation-law guarantees are rare outside toy Hamiltonian systems.

*Why it stays unaddressed:* Benchmarks reward short-horizon MSE. Structure-preserving architectures cost accuracy on those same benchmarks.

| Intersection | obs | exp | lift | coverage | white space? |
|---|---:|---:|---:|---:|:---:|
| `learned_sim` x `formal_verification` | 1 | 59.73 | 0.02 | 0.0% | yes |
| `learned_sim` x `sim_to_real` | 49 | 56.72 | 0.86 | 2.2% | no |
| `world_model` x `learned_sim` | 31 | 117.14 | 0.26 | 1.2% | no |

### Event-native closed-loop control  - data verdict: **MIXED**

Most event-vision pipelines pack events into frames or voxel grids and run dense networks, which throws away the latency and sparsity advantages. End-to-end asynchronous perception-to-actuation on neuromorphic hardware in a closed loop is rare.

*Why it stays unaddressed:* Dense GPU tooling, small event datasets, and VLA backbones that are frame-based.

| Intersection | obs | exp | lift | coverage | white space? |
|---|---:|---:|---:|---:|:---:|
| `event_camera` x `foundation_robot` | 6 | 38.86 | 0.15 | 0.4% | yes |
| `event_camera` x `world_model` | 1 | 61.18 | 0.02 | 0.1% | yes |
| `event_camera` x `spiking` | 356 | 161.65 | 2.2 | 26.2% | no |

### Asynchronous multimodal fusion under a <10 ms budget  - data verdict: **CHALLENGED**

Sensors run at different rates (event: us; IMU: 1 kHz; camera: 30-120 Hz; LiDAR: 10-20 Hz). Fusion networks assume synchronised inputs, and staleness and timestamp jitter are treated as noise rather than modelled.

*Why it stays unaddressed:* Datasets ship pre-synchronised and evaluation is offline.

| Intersection | obs | exp | lift | coverage | white space? |
|---|---:|---:|---:|---:|:---:|
| `event_camera` x `latency` | 492 | 1035.34 | 0.48 | 36.2% | no |
| `spiking` x `latency` | 1282 | 9155.93 | 0.14 | 10.7% | no |

> **Analyst reading of the data check:** Latency is a common keyword in event and spiking work, but the specific sub-theme 'real-time multimodal sensor fusion on edge/embedded' has only 42 preprints in total, the smallest in the domain. The generic intersection is crowded while the system-level problem is thin, so this is a depth gap.

### 3.1 Data-discovered white space (lowest-coverage concept intersections)

These pairs were not hand-picked. They are the concept combinations with the lowest coverage, among concepts with at least 30 preprints each: two established literatures that almost never meet.

| Intersection | obs | smaller field size | coverage | lift |
|---|---:|---:|---:|---:|
| `event_camera` x `formal_verification` | 0 | 1360 | 0.00% | 0.0 |
| `learned_sim` x `formal_verification` | 1 | 2321 | 0.04% | 0.02 |
| `event_camera` x `world_model` | 1 | 1360 | 0.07% | 0.02 |
| `formal_verification` x `sim_to_real` | 2 | 2204 | 0.09% | 0.04 |
| `event_camera` x `learned_sim` | 2 | 1360 | 0.15% | 0.06 |
| `spiking` x `world_model` | 8 | 4552 | 0.18% | 0.01 |
| `learned_sim` x `foundation_robot` | 6 | 2604 | 0.23% | 0.08 |
| `formal_verification` x `foundation_robot` | 6 | 2321 | 0.26% | 0.09 |

### 3.2 Verbatim limitation signals from the literature

Sentences from sampled abstracts that contain open-problem, bottleneck or limitation language (the most recent first, at most two per sub-theme):

- (2026, `realtime_multimodal_fusion`, [2602.00152](https://arxiv.org/abs/2602.00152)) "These results demonstrate that HPPI-Net achieves a favorable accuracy-efficiency trade-off and provides explainable predictions, establishing a practical solution for wearable, industrial, and smart home HAR on memory-constrained edge platforms."
- (2026, `neural_physics_simulators`, [2603.00104](https://arxiv.org/abs/2603.00104)) "To address these bottlenecks, we propose an automatic RF filter circuit design tool using neural simulator and reinforcement learning."
- (2026, `vision_language_action`, [2603.13782](https://arxiv.org/abs/2603.13782)) "However, they are fundamentally hindered by visual-reasoning hallucinations that lead to trajectory deviations."
- (2026, `realtime_multimodal_fusion`, [2609.14036](https://arxiv.org/abs/2609.14036)) "Future work includes asynchronous sensor fusion, commercial cold chain deployment, alternative model architectures, and causal analysis."
- (2026, `neural_physics_simulators`, [2611.00692](https://arxiv.org/abs/2611.00692)) "Text-Only Alignment for Speech Understanding (TASU) alleviates this bottleneck by training cross-modal alignment from simulated CTC posteriors without paired audio, but prior work has been limited to English, leaving open whether text-driven alignment can scale to the multilingual setting where data sparsity and cross-lingual phonetic interference amplify the difficulty of learning a shared alignment interface."
- (2026, `event_based_sensing`, [2611.01558](https://arxiv.org/abs/2611.01558)) "We then design a cross-modal bottleneck fusion module to further fuse bimodal features."
- (2026, `event_based_sensing`, [2611.03465](https://arxiv.org/abs/2611.03465)) "Conventional frame cameras face a trade-off between temporal resolution and dynamic range, while event cameras provide complementary high-speed brightness-change measurements over a wide illumination range."
- (2026, `sim_to_real`, [2611.03937](https://arxiv.org/abs/2611.03937)) "However, this capability remains underexplored in vision-language models and world models."
- (2026, `sim_to_real`, [2611.04027](https://arxiv.org/abs/2611.04027)) "However, its real-world application is hindered by the difficulty of collecting causal data, especially in human-populated environments where training takes time, while users expect immediate operation."
- (2024, `differentiable_physics`, [2404.02887](https://arxiv.org/abs/2404.02887)) "To the best of our knowledge, this represents the first successful sim-to-real transfer of a legged locomotion policy learned entirely within a differentiable simulator, establishing the feasibility of using differentiable simulation for real-world locomotion control."
- (2024, `deterministic_inference_wcet`, [2406.11437](https://arxiv.org/abs/2406.11437)) "While these methodologies have demonstrated effectiveness in classification tasks, their efficacy in regression applications, such as execution time prediction from source code, remains underexplored."
- (2024, `differentiable_physics`, [2407.05560](https://arxiv.org/abs/2407.05560)) "To achieve this, a number of design decisions need to be considered representing trade-offs in versatility, computational speed, and accuracy of the gradients obtained."
- (2020, `safe_learning_control`, [2011.04112](https://arxiv.org/abs/2011.04112)) "Motivated by the lack of systematic tools to obtain safe control laws for hybrid systems, we propose an optimization-based framework for learning certifiably safe control laws from data."

### 3.3 Full-text probes (PyMuPDF parse of the newest sampled preprints)

**PolicyIK: High-Precision Inverse Kinematics for Robot Arms with Reinforcement Learning** ([2611.05372](https://arxiv.org/abs/2611.05372)), 2 limitation sentences extracted, e.g.:

> An episode succeeds the first time LIBERO’s success predicate holds at an action boundary, and it fails if the fingers pass into the table.

> N inverted-bottleneck residual blocks follow, each expanding to width 4d and projecting back to d, with batch normalization before each ReLU.

**Should the Action Expert Train the VLM? Action-Token Supervision and Gradient Routing in Mixture-of-Transformer VLAs** ([2611.05249](https://arxiv.org/abs/2611.05249)), 1 limitation sentences extracted, e.g.:

> Differences in training history and the VLM training mixture may contribute to the performance gap between our concurrent insulated model with FAST and the released checkpoint.


## 4. Inter-Domain Cross-Pollination

| Bridge | Direction | arXiv volume (windows) | Total | Status | Recent growth |
|---|---|---|---:|---|---:|
| `ml_for_pfas` | physical_ai -> climate | 2 / 3 / 9 / 5 | 19 | Nascent (11-60) | 0.58x |
| `neural_operator_reactors` | physical_ai -> climate | 0 / 2 / 7 / 30 | 39 | Nascent (11-60) | 4.51x |
| `radiative_cooling_ml_design` | physical_ai -> climate | 7 / 9 / 8 / 22 | 46 | Nascent (11-60) | 2.89x |
| `fault_injection_cps` | security -> physical_ai | 1 / 13 / 14 / 43 | 71 | Developing (61-250) | 3.23x |
| `event_sensing_security` | physical_ai -> security | 5 / 19 / 18 / 36 | 78 | Developing (61-250) | 2.11x |
| `analog_mpc` | computing -> physical_ai | 6 / 20 / 46 / 69 | 141 | Developing (61-250) | 1.58x |
| `neuromorphic_event_robotics` | computing -> physical_ai | 2 / 22 / 39 / 107 | 170 | Developing (61-250) | 2.89x |
| `thermodynamic_hw_for_physics_sim` | computing -> physical_ai | 20 / 27 / 57 / 112 | 216 | Developing (61-250) | 2.07x |
| `pqc_in_control_loops` | security -> physical_ai | 31 / 57 / 109 / 290 | 487 | Established (>250) | 2.80x |

- **`ml_for_pfas`** (Nascent (11-60)): ML interatomic potentials trained on C-F scission transition states and fluoride binding can screen catalysts (CLM-3) and predict products of incomplete destruction (CLM-2).
- **`neural_operator_reactors`** (Nascent (11-60)): SCWO reactors fail by salt plugging and corrosion, which are fast, nonlinear and multiphase events. Neural-operator surrogates running inside the control loop are the bridge from physical AI to remediation engineering.
- **`radiative_cooling_ml_design`** (Nascent (11-60)): Calibration bridge: ML inverse design of radiative coolers is expected to be well populated.
- **`fault_injection_cps`** (Developing (61-250)): Physical fault attacks on perception and actuation compute (not just crypto) are a growing attack surface for autonomous systems.
- **`event_sensing_security`** (Developing (61-250)): Event sensors are both an attack surface (light-pattern spoofing) and an asynchronous tamper sensor for SEC-2.
- **`analog_mpc`** (Developing (61-250)): MPC solves a small QP every control cycle. Analog/in-memory or Ising-style solvers can do this in microseconds with fixed latency, which is exactly the determinism that PAI-3 needs.
- **`neuromorphic_event_robotics`** (Developing (61-250)): Calibration bridge: event-camera + neuromorphic is the expected strong overlap and anchors the scale for the other bridges.
- **`thermodynamic_hw_for_physics_sim`** (Developing (61-250)): Langevin-type stochastic hardware integrates SDEs natively, a candidate accelerator for stochastic physics simulators and diffusion-policy sampling.
- **`pqc_in_control_loops`** (Established (>250)): PQC migration of vehicles, drones and robots needs signature and KEM operations that fit hard-real-time budgets, which links SEC-1/SEC-3 to PAI-3.

## 5. Breakout Research Vectors (falsifiable)

### PAI-1 - Can structure-preserving learned simulators keep error bounded over 10^4 steps of contact-rich dynamics where unconstrained GNN simulators diverge?

- **Hypothesis:** Port-Hamiltonian or symplectic message-passing with learned dissipation and explicit contact complementarity keeps energy drift below 1% and the trajectory error growth sub-linear.
- **Kill criterion (falsifier):** If structured models show the same exponential error growth as unconstrained baselines on stiff contact benchmarks (stacking, granular, cloth-rigid coupling), the inductive bias does not buy stability.
- **Why it is high-leverage:** Lets learned simulators serve as trustworthy real-time digital twins and MPC models, beyond pre-training data generators.
- **Feasibility / impact (analyst, 1-5):** 3 / 4; horizon 1-3 yr; priority score 12.5 (base 12 + white-space bonus 0.5)
- **Bridges leveraged:** `neural_operator_reactors` (39 preprints, Nascent (11-60)), `thermodynamic_hw_for_physics_sim` (216 preprints, Developing (61-250))

### PAI-2 - Can event-native perception-to-actuation (no frame conversion) reach <1 ms sensor-to-actuator latency at 10x lower energy than frame pipelines, at equal task success?

- **Hypothesis:** Asynchronous sparse networks on neuromorphic silicon, fed directly by DVS events, close high-speed loops (catching, drone avoidance, ball-balancing) faster and cheaper than any frame-based pipeline.
- **Kill criterion (falsifier):** If a frame-based pipeline at 1 kHz on a modern edge NPU matches the success rate within 1.5x the energy, the neuromorphic premium is not justified.
- **Why it is high-leverage:** Opens a micro-watt-to-milliwatt class of reflexive robots and drones and provides a template for event-driven sensing in security (see SEC-2).
- **Feasibility / impact (analyst, 1-5):** 3 / 3; horizon 1-3 yr; priority score 9.0 (base 9 + white-space bonus 0.0)
- **Bridges leveraged:** `neuromorphic_event_robotics` (170 preprints, Developing (61-250)), `event_sensing_security` (78 preprints, Developing (61-250))

### PAI-3 - Can a multimodal fusion + control stack on an edge SoC be given a certified worst-case latency of <=10 ms at a deadline-miss rate of 10^-6 or lower, with a learned high-level policy inside a runtime-assured envelope?

- **Hypothesis:** Static-shape compiled networks on a timing-isolated accelerator partition, combined with a Simplex-style verified fallback controller and a control-barrier safety filter, make learned components certifiable without proving the network itself correct.
- **Kill criterion (falsifier):** If measured latency over >=10^7 frames under realistic interference exceeds the statically derived bound, or the miss rate cannot be pushed below 10^-4 without disabling the accelerator, the approach fails.
- **Why it is high-leverage:** This is the gate between VLA-style intelligence and safety-certified deployment in vehicles, aircraft, surgery and industrial automation.
- **Feasibility / impact (analyst, 1-5):** 4 / 5; horizon 1-3 yr; priority score 20.0 (base 20 + white-space bonus 0.0)
- **Bridges leveraged:** `analog_mpc` (141 preprints, Developing (61-250)), `pqc_in_control_loops` (487 preprints, Established (>250))

## Appendix A. Sampled corpus by sub-theme

**`neural_physics_simulators`**

- 2026: Alpha-RF: Automated RF-Filter-Circuit Design with Neural Simulator and Reinforcement Learning ([2603.00104](https://arxiv.org/abs/2603.00104), `eess.SP`)
- 2026: TRACE: A spatiotemporal contact memory graph network simulator for granular dynamics ([2609.02991](https://arxiv.org/abs/2609.02991), `cs.LG`)
- 2026: Multilingual TASU: Extending Text-Only Alignment to Multilingual Speech Recognition via Simulated CTC Posteriors ([2611.00692](https://arxiv.org/abs/2611.00692), `eess.AS`)
- 2026: Urban functional knowledge transfer through global representations amid uneven data ([2611.01327](https://arxiv.org/abs/2611.01327), `cs.AI`)
- 2026: Movable Antenna Aided Robust Wireless Transmission: From Model-Based Optimization to Scalable Reinforcement Learning ([2611.04433](https://arxiv.org/abs/2611.04433), `eess.SP`)
- 2023: Grounding Graph Network Simulators using Physical Sensor Observations ([2302.11864](https://arxiv.org/abs/2302.11864), `cs.LG`)
- 2023: Latent Task-Specific Graph Network Simulators ([2311.05256](https://arxiv.org/abs/2311.05256), `cs.LG`)
- 2022: Learning Large-scale Subsurface Simulations with a Hybrid Graph Network Simulator ([2206.07680](https://arxiv.org/abs/2206.07680), `cs.LG`)

**`differentiable_physics`**

- 2026: PhysVLMM: Interaction-Conditioned Physical Belief Maps for Articulated Objects in Robot Scene Maps ([2610.40539](https://arxiv.org/abs/2610.40539), `cs.RO`)
- 2026: FOCUS: First-Order Control Using Optimal Transport Supervision for Imitation from Observations ([2610.41540](https://arxiv.org/abs/2610.41540), `cs.LG`)
- 2026: $\nabla$Mimic: Ultra-Efficient Humanoid Control with Differentiable Simulation ([2610.41654](https://arxiv.org/abs/2610.41654), `cs.RO`)
- 2025: Achieving Precise and Reliable Locomotion with Differentiable Simulation-Based System Identification ([2508.04696](https://arxiv.org/abs/2508.04696), `cs.RO`)
- 2024: Learning Quadruped Locomotion Using Differentiable Simulation ([2403.14864](https://arxiv.org/abs/2403.14864), `cs.RO`)
- 2024: Learning Deployable Locomotion Control via Differentiable Simulation ([2404.02887](https://arxiv.org/abs/2404.02887), `cs.RO`)
- 2024: A Review of Differentiable Simulators ([2407.05560](https://arxiv.org/abs/2407.05560), `cs.RO`)
- 2023: Differentiable Simulation of a Liquid Argon Time Projection Chamber ([2309.04639](https://arxiv.org/abs/2309.04639), `physics.ins-det`)

**`world_models_robotics`**

- 2026: PlayWorld: Learning Robot World Models from Autonomous Play ([2603.09030](https://arxiv.org/abs/2603.09030), `cs.RO`)
- 2026: GEM-4D: Geometry-Enhanced Video World Models for Robot Manipulation ([2605.22882](https://arxiv.org/abs/2605.22882), `cs.CV`)
- 2026: DepthWorld: 3D World Model for Robot Manipulation ([2610.08780](https://arxiv.org/abs/2610.08780), `cs.RO`)
- 2026: Hybrid Particle-Voxel Dynamics for Multimodal 3D World Simulation ([2611.04492](https://arxiv.org/abs/2611.04492), `cs.RO`)
- 2026: PrimeSim: A Generalist World Model Simulator from Large-Scale Cross-Embodiment Demonstrations ([2611.04870](https://arxiv.org/abs/2611.04870), `cs.RO`)
- 2026: Trusting Imagined Futures: Auditing Imagined Rewards for VLA Post-Training ([2611.04873](https://arxiv.org/abs/2611.04873), `cs.RO`)
- 2025: Large VLM-based Vision-Language-Action Models for Robotic Manipulation: A Survey ([2508.13073](https://arxiv.org/abs/2508.13073), `cs.RO`)
- 2023: Surfer: Progressive Reasoning with World Models for Robotic Manipulation ([2306.11335](https://arxiv.org/abs/2306.11335), `cs.RO`)

**`event_based_sensing`**

- 2026: EventSeeColor: Learning to Reconstruct Color from Monochrome Events ([2610.40166](https://arxiv.org/abs/2610.40166), `cs.CV`)
- 2026: Text-Assisted Event Stream Visual Place Recognition via Multi-Scale Spatiotemporal Optimal Transport ([2611.01558](https://arxiv.org/abs/2611.01558), `cs.CV`)
- 2026: HIVE-Diff: High Frame Rate HDR Video Reconstruction from a Single LDR Frame and Events ([2611.03465](https://arxiv.org/abs/2611.03465), `eess.IV`)
- 2025: MTevent: A Multi-Task Event Camera Dataset for 6D Pose Estimation and Moving Object Detection ([2505.11282](https://arxiv.org/abs/2505.11282), `cs.CV`)
- 2025: Raw2Event: Converting Raw Frame Camera into Event Camera ([2509.06767](https://arxiv.org/abs/2509.06767), `cs.CV`)
- 2021: Feedback control of event cameras ([2105.00409](https://arxiv.org/abs/2105.00409), `cs.CV`)
- 2020: LDNet: End-to-End Lane Marking Detection Approach Using a Dynamic Vision Sensor ([2009.08020](https://arxiv.org/abs/2009.08020), `cs.CV`)
- 2019: CED: Color Event Camera Dataset ([1904.10772](https://arxiv.org/abs/1904.10772), `cs.CV`)

**`realtime_multimodal_fusion`**

- 2026: Real-Time Human Activity Recognition on Edge Microcontrollers: Dynamic Hierarchical Inference with Multi-Spectral Sensor Fusion ([2602.00152](https://arxiv.org/abs/2602.00152), `cs.CV`)
- 2026: An Edge-Cloud Collaborative Architecture for Proactive Elderly Care: Real-Time Risk Assessment and Three-Level Emergency Response ([2604.14154](https://arxiv.org/abs/2604.14154), `eess.SP`)
- 2026: A Multi-Sensor Fusion Parking Barrier System with Lightweight Vision on Edge ([2603.29126](https://arxiv.org/abs/2603.29126), `cs.NI`)
- 2026: Real-World Deployment and Performance Characterisation of Fog-Based Deep Learning for Cold-Chain Temperature Prediction over LoRaWAN ([2609.14036](https://arxiv.org/abs/2609.14036), `cs.DC`)
- 2026: SOL-SLAM: Inverse Compositional Gauss-Newton Direct Registration for Fast Sonar-Only Local SLAM ([2609.18893](https://arxiv.org/abs/2609.18893), `cs.RO`)
- 2026: Case for Vehicle-Edge Collaborative Multi-Sensor Data Fusion for Autonomous Vehicle Teleoperation ([2609.25304](https://arxiv.org/abs/2609.25304), `cs.NI`)
- 2025: Queen Detection in Beehives via Environmental Sensor Fusion for Low-Power Edge Computing ([2509.14061](https://arxiv.org/abs/2509.14061), `cs.LG`)
- 2023: CARMA: Context-Aware Runtime Reconfiguration for Energy-Efficient Sensor Fusion ([2306.15748](https://arxiv.org/abs/2306.15748), `cs.CV`)

**`sim_to_real`**

- 2026: FlowBench: Counterfactual Imagination Training for Spatial Intelligence ([2611.03937](https://arxiv.org/abs/2611.03937), `cs.CV`)
- 2026: Coordinate Frame Recovery, Per Class NMS and Null Return Modelling for Sim2Real V2X LiDAR Detection ([2611.03940](https://arxiv.org/abs/2611.03940), `cs.CV`)
- 2026: A Practical Causal Framework for Autonomous Mobile Robots: From Simulation to Real-World Human Environments ([2611.04027](https://arxiv.org/abs/2611.04027), `cs.RO`)
- 2025: Sim-to-Real Transfer in Deep Reinforcement Learning for Bipedal Locomotion ([2511.06465](https://arxiv.org/abs/2511.06465), `cs.RO`)
- 2024: Skill Transfer and Discovery for Sim-to-Real Learning: A Representation-Based Viewpoint ([2404.05051](https://arxiv.org/abs/2404.05051), `cs.LG`)
- 2024: Sim2Real Transfer for Audio-Visual Navigation with Frequency-Adaptive Acoustic Field Prediction ([2405.02821](https://arxiv.org/abs/2405.02821), `cs.SD`)
- 2020: Sim-to-Real Transfer for Optical Tactile Sensing ([2004.00136](https://arxiv.org/abs/2004.00136), `cs.RO`)
- 2020: The Importance and the Limitations of Sim2Real for Robotic Manipulation in Precision Agriculture ([2008.03983](https://arxiv.org/abs/2008.03983), `cs.RO`)

**`safe_learning_control`**

- 2026: Deep QP Safety Filter: Model-free Learning for Reachability-based Safety Filter ([2601.21297](https://arxiv.org/abs/2601.21297), `cs.RO`)
- 2026: Neural Integral Control Barrier Functions for Agile Collision Avoidance ([2611.02626](https://arxiv.org/abs/2611.02626), `cs.RO`)
- 2026: An intelligent satellite must do nothing well ([2611.02922](https://arxiv.org/abs/2611.02922), `cs.RO`)
- 2026: Safeguarding Multi-Agent Reinforcement Learning for Connected and Automated Vehicles with Recursively Feasible Control Barrier Functions ([2611.04957](https://arxiv.org/abs/2611.04957), `cs.RO`)
- 2025: A Real-Time Control Barrier Function-Based Safety Filter for Motion Planning with Arbitrary Road Boundary Constraints ([2505.02395](https://arxiv.org/abs/2505.02395), `cs.RO`)
- 2025: Tunable Real-Time Safety Filters via Set-Based Control Barrier Functions ([2507.07805](https://arxiv.org/abs/2507.07805), `eess.SY`)
- 2025: CBF-RL: Safety Filtering Reinforcement Learning in Training with Control Barrier Functions ([2510.14959](https://arxiv.org/abs/2510.14959), `cs.RO`)
- 2020: Learning Hybrid Control Barrier Functions from Data ([2011.04112](https://arxiv.org/abs/2011.04112), `eess.SY`)

**`deterministic_inference_wcet`**

- 2026: FEM-Validated Real-Time Modelling of Soft Tactile Deformation ([2610.16667](https://arxiv.org/abs/2610.16667), `cs.RO`)
- 2026: Topology-Adaptive Seismic Response Prediction of Interconnected Structural Systems Using Reduced Order Model Embedded Graph Neural Network ([2610.28378](https://arxiv.org/abs/2610.28378), `eess.SP`)
- 2026: Dynamics of random recurrent neural networks: colored noise and sublinear activations ([2610.31575](https://arxiv.org/abs/2610.31575), `q-bio.NC`)
- 2024: Analysing the Behaviour of Tree-Based Neural Networks in Regression Tasks ([2406.11437](https://arxiv.org/abs/2406.11437), `cs.LG`)
- 2023: EnergyAnalyzer: Using Static WCET Analysis Techniques to Estimate the Energy Consumption of Embedded Applications ([2305.14968](https://arxiv.org/abs/2305.14968), `cs.SE`)
- 2021: Deep Neural Network Approach to Estimate Early Worst-Case Execution Time ([2108.02001](https://arxiv.org/abs/2108.02001), `cs.SE`)
- 2020: Influence Functions in Deep Learning Are Fragile ([2006.14651](https://arxiv.org/abs/2006.14651), `cs.LG`)
- 2017: DeepRT: deep learning for peptide retention time prediction in proteomics ([1705.05368](https://arxiv.org/abs/1705.05368), `q-bio.QM`)

**`vision_language_action`**

- 2026: Your Vision-Language-Action Model Already Has Attention Heads For Path Deviation Detection ([2603.13782](https://arxiv.org/abs/2603.13782), `cs.RO`)
- 2026: VLA-Thinker: Boosting Vision-Language-Action Models through Thinking-with-Image Reasoning ([2603.14523](https://arxiv.org/abs/2603.14523), `cs.CV`)
- 2026: Inference-Time Attention Steering for Vision-Language-Action Driving Models ([2608.17095](https://arxiv.org/abs/2608.17095), `cs.CV`)
- 2026: Asynchronous Robot Policies ([2611.05155](https://arxiv.org/abs/2611.05155), `cs.RO`)
- 2026: Should the Action Expert Train the VLM? Action-Token Supervision and Gradient Routing in Mixture-of-Transformer VLAs ([2611.05249](https://arxiv.org/abs/2611.05249), `cs.RO`)
- 2026: PolicyIK: High-Precision Inverse Kinematics for Robot Arms with Reinforcement Learning ([2611.05372](https://arxiv.org/abs/2611.05372), `cs.RO`)
- 2025: Vision-Language-Action (VLA) Models: Concepts, Progress, Applications and Challenges ([2505.04769](https://arxiv.org/abs/2505.04769), `cs.CV`)
- 2025: BLURR: A Boosted Low-Resource Inference for Vision-Language-Action Models ([2512.11769](https://arxiv.org/abs/2512.11769), `cs.RO`)

## Appendix B. Method

1. Sampling: 9 sub-theme queries x (5 most relevant + 3 most recent) via the arXiv API, deduplicated.
2. Volume telemetry: arXiv `totalResults` per query x 4 time windows; concept singles, pairs and their union.
3. Coverage = observed pair count / size of the smaller literature; lift = observed / (count_a x count_b / union count).
4. Limitation mining: regex over abstracts (and the full text of the 2 newest PDFs) for open-problem language.
5. Interpretation layer: `frontier_knowledge.py`, printed next to each data check. Verdicts are mechanical.
Limitations: keyword search misses synonyms; arXiv is not the whole literature (chemistry especially); the 2024-26 window ends at the crawl date; counts measure attention, not progress.
