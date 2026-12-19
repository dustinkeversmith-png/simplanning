# Deterministic Physical AI Control Stacks: Deep Edge-Case Dossier

*Generated 2026-11-05. Corpus: 220 relevant papers (from 271 retrieved; Semantic Scholar most-cited + most-recent, plus arXiv), 5 open-access full texts read, 9 journal-wide volume probes. Evidence types: both 59, measured 53, unspecified 58, simulation 50.*

## 1. The catalog claim under test

> VLA and world models report average latencies of tens to a hundred-plus ms, while safety-critical actuators need <=10 ms hard deadlines. GPU/NPU schedulers produce stochastic tail spikes. Proposed fix: distil neural representations into low-order, provably stable models that run within guaranteed time budgets.

### Verdicts (computed from the evidence below)

| Claim | Verdict | Evidence |
|---|---|---|
| Physical-AI papers report average, not worst-case, latency | **CONFIRMED** | Of 8 abstracts stating a latency in ms, 12.5% mention tail, worst-case, jitter or deadline statistics. Median stated latency: 90.0 ms. 20.0% of stated values are <= 10 ms. |
| Foundation-model robotics lacks safety and timing guarantees | **CONFIRMED** | In 161 VLA/world-model/foundation/diffusion-policy abstracts: 7.5% mention a safety mechanism (CBF, Simplex, shield, reachability, formal), 0.6% report tail/worst-case timing, 0.0% involve an MCU/real-time core, and 17.4% describe hierarchical/dual-rate designs. Journal-wide: 82 foundation/world-model x safety-guarantee papers vs. 3015 VLA papers. |
| '50-100 ms average' and '300 ms spikes' characterise the field | **NOT TESTABLE FROM ABSTRACTS** | Only 8 abstracts state a latency in ms at all (median 90.0 ms), which is consistent with the catalog's range but too few to confirm it. Tail spikes are almost never reported in abstracts, which is the gap itself, so E-H2 measures them directly. |

## 2. Measured evidence

### 2.1 Journal-wide volume probes (Semantic Scholar bulk-search totals)

| Probe | Papers | Query |
|---|---:|---|
| `vla_all` | 3015 | `("vision-language-action" | "VLA model" | "VLA models")` |
| `vla_x_latency` | 1355 | `("vision-language-action" | "VLA") + (latency | "inference speed" | "real-time" | Hz)` |
| `vla_x_worst_case` | 39 | `("vision-language-action" | "VLA" | "world model" | "foundation model") + robot + ("worst-case" | "tail latency" | WCET | "deadline" | jitter)` |
| `dnn_wcet` | 190 | `("deep neural network" | "neural network" | DNN) + ("worst-case execution time" | WCET | "timing analysis" | "timing predictability")` |
| `gpu_timing_predictability` | 515 | `(GPU | "Jetson") + ("worst-case" | "timing predictability" | "real-time scheduling" | "response time analysis")` |
| `learned_policy_runtime_assurance` | 1957 | `("runtime assurance" | "run-time assurance" | Simplex | "safety filter" | "control barrier function") + ("learned" | "neural network" | "reinforcement learning" | "foundation model")` |
| `world_model_x_safety_guarantee` | 82 | `("world model" | "foundation model" | "vision-language-action") + ("safety guarantee" | "provably safe" | "formal verification" | "control barrier")` |
| `distillation_to_low_order` | 208 | `("neural network" | "policy") + (distillation | distill) + ("linear" | Koopman | "state-space" | polynomial) + (control | controller)` |
| `pwcet_evt` | 162 | `("probabilistic worst-case" | pWCET | "extreme value theory") + (timing | "execution time")` |

### 2.2 Quantitative claims extracted from abstracts

| Model type | n | median stated ms | median stated Hz | tail/worst-case reported | safety mechanism | hierarchical |
|---|---:|---:|---:|---:|---:|---:|
| vla | 77 | 143.5 | 54.0 | 0.0% | 3.9% | 22.1% |
| world_model | 67 | 80.0 | 43.0 | 1.5% | 10.4% | 13.4% |
| foundation_llm | 60 | 293.5 | 36.0 | 0.0% | 5.0% | 21.7% |
| rl_policy | 41 | - | - | 0.0% | 41.5% | 9.8% |
| dnn_generic | 32 | - | - | 9.4% | 53.1% | 0.0% |
| diffusion_policy | 18 | - | 31.75 | 0.0% | 5.6% | 11.1% |
| mpc | 6 | - | - | 0.0% | 50.0% | 16.7% |

- Hardware mentioned: jetson_edge (17), gpu_datacenter (10), fpga (2), mcu_rt_core (1)
- Safety mechanisms mentioned: cbf (31), safety_filter (13), simplex_rta (12), reachability (8), formal (3)

Publication years in corpus: 2015: 3, 2017: 2, 2018: 1, 2019: 6, 2020: 7, 2021: 6, 2022: 6, 2023: 7, 2024: 18, 2025: 41, 2026: 121

## 3. Prior art the catalog must account for

- Simplex architecture and runtime assurance (Sha 2001; ASTM F3269 runtime assurance for UAS): verified fallback controller + switching logic.
- Control barrier function safety filters (Ames et al.), predictive safety filters, and Hamilton-Jacobi reachability shields.
- Hierarchical robot foundation models already decouple slow VLA reasoning (~1-10 Hz) from faster action decoders or low-level controllers (dual-system designs).
- Measurement-based probabilistic WCET with extreme value theory (MBPTA), and GPU timing-predictability studies on embedded SoCs.
- Koopman, linear and state-space surrogate distillation of learned dynamics for MPC.

## 4. Contradictions: claims vs. physical measurement

### Mean latency vs. hard deadline

Robot-learning abstracts report mean or typical latency. Certification needs bounds at 10^-6-10^-9 exceedance. Section 2 measures how rarely tail or worst-case latency is reported at all.

### The VLA should not be in the hard loop

If the deterministic inner loop (MPC/CBF on a real-time core) owns actuation, VLA tail spikes degrade task performance, not safety. The engineering question shifts from 'make the VLA deterministic' to 'make the interface tolerate arbitrary VLA staleness'.

### Distillation removes expressiveness

A low-order surrogate fast enough for 1 kHz control may not capture contact-rich dynamics. Safety then depends on the surrogate's validity region, which needs runtime monitoring (model-mismatch detector) or a conservative CBF margin.

## 5. Saturated depth gaps vs. genuinely neglected opportunities

- **Saturated:** VLA capability scaling, and mean-latency speed-ups (quantisation, action chunking, speculative decoding).
- **Depth gap:** hierarchical/dual-rate architectures are increasingly common, but their timing claims are average-case.
- **Neglected:** tail-latency measurement on embedded SoCs under interference, pWCET validation for DNN pipelines, and runtime assurance wrapped around foundation-model policies.
- **Reframe:** keep the VLA out of the hard real-time loop and certify the interface (staleness tolerance), not the network.

## 6. Falsifiable hypotheses

### E-H1
- **Hypothesis:** A three-tier stack (VLA at 2-10 Hz on GPU -> distilled linear/Koopman MPC at 500-1,000 Hz on a real-time core -> CBF filter on a lockstep MCU) keeps zero safety-constraint violations under injected VLA delays up to 500 ms, with task success degraded by less than 15%.
- **Falsified if:** Any constraint violation in >=10^4 episodes with injected delays, or task success drops by more than 30% at a 300 ms median injected delay.

### E-H2
- **Hypothesis:** On an embedded GPU SoC under co-runner memory contention, DNN inference p99.9999 latency is >=5x the median. Static-shape compilation plus memory-bandwidth partitioning brings it under 1.5x.
- **Falsified if:** Over 10^7 inferences, the p99.9999/median ratio stays below 2x without mitigation, so the tail problem is overstated for that SoC class, or stays above 3x with mitigation.

### E-H3
- **Hypothesis:** An MBPTA/EVT pWCET estimate derived from 10^6 samples bounds the observed maximum over a further 10^8 samples at 10^-9 exceedance.
- **Falsified if:** The observed maximum in the validation set exceeds the EVT bound, which happens when the timing behaviour violates i.i.d. or EVT assumptions.

The full experimental protocol is in [`protocol.md`](protocol.md).

## Appendix: most-cited papers in corpus

- 2025: GR00T N1: An Open Foundation Model for Generalist Humanoid Robots (arXiv.org, 1741 cit., [arXiv:2503.14734](https://arxiv.org/abs/2503.14734), evidence: both)
- 2025: V-JEPA 2: Self-Supervised Video Models Enable Understanding, Prediction and Planning (arXiv.org, 1037 cit., [arXiv:2506.09985](https://arxiv.org/abs/2506.09985), evidence: measured)
- 2019: End-to-End Safe Reinforcement Learning through Barrier Functions for Safety-Critical Continuous Control Tasks (AAAI Conference on Artificial Intelligence, 892 cit., [arXiv:1903.08792](https://arxiv.org/abs/1903.08792), evidence: simulation)
- 2025: FAST: Efficient Action Tokenization for Vision-Language-Action Models (Robotics, 840 cit., [arXiv:2501.09747](https://arxiv.org/abs/2501.09747), evidence: unspecified)
- 2026: World Action Models are Zero-shot Policies (arXiv.org, 604 cit., [arXiv:2602.15922](https://arxiv.org/abs/2602.15922), evidence: both)
- 2025: UniVLA: Learning to Act Anywhere with Task-centric Latent Actions (Robotics, 555 cit., [arXiv:2505.06111](https://arxiv.org/abs/2505.06111), evidence: unspecified)
- 2023: NoMaD: Goal Masked Diffusion Policies for Navigation and Exploration (IEEE International Conference on Robotics and Automation, 476 cit., [arXiv:2310.07896](https://arxiv.org/abs/2310.07896), evidence: measured)
- 2024: DiffusionDrive: Truncated Diffusion Model for End-to-End Autonomous Driving (Computer Vision and Pattern Recognition, 470 cit., [arXiv:2411.15139](https://arxiv.org/abs/2411.15139), evidence: simulation)
- 2023: Foundation models in robotics: Applications, challenges, and the future (Int. J. Robotics Res., 469 cit., [arXiv:2312.07843](https://arxiv.org/abs/2312.07843), evidence: unspecified)
- 2026: Cosmos Policy: Fine-Tuning Video Models for Visuomotor Control and Planning (International Conference on Learning Representations, 445 cit., [arXiv:2601.16163](https://arxiv.org/abs/2601.16163), evidence: both)
- 2024: Latent Action Pretraining from Videos (International Conference on Learning Representations, 424 cit., [arXiv:2410.11758](https://arxiv.org/abs/2410.11758), evidence: measured)
- 2026: Causal World Modeling for Robot Control (Robotics, 422 cit., [arXiv:2601.21998](https://arxiv.org/abs/2601.21998), evidence: both)
- 2025: Motus: A Unified Latent Action World Model (Computer Vision and Pattern Recognition, 368 cit., [arXiv:2512.13030](https://arxiv.org/abs/2512.13030), evidence: both)
- 2020: Learning Control Barrier Functions from Expert Demonstrations (IEEE Conference on Decision and Control, 305 cit., [arXiv:2004.03315](https://arxiv.org/abs/2004.03315), evidence: simulation)
- 2025: Reactive Diffusion Policy: Slow-Fast Visual-Tactile Policy Learning for Contact-Rich Manipulation (Robotics, 290 cit., [arXiv:2503.02881](https://arxiv.org/abs/2503.02881), evidence: simulation)
- 2025: DreamVLA: A Vision-Language-Action Model Dreamed with Comprehensive World Knowledge (Neural Information Processing Systems, 284 cit., [arXiv:2507.04447](https://arxiv.org/abs/2507.04447), evidence: both)
- 2024: Consistency Policy: Accelerated Visuomotor Policies via Consistency Distillation (Robotics: Science and Systems Conference, 266 cit., [arXiv:2405.07503](https://arxiv.org/abs/2405.07503), evidence: both)
- 2017: A Hierarchical Human-Robot Interaction-Planning Framework for Task Allocation in Collaborative Industrial Assembly Processes (IEEE Robotics and Automation Letters, 244 cit., [doi:10.1109/LRA.2016.2535907](https://doi.org/10.1109/LRA.2016.2535907), evidence: unspecified)
- 2022: SSD-LM: Semi-autoregressive Simplex-based Diffusion Language Model for Text Generation and Modular Control (Annual Meeting of the Association for Computational Linguistics, 244 cit., [arXiv:2210.17432](https://arxiv.org/abs/2210.17432), evidence: unspecified)
- 2025: Steering Your Diffusion Policy with Latent Space Reinforcement Learning (arXiv.org, 236 cit., [arXiv:2506.15799](https://arxiv.org/abs/2506.15799), evidence: both)
- 2022: Masked World Models for Visual Control (Conference on Robot Learning, 235 cit., [arXiv:2206.14244](https://arxiv.org/abs/2206.14244), evidence: measured)
- 2025: DreamGen: Unlocking Generalization in Robot Learning through Video World Models (-, 216 cit., [arXiv:2505.12705](https://arxiv.org/abs/2505.12705), evidence: measured)
- 2024: Personalizing Reinforcement Learning from Human Feedback with Variational Preference Learning (Neural Information Processing Systems, 206 cit., [arXiv:2408.10075](https://arxiv.org/abs/2408.10075), evidence: simulation)
- 2023: BarrierNet: Differentiable Control Barrier Functions for Learning of Safe Robot Control (IEEE Transactions on robotics, 204 cit., [doi:10.1109/TRO.2023.3249564](https://doi.org/10.1109/TRO.2023.3249564), evidence: unspecified)
- 2025: ThinkAct: Vision-Language-Action Reasoning via Reinforced Visual Latent Planning (Neural Information Processing Systems, 196 cit., [arXiv:2507.16815](https://arxiv.org/abs/2507.16815), evidence: unspecified)

## Method notes

Volume probes are Semantic Scholar bulk-search totals (title/abstract keyword match) and include residual keyword collisions. The corpus is relevance-filtered by regex. Quantitative claims are regex-extracted from abstracts, so they are approximate and biased toward papers that state numbers in the abstract. Evidence type (measured / simulation / both) is keyword-based. All raw records are in `data/edge_raw/`.
