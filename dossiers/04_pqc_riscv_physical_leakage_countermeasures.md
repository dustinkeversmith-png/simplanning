# PQC on RISC-V: Physical Leakage & Countermeasures: Deep Edge-Case Dossier

*Generated 2026-11-05 by `deep_edge_dossier.py`. Corpus: 238 relevant papers (from 242 retrieved; Semantic Scholar most-cited + most-recent, plus arXiv), 5 open-access full texts read, 9 journal-wide volume probes. Evidence types: measured 79, unspecified 106, both 31, simulation 22.*

## 1. The catalog claim under test

> Masking for ML-KEM/ML-DSA is proven against idealised leakage models. Real RISC-V micro-architecture (forwarding, register reuse, bus glitches) breaks the independence assumptions, so masked code leaks in <10,000 traces. Proposed fix: co-designed, formally verified RISC-V extensions with stochastic clocking or self-timed logic.

### Verdicts (computed from the evidence below)

| Claim | Verdict | Evidence |
|---|---|---|
| Masking proofs use idealised models that real RISC-V micro-architecture violates | **PARTLY CONFIRMED** | Netlist-level verification of masked software on RISC-V already exists (Coco on Ibex, 2021), so the problem is known. Its application to full lattice PQC is thin: in the corpus, 93 lattice-PQC physical-security papers, of which 4.3% involve RISC-V (ARM 49.5%) and 12.9% involve formal verification or proofs. Journal-wide: 24 RISC-V vs. 159 ARM/Cortex-M papers. |
| Masked implementations leak keys in <10,000 traces | **PARTLY CONFIRMED** | 5 attack abstracts on masked lattice code state trace counts: median 6000.0, minimum 9.0; 60.0% are under 10k. The highest masking order reported broken is 3. These results come mostly from ARM targets, and RISC-V-silicon evidence is sparse. |
| Stochastic clocking / asynchronous logic can decouple leakage by design | **OVERSTATED** | These are hiding countermeasures with no security proof. Hiding appears in 6.5% of lattice physical-security abstracts. It should be treated as a trace-count multiplier on top of verified masking (D-H3), not as a replacement. |

## 2. Measured evidence

### 2.1 Journal-wide volume probes (Semantic Scholar bulk-search totals)

| Probe | Papers | Query |
|---|---:|---|
| `kyber_side_channel` | 288 | `(Kyber | "ML-KEM" | CRYSTALS-Kyber) + ("side-channel" | "side channel" | "power analysis" | "electromagnetic")` |
| `kyber_masked` | 121 | `(Kyber | "ML-KEM") + (masking | masked)` |
| `pqc_riscv_side_channel` | 24 | `(Kyber | "ML-KEM" | Dilithium | "ML-DSA" | "post-quantum" | lattice) + "RISC-V" + ("side-channel" | "side channel" | leakage | "power analysis")` |
| `pqc_arm_side_channel` | 159 | `(Kyber | "ML-KEM" | Dilithium | "ML-DSA" | "post-quantum" | lattice) + ("Cortex-M4" | "Cortex-M" | ARM) + ("side-channel" | "side channel" | leakage)` |
| `pqc_fault` | 89 | `(Kyber | "ML-KEM" | Dilithium | "ML-DSA") + ("fault injection" | "fault attack" | glitch | "laser")` |
| `riscv_microarch_leakage` | 12 | `"RISC-V" + ("leakage model" | "micro-architectural leakage" | "microarchitectural leakage" | "glitch" | "transition leakage") + (masking | "side-channel")` |
| `masked_sw_formal_verif` | 192 | `(masked | masking) + ("formal verification" | "verified") + (software | netlist | processor) + ("side-channel" | leakage)` |
| `pqc_hiding_clock` | 1101 | `("post-quantum" | Kyber | lattice) + ("random delay" | "clock jitter" | "clock randomization" | shuffling | asynchronous | "dual-rail")` |
| `dl_sca_masked_kyber` | 36 | `(Kyber | "ML-KEM") + ("deep learning" | "neural network") + ("side-channel" | "side channel")` |

### 2.2 Quantitative claims extracted from abstracts

- Platforms: arm_cortex_m (92), riscv (81), fpga (31), asic_silicon (25), simulation_only (6)
- Schemes: kyber_mlkem (64), dilithium_mldsa (35), aes_classic (33), ntru_frodo (15), falcon (14), saber (11), sphincs (6)
- Attack classes: power (104), dl_profiled (52), timing (33), fault_generic (27), em (20), fault_glitch (7), template (7), rowhammer (4), fault_em (2)
- Lattice-PQC subset (93): 82 attack and 56 countermeasure papers. Platforms: RISC-V 4.3%, ARM 49.5%, FPGA 8.6%, ASIC/silicon 9.7%. TVLA 14.0%, formal 12.9%, hiding 6.5%.
- RISC-V lattice papers (4): masked 100.0%, formal verification 0.0%, fault attacks 0.0%.

Publication years in corpus: 2018: 5, 2019: 9, 2020: 9, 2021: 18, 2022: 26, 2023: 27, 2024: 18, 2025: 22, 2026: 104

## 3. Prior art the catalog must account for

- Masked Kyber on Cortex-M4: first- and higher-order (Bos et al., TCHES 2021; Heinz et al., TCHES 2022).
- Deep-learning attacks on masked Kyber, including a fifth-order implementation, via message-encoding leakage (Dubrova, Ngo, Gartner and colleagues, 2022-2023).
- Formal verification of masked *software* against the gate-level netlist of an open RISC-V core: Coco (Gigerl et al., USENIX Security 2021, Ibex). This is direct prior art for 'verify against real micro-architecture'. The gap is scaling it to full ML-KEM decapsulation.
- Hardware-level leakage verification and simulation: PROLEAD, SILVER, maskVerif. Leakage-aware code rewriting: ROSITA (Cortex-M0).
- FIPS 203/204 (Aug 2024) final. FIPS 204 recommends hedged signing.

## 4. Contradictions: claims vs. physical measurement

### Proof model vs. silicon

Probing-model proofs assume each share leaks independently. Register overwrites, pipeline forwarding and bus glitches combine shares in one leakage sample. Netlist-level verifiers exist (Coco) but have been applied to small gadgets, not full PQC.

### Hiding is not decoupling

Random clock jitter, random delays and self-timed or asynchronous logic are hiding countermeasures. They raise the attacker's trace count, but they are defeated by alignment, preprocessing or deep learning and come with no proof. Dual-rail logic has imbalance leakage. 'Decoupled by design' needs provable masking, with hiding only as a cost multiplier on top.

### ARM-centric evidence

Most masked-PQC attack and defence work targets Cortex-M4 (the pqm4 ecosystem). Real-silicon RISC-V results are a small minority, so whether Cortex-M lessons transfer to RISC-V is mostly untested (platform shares in Section 2).

### The <10k-trace claim

The catalog's '<10,000 traces' figure is checked against the trace counts extracted from attack abstracts in Section 2. Profiled single- and few-trace attacks exist, so for unprotected or weakly masked code the bound is loose, not tight.

## 5. Full-text reading (open-access PDFs, PyMuPDF)

**Sapphire: A Configurable Crypto-Processor for Post-Quantum Lattice-based Protocols** (2019, 262 citations, full-text evidence type: both)

> Eﬃcient sampling, with a SHA-3-based PRNG, provides two orders of magnitude energy savings; a single-port RAM-based number theoretic transform memory architecture is proposed, which provides 124k-gate area savings; while a low-power modular arithmetic unit accelerates polynomial computations.

> Sapphire can be programmed with custom instructions for polynomial arithmetic and sampling, and it is coupled with a low-power RISC-V micro-processor to demonstrate NIST Round 2 lattice-based CCA-secure key encapsulation and signature protocols Frodo, NewHope, qTESLA, CRYSTALS-Kyber and CRYSTALS-Dilithium, achieving up to an order of magnitude improvement in performance and energyeﬃciency compared to state-of-the-art hardware implementations.

> Most of the hardware implementations focus on FPGA demonstration in order to support reconﬁgurability of lattice parameters, which is especially important for a fast evolving ﬁeld like arXiv:1910.07557v2 [cs.CR] 25 Oct 2019 2 Sapphire: A Conﬁgurable Lattice Crypto-Processor lattice-based cryptography, while existing ASIC implementations either lack conﬁgurability or have power and area overheads.

*Stated limitation:* "However, high computational complexity of these algorithms makes it challenging to implement lattice-based protocols on low-power embedded devices."

**MaskedNet: The First Hardware Inference Engine Aiming Power Side-Channel Protection** (2019, 110 citations, full-text evidence type: both)

> On a SAKURA-X FPGA board, experiments show that the ﬁrst-order DPA attacks on the unprotected implementation can succeed with only 200 traces and our protection respectively increases the latency and area-cost by 2.8× and 2.3×.

> Green plot is the correlation trace for the correct 4-bit weight guess, which crosses the 99.99% conﬁdence threshold revealing the signiﬁcant leak.

> Fig. 1 shows that at the exact time instant where the targeted computation occurs, a signiﬁcant information leakage exists between the power measurements and the correct key guess.

*Stated limitation:* "Expanding side-channel analysis to Machine Learning Model extraction, however, is largely unexplored."

**Signature Correction Attack on Dilithium Signature Scheme** (2022, 49 citations, full-text evidence type: measured)

> Indeed, in recent years, numerous side-channel attacks e.g. [18], [19], [20], [21], [22], [23], [24], [25], [26], [27], [28], [29] and fault attacks e.g. [30], [31], [32], [33], [34], [35], [36], [37], [5], [38] have been demonstrated by the research community on PQC schemes.

> The exception is the recently introduced fault attack named QuantumHammer [30] which exploits the faulty signatures to recover secret key bits.

> In this work, we are the ﬁrst to demonstrate a fault attack on the randomized version of Dilithium in Round 3, which is also applicable to the deterministic version.

*Stated limitation:* "However, QuantumHammer works only on LUOV, a multivariate signature scheme eliminated in Round 3."

**An Improved Two-Step Attack on Lattice-Based Cryptography: A Case Study of Kyber** (2024, 11 citations, full-text evidence type: both)

> We deploy the reference implementations of Kyber-512, -768, and -1024 on an ARM Cortex-M4 target board and successfully recover s in approximately 9 ∼10 minutes with at most 15 power traces, using a Xeon Gold 6342-equipped machine for the attack.

> In 2020, Ravi et al. [4] used plaintext-checking (PC) oracle-based SCAs to recover the secret key of Kyber-512 with 2560 power traces according to the vulnerabilities in Fujisaki-Okamoto (FO) transform for the first time.

> The work in [6] deals with imperfect PC oracle SCAs by using the CPA attack twice to recover 60% secret key of Kyber-512 at the cost of about 1619 power traces, but there are still 40% error coefficients.

*Stated limitation:* "In contrast, Kendall’s tau is a non-parametric measure of association that quantifies the degree of concordance between the rankings of two variables, indicating whether their values are consistently ranked together [10]."

**MAMBO-V: Dynamic Side-Channel Leakage Analysis on RISC-V** (2023, 8 citations, full-text evidence type: both)

> Keywords: RISC-V· Side-channel attacks · Dynamic binary instrumentation · Software security. 1 Introduction Executing workloads in cloud environments with shared hardware resources is becoming more and more important, promising great flexibility and scalability.

> However, the new compiler backends and different instruction set of RISC–V may re-introduce leakage previously fixed at source level [3,10].

> In addition, there is ongoing work on assemblylevel implementations of cryptographic primitives, which are carefully optimized to fully utilize the underlying hardware to achieve best performance [44], but may have subtle leakages.

*Stated limitation:* "From a security viewpoint, however, this trend comes with a number of challenges, as shown by manifold examples of attacks that exploit microarchitectural side-channels in cloud systems [21,53,22]. arXiv:2305.00584v2 [cs.CR] 27 Sep 2023 2 J."


## 6. Limitation and contradiction sentences from abstracts

- (2026, [doi:10.1145/3847162.3849710](https://doi.org/10.1145/3847162.3849710)) "However, side-channel analysis, which exploits analog leakage from electronic devices, has already broken several implementations."
- (2026, [doi:10.1145/3847162.3849236](https://doi.org/10.1145/3847162.3849236)) "In recent years, neural networks have become the default tool for this task, yet it remains unclear whether such complex models are actually necessary."
- (2026, [doi:10.1145/3847162.3849233](https://doi.org/10.1145/3847162.3849233)) "Compiler optimizations affect the binary code executed by cryptographic software, yet their impact on side-channel leakage remains poorly understood."
- (2026, [doi:10.1145/3847162.3849233](https://doi.org/10.1145/3847162.3849233)) "Prior work has been limited to comparing optimization levels (e.g., -01, -02, and -03), leaving the security implications of individual optimization flags largely unexplored."
- (2026, [doi:10.62056/a6ksa66bm](https://doi.org/10.62056/a6ksa66bm)) "Hardware architectures like FPGAs successfully mitigate the severe performance bottlenecks of HQC software deployments."
- (2026, [doi:10.62056/a6ksa66bm](https://doi.org/10.62056/a6ksa66bm)) "However, their physical security remains largely unexplored."
- (2026, [doi:10.3389/fcomp.2026.1869476](https://doi.org/10.3389/fcomp.2026.1869476)) "However, these new algorithms are susceptible to physical attacks, such as side-channel attacks, and current testing infrastructures to assess their resistance to physical attacks typically sacrifice quality for run time to cope with the high computational costs."
- (2026, [arXiv:2610.07820](https://arxiv.org/abs/2610.07820)) "The results demonstrate a practical acceleration-security tradeoff for RBLWE on off-the-shelf microcontrollers and reusable architecture-aware techniques for lightweight post-quantum implementations."
- (2026, [doi:10.55248/gengpi.07.0926.3110](https://doi.org/10.55248/gengpi.07.0926.3110)) "However, transitioning PQC algorithms to resource-constrained IoT edge devices introduces severe hardware overheads in energy consumption, memory footprint, operational latency, and vulnerability to Physical Side-Channel Attacks (SCA) and Fault Injection Attacks (FIA)."
- (2026, [arXiv:2609.28226](https://arxiv.org/abs/2609.28226)) "Cryptanalytic settings, however, often come with additional probabilistic advice over the candidate space."
- (2026, [doi:10.1186/s42400-026-00653-9](https://doi.org/10.1186/s42400-026-00653-9)) "However, the side-channel security of this decoding scheme has not been adequately studied in the latest BIKE reference implementation."
- (2026, [doi:10.46586/tches.v2026.i4.890-916](https://doi.org/10.46586/tches.v2026.i4.890-916)) "However, the Karatsuba polynomial multiplication in the latest HQC specifications has not been thoroughly analyzed."
- (2026, [doi:10.46586/tches.v2026.i4.549-574](https://doi.org/10.46586/tches.v2026.i4.549-574)) "In particular, several papers have looked into masking FrodoKEM, and, like for various other lattice-based cryptosystems, identified the Gaussian sampling operation as a major bottleneck."
- (2026, [doi:10.46586/tches.v2026.i4.549-574](https://doi.org/10.46586/tches.v2026.i4.549-574)) "Eid et al. also choose the Kogge–Stone adder as the basis for their comparison circuit.In this paper, we provide an extensive analysis of the choices and trade-offs involved in masked CDT-based sampling, and propose several optimizations that further improve upon these previous works by a considerable margin."

## 7. Saturated depth gaps vs. genuinely neglected opportunities

- **Saturated:** attacks on unprotected or first-order-masked Kyber on Cortex-M4, and DL profiled attacks on public datasets.
- **Depth gap:** masking-proof vs. micro-architecture mismatch is known and tools exist (Coco, PROLEAD), but they have not scaled to full ML-KEM/ML-DSA.
- **Neglected:** RISC-V *silicon* (not FPGA) leakage characterisation for PQC, combined SCA+FI on masked RISC-V code, and quantified hiding-vs-DL-alignment trade-offs.
- **Reframe:** 'decoupled by design' should mean netlist-verified masking. Clock randomisation is a cost multiplier, not a guarantee.

## 8. Falsifiable hypotheses

### D-H1
- **Hypothesis:** A first-order masked ML-KEM decapsulation that passes a probing-model verifier but has NOT been verified at netlist level shows first-order TVLA leakage (|t| > 4.5) within 10^5 traces on real RISC-V silicon, caused by register-overwrite and forwarding transitions.
- **Falsified if:** No first-order leakage at 10^6 traces on two distinct RISC-V silicon targets (e.g., GD32VF103 Bumblebee and FE310 E31).

### D-H2
- **Hypothesis:** Netlist-level verification (Coco-style) scales to the full ML-KEM decapsulation critical path (masked decode/compare/A2B) on Ibex within 48 h of compute, and the verified code shows no first-order leakage at 10^6 traces on Ibex-on-FPGA and Ibex-based silicon.
- **Falsified if:** Verification fails to terminate in 7 days, or verified code still leaks at |t| > 4.5 (leakage outside the netlist model, e.g., coupling or power-network effects).

### D-H3
- **Hypothesis:** Clock randomisation or jitter raises DL-profiled attack trace counts by at most about 10x against an attacker with alignment preprocessing. It cannot replace masking.
- **Falsified if:** With jitter enabled, DL attacks with state-of-the-art alignment fail at 100x the traces needed without jitter.

The full experimental protocol is in [`ACTIONABLE_LAB_PROTOCOLS.md`](../ACTIONABLE_LAB_PROTOCOLS.md).

## Appendix: most-cited papers in corpus

- 2019: Sapphire: A Configurable Crypto-Processor for Post-Quantum Lattice-based Protocols (IACR Trans. Cryptogr. Hardw. Embed. Syst., 262 cit., [arXiv:1910.07557](https://arxiv.org/abs/1910.07557), evidence: measured)
- 2022: Magnifying Side-Channel Leakage of Lattice-Based Cryptosystems With Chosen Ciphertexts: The Case Study of Kyber (IEEE transactions on computers, 139 cit., [doi:10.1109/tc.2021.3122997](https://doi.org/10.1109/tc.2021.3122997), evidence: measured)
- 2021: Masking Kyber: First- and Higher-Order Implementations (IACR Cryptology ePrint Archive, 138 cit., [doi:10.46586/tches.v2021.i4.173-214](https://doi.org/10.46586/tches.v2021.i4.173-214), evidence: measured)
- 2023: Side-channel and Fault-injection attacks over Lattice-based Post-quantum Schemes (Kyber, Dilithium): Survey and New Results (IACR Cryptology ePrint Archive, 136 cit., [doi:10.1145/3603170](https://doi.org/10.1145/3603170), evidence: measured)
- 2021: Curse of Re-encryption: A Generic Power/EM Analysis on Post-Quantum KEMs (IACR Cryptology ePrint Archive, 128 cit., [doi:10.46586/tches.v2022.i1.296-322](https://doi.org/10.46586/tches.v2022.i1.296-322), evidence: measured)
- 2020: Tight adaptive reprogramming in the QROM (IACR Cryptology ePrint Archive, 123 cit., [arXiv:2010.15103](https://arxiv.org/abs/2010.15103), evidence: unspecified)
- 2018: Data Oblivious ISA Extensions for Side Channel-Resistant and High Performance Computing (IACR Cryptology ePrint Archive, 112 cit., [doi:10.14722/ndss.2019.23061](https://doi.org/10.14722/ndss.2019.23061), evidence: measured)
- 2019: MaskedNet: The First Hardware Inference Engine Aiming Power Side-Channel Protection (IEEE International Symposium on Hardware Oriented Security and Trust, 110 cit., [arXiv:1910.13063](https://arxiv.org/abs/1910.13063), evidence: unspecified)
- 2021: A Side-Channel-Resistant Implementation of SABER (IACR Cryptology ePrint Archive, 105 cit., [doi:10.1145/3429983](https://doi.org/10.1145/3429983), evidence: both)
- 2018: Differential Fault Attacks on Deterministic Lattice Signatures (IACR Cryptology ePrint Archive, 101 cit., [doi:10.13154/tches.v2018.i3.21-43](https://doi.org/10.13154/tches.v2018.i3.21-43), evidence: measured)
- 2023: Breaking a Fifth-Order Masked Implementation of CRYSTALS-Kyber by Copy-Paste (IACR Cryptology ePrint Archive, 98 cit., [doi:10.1145/3591866.3593072](https://doi.org/10.1145/3591866.3593072), evidence: unspecified)
- 2021: Masked Accelerators and Instruction Set Extensions for Post-Quantum Cryptography (IACR Cryptology ePrint Archive, 98 cit., [doi:10.46586/tches.v2022.i1.414-460](https://doi.org/10.46586/tches.v2022.i1.414-460), evidence: unspecified)
- 2021: Chosen Ciphertext k-Trace Attacks on Masked CCA2 Secure Kyber (IACR Cryptology ePrint Archive, 93 cit., [doi:10.46586/tches.v2021.i4.88-113](https://doi.org/10.46586/tches.v2021.i4.88-113), evidence: unspecified)
- 2025: A Practical Performance Benchmark of Post-Quantum Cryptography Across Heterogeneous Computing Environments (Cryptogr., 91 cit., [doi:10.3390/cryptography9020032](https://doi.org/10.3390/cryptography9020032), evidence: both)
- 2020: Single-Trace Attacks on Message Encoding in Lattice-Based KEMs (IEEE Access, 89 cit., [doi:10.1109/ACCESS.2020.3029521](https://doi.org/10.1109/ACCESS.2020.3029521), evidence: measured)
- 2022: Side-channel Analysis of Lattice-based Post-quantum Cryptography: Exploiting Polynomial Multiplication (IACR Cryptology ePrint Archive, 83 cit., [doi:10.1145/3569420](https://doi.org/10.1145/3569420), evidence: unspecified)
- 2022: Bitslicing Arithmetic/Boolean Masking Conversions for Fun and Profit with Application to Lattice-Based KEMs (IACR Cryptology ePrint Archive, 81 cit., [doi:10.46586/tches.v2022.i4.553-588](https://doi.org/10.46586/tches.v2022.i4.553-588), evidence: unspecified)
- 2021: FALCON Down: Breaking FALCON Post-Quantum Signature Scheme through Side-Channel Attacks (Design Automation Conference, 80 cit., [doi:10.1109/dac18074.2021.9586131](https://doi.org/10.1109/dac18074.2021.9586131), evidence: measured)
- 2020: Single-Trace Attacks on Keccak (IACR Cryptology ePrint Archive, 75 cit., [doi:10.46586/TCHES.V2020.I3.243-268](https://doi.org/10.46586/TCHES.V2020.I3.243-268), evidence: both)
- 2021: Attacking and Defending Masked Polynomial Comparison for Lattice-Based Cryptography (IACR Cryptology ePrint Archive, 74 cit., [doi:10.46586/tches.v2021.i3.334-359](https://doi.org/10.46586/tches.v2021.i3.334-359), evidence: unspecified)
- 2022: When Frodo Flips: End-to-End Key Recovery on FrodoKEM via Rowhammer (IACR Cryptology ePrint Archive, 70 cit., [doi:10.1145/3548606.3560673](https://doi.org/10.1145/3548606.3560673), evidence: measured)
- 2020: FPGA-based SPHINCS+ Implementations: Mind the Glitch (Euromicro Symposium on Digital Systems Design, 66 cit., [doi:10.1109/DSD51259.2020.00046](https://doi.org/10.1109/DSD51259.2020.00046), evidence: measured)
- 2024: Experimental Integration of Quantum Key Distribution and Post‐Quantum Cryptography in a Hybrid Quantum‐Safe Cryptosystem (Advanced Quantum Technologies, 66 cit., [doi:10.1002/qute.202300304](https://doi.org/10.1002/qute.202300304), evidence: measured)
- 2022: Don't Reject This: Key-Recovery Timing Attacks Due to Rejection-Sampling in HQC and BIKE (IACR Trans. Cryptogr. Hardw. Embed. Syst., 66 cit., [doi:10.46586/tches.v2022.i3.223-263](https://doi.org/10.46586/tches.v2022.i3.223-263), evidence: measured)
- 2019: Timing Attacks on Error Correcting Codes in Post-Quantum Schemes (TIS@CCS, 66 cit., [doi:10.1145/3338467.3358948](https://doi.org/10.1145/3338467.3358948), evidence: measured)

## Method notes

Volume probes are Semantic Scholar bulk-search totals (title/abstract keyword match) and include residual keyword collisions. The corpus is relevance-filtered by regex. Quantitative claims are regex-extracted from abstracts, so they are approximate and biased toward papers that state numbers in the abstract. Evidence type (measured / simulation / both) is keyword-based. All raw records are in `data/edge_raw/`.
