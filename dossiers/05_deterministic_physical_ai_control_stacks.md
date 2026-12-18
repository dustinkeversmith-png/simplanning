# Deterministic Physical AI Control Stacks: Deep Edge-Case Dossier

*Generated 2026-11-05 by `deep_edge_dossier.py`. Corpus: 220 relevant papers (from 271 retrieved; Semantic Scholar most-cited + most-recent, plus arXiv), 5 open-access full texts read, 9 journal-wide volume probes. Evidence types: both 59, measured 53, unspecified 58, simulation 50.*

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

## 5. Full-text reading (open-access PDFs, PyMuPDF)

**Knowledge Insulating Vision-Language-Action Models: Train Fast, Run Fast, Generalize Better** (2025, 188 citations, full-text evidence type: both)

> Consequently, the robotics community has developed architectures that are particularly well-suited to the demands of real-time continuous control [54, 11, 45, 55, 7, 32, 6, 8, 25, 22].

> As a result, modern autoregressive VLAs typically run at control frequencies lower than 2Hz [37], making them impractical for many high-frequency tasks.

> In cases where flow-matching is used for action prediction the loss is LFLOW-VLA(θ) = ED,τ,ω h ∥ω −a1:H −f a(aτ,ω 1:H)∥2 i . (3) 4 4 Problems with standard VLA recipes In Fig. 2, we visualize problems with current recipes for training VLAs.

*Stated limitation:* "However, the constraints of real-time control are often at odds with the design of VLMs: the most powerful VLMs have tens or hundreds of billions of parameters, presenting an obstacle to real-time inference, and operate on discrete tokens rather than the continuous-valued outputs that are required for controlling robots."

**VLA-Cache: Efficient Vision-Language-Action Manipulation via Adaptive Token Caching** (2025, 118 citations, full-text evidence type: both)

> Extensive experiments on two simulation platforms (LIBERO and SIMPLER) and a real-world robotic system demonstrate that VLA-Cache achieves up to 1.7× speedup in CUDA latency and a 15% increase in control frequency, with negligible loss on task success rate.

> In ∗Corresponding author. 39th Conference on Neural Information Processing Systems (NeurIPS 2025). arXiv:2502.02175v2 [cs.RO] 21 Oct 2025 this paper, we step into the nature of VLA robotic manipulation that is intrinsically different from the VLM models.

> These two mechanisms together enable substantial reduction in decoding overhead, especially in large-scale language decoders (e.g., LLaMA [15], Gemma [16]), which typically dominate the compute cost in VLA systems.

*Stated limitation:* "However, their substantial computational cost poses a challenge for real-time robotic control, where rapid decision-making is essential."

**Training-Time Action Conditioning for Efficient Real-Time Chunking** (2025, 104 citations, full-text evidence type: both)

> The most closely related prior work is real-time chunking (RTC; [5]), which introduces an asynchronous execution framework that serves as a foundation for this work.

> Training-time RTC performs better than inferencetime RTC at inference delays of 2 or higher.

> We find that trainingtime RTC outperforms inference-time RTC at inference delays of 2 and higher — with the gap significantly widening as the delay increases.

*Stated limitation:* "However, this inpainting method introduces computational overhead that increases inference latency."

**CogVLA: Cognition-Aligned Vision-Language-Action Model via Instruction-Driven Routing & Sparsification** (2025, 94 citations, full-text evidence type: both)

> Existing sparsification strategies—such as Mixture-of-Depths, layer skipping, and early exit—fall short by neglecting the semantic coupling across vision-language-action modalities, ∗Corresponding author 39th Conference on Neural Information Processing Systems (NeurIPS 2025). arXiv:2508.21046v3 [cs.CV] 27 May 2026 and focusing narrowly on intra-LLM computation while overlooking end-to-end coherence from perception to control.

> For each timestep i ∈0, . . . , K −1, the atomic action vector ai ∈RD is produced token-by-token, with each token a(k) i conditioned on the preceding tokens and previously actions: ai = [a(1) i , a(2) i , · · · , a(D) i ]⊤, a(k) i = fAR([X, {aτ}τ<i, a(1:k−1) i ]) (2) This decoding necessitates K ×D forward passes, introducing latency from token-level dependencies. 3 Figure 2: Overview of CogVLA Framework.

> Given the dual-aggregation tokens and the corresponding task instruction at transformer layer l, denoted as Zl and tl respectively, LLM-FiLM performs a semantic-aware modulation as follows: fFP(Zl, tl) = Prune((1 + γLLM(tl)) ⊙Zl) + βLLM(tl)) Zl+1 = FFN(Self-Att(fFP(·))) + Zl (13) where γLLM(·) and βLLM(·) denote instruction-conditioned scaling and shifting functions, respectively, both implemented as lightweight MLPs.

*Stated limitation:* "As shown in Fig.(b) and Fig.(d), existing compression methods retain irrelevant inputs and fail to focus on instructionrelevant targets ."

**Vision-Language-Action (VLA) Models: Concepts, Progress, Applications and Challenges** (2025, 94 citations, full-text evidence type: both)

> Introduction Before Vision-Language-Action (VLA) models were developed, progress in robotics and artificial intelligence happened mostly in separate domains: vision systems that could acquire, interpret and recognize images [55, 87, 176], language systems that could understand and generate text [213, 177], and action systems that could control movement [60].

> These isolated systems worked well on their own, but struggled to work together and generalize to novel scenarios or adapt to the complexity and unpredictability of real-world challenges [57, 22].

> Meanwhile, action-based systems in robotics, relying heavily on hand-crafted policies or reinforcement learning [158], enabled specific behaviors like object manipulation but demanded painstaking engineering and failed to generalize beyond specifically designed scenarios [153].

*Stated limitation:* "Integrated perception, language, and action enable adaptive, generalizable embodied intelligence. els (LLMs), revolutionized text-based understanding and generation [28]; however, they remained restricted to processing arXiv:2505.04769v2 [cs.CV] 29 Jan 2026 language without the capability to perceive or reason about the physical world [98] (“Ripe apples in orchard” in Figure 1 exemplifies this limitation)."


## 6. Limitation and contradiction sentences from abstracts

- (2026, [arXiv:2602.06949](https://arxiv.org/abs/2602.06949)) "However, modeling these world dynamics, especially for dexterous robotics tasks, poses significant challenges due to limited data coverage and scarce action labels."
- (2026, [arXiv:2605.02881](https://arxiv.org/abs/2605.02881)) "Frontier models are closed, open-weight alternatives are tied to expensive hardware, reasoning-augmented policies pay prohibitive latency for their grounding, and fine-tuned success rates remain below the threshold for dependable use."
- (2026, [arXiv:2604.26694](https://arxiv.org/abs/2604.26694)) "We propose X-WAM, a Unified 4D World Model that unifies real-time robotic action execution and high-fidelity 4D world synthesis (video + 3D reconstruction) in a single framework, addressing the critical limitations of prior unified world models (e.g., UWM) that only model 2D pixel-space and fail to balance action efficiency and world modeling quality."
- (2026, [arXiv:2611.04522](https://arxiv.org/abs/2611.04522)) "Vision-Language-Action (VLA) models have achieved promising performance for generalized robotic manipulation, yet their reliance on expensive real-robot data remains a fundamental bottleneck."
- (2026, [arXiv:2611.04522](https://arxiv.org/abs/2611.04522)) "However, existing methods extract latent action representations that are entangled with scene-specific noise, diluting the transferred knowledge."
- (2026, [arXiv:2611.05376](https://arxiv.org/abs/2611.05376)) "Yet people still forget what they once knew, miss what they are not looking at, fail to find the right words, and face hard choices without the benefit of their own history, because the machine that could help stands outside the situation."
- (2026, [arXiv:2611.04492](https://arxiv.org/abs/2611.04492)) "However, many action-conditioned world models predict future observations in 2D image or video space without explicitly modeling the underlying 3D scene, making spatial consistency across viewpoints and over long-horizon interactions challenging."
- (2026, [arXiv:2611.04391](https://arxiv.org/abs/2611.04391)) "Across real-world tasks, H2RB substantially improves object transfer performance from 8.0 to 51.8 and enables skill transfer to score 62.7, in settings where co-train baselines totally fail to transfer human-demonstrated skills."
- (2026, [arXiv:2611.03103](https://arxiv.org/abs/2611.03103)) "While inference latency can affect task success in a constantly evolving physical world, the relationship between latency and task success rate remains poorly understood."
- (2026, [doi:10.1109/MCI.2026.3713292](https://doi.org/10.1109/MCI.2026.3713292)) "We find that high-dimensional sequential operations inside the synchronous control loop appear to be a key bottleneck within the surveyed models, potentially limiting real-time performance."
- (2026, [doi:10.1109/MCI.2026.3713292](https://doi.org/10.1109/MCI.2026.3713292)) "Our systematic comparison provides actionable deployment guidelines for robotics practitioners navigating the efficiency-expressiveness trade-off."
- (2026, [doi:10.1109/LRA.2026.3739025](https://doi.org/10.1109/LRA.2026.3739025)) "However, existing force-aware VLA models frequently exhibit limited capability in precise force tracking and rapid successive adjustments."
- (2026, [doi:10.1109/TCSI.2026.3732698](https://doi.org/10.1109/TCSI.2026.3732698)) "Vision-language-action (VLA) models have shown strong potential for robotic manipulation, yet deploying their diffusion-based action experts on edge platforms remains challenging due to the high inference latency, the overhead of real-time chunking (RTC), and the large memory footprint of model parameters and intermediate activations."
- (2026, [arXiv:2611.00455](https://arxiv.org/abs/2611.00455)) "However, existing tactile manipulation studies are often developed and evaluated within specific task settings, making it difficult to systematically compare how tactile information contributes under different interaction conditions."

## 7. Saturated depth gaps vs. genuinely neglected opportunities

- **Saturated:** VLA capability scaling, and mean-latency speed-ups (quantisation, action chunking, speculative decoding).
- **Depth gap:** hierarchical/dual-rate architectures are increasingly common, but their timing claims are average-case.
- **Neglected:** tail-latency measurement on embedded SoCs under interference, pWCET validation for DNN pipelines, and runtime assurance wrapped around foundation-model policies.
- **Reframe:** keep the VLA out of the hard real-time loop and certify the interface (staleness tolerance), not the network.

## 8. Falsifiable hypotheses

### E-H1
- **Hypothesis:** A three-tier stack (VLA at 2-10 Hz on GPU -> distilled linear/Koopman MPC at 500-1,000 Hz on a real-time core -> CBF filter on a lockstep MCU) keeps zero safety-constraint violations under injected VLA delays up to 500 ms, with task success degraded by less than 15%.
- **Falsified if:** Any constraint violation in >=10^4 episodes with injected delays, or task success drops by more than 30% at a 300 ms median injected delay.

### E-H2
- **Hypothesis:** On an embedded GPU SoC under co-runner memory contention, DNN inference p99.9999 latency is >=5x the median. Static-shape compilation plus memory-bandwidth partitioning brings it under 1.5x.
- **Falsified if:** Over 10^7 inferences, the p99.9999/median ratio stays below 2x without mitigation, so the tail problem is overstated for that SoC class, or stays above 3x with mitigation.

### E-H3
- **Hypothesis:** An MBPTA/EVT pWCET estimate derived from 10^6 samples bounds the observed maximum over a further 10^8 samples at 10^-9 exceedance.
- **Falsified if:** The observed maximum in the validation set exceeds the EVT bound, which happens when the timing behaviour violates i.i.d. or EVT assumptions.

The full experimental protocol is in [`ACTIONABLE_LAB_PROTOCOLS.md`](../ACTIONABLE_LAB_PROTOCOLS.md).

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
