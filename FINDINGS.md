# Findings Digest

*All findings in this repo on one page, as of 2026-12-18. Every bullet links to the document that holds the evidence. Sources: the Nov 2026 macro-landscape pass (275 preprints, 356 arXiv volume queries, 4 domains), the edge-case deep pass (5 paths, Semantic Scholar plus arXiv, abstract mining and open-access full text), and the physical-sciences pass (5 paths, 430 papers, OpenAlex/Crossref/arXiv).*

---

## 1. The one cross-cutting finding

Across all five domains, **the headline device or algorithm result is mature, but the system-level property that decides real-world impact has barely been measured.**

| Domain | Mature headline | Unmeasured deciding property |
|---|---|---|
| Climate materials | Radiative coolers with R_solar of 0.95 or more | Multi-year outdoor and humid-climate durability (longest outdoor test in any abstract: 6 months) |
| PFAS remediation | ">99% destruction" | Closed fluorine mass balance, including gas-phase CHF3/CF4 |
| Computing | Analog/Ising device speed-ups | End-to-end system energy against a fair GPU baseline at realistic problem size |
| Physical AI | VLA / world-model capability | Worst-case latency and safety envelope |
| Hardware security | Masking proofs for ML-KEM/ML-DSA | Leakage on real RISC-V silicon under micro-architectural effects |
| Energy systems | Device records (breakdown field, pump prototypes, new chemistries) | Long-duration, system-efficiency and reliability data (reported in 1-20% of abstracts) |

**What follows:** in every domain, the highest-leverage work is to measure that property honestly, then engineer against it. That framing runs through every path below.

---

## 2. Ranked research vectors

### 2.1 Macro vectors (4 original domains)

Priority = impact × feasibility (each 1-5) + data-derived white-space bonus (0-3). Full detail: [`syntheses/global-frontier-report.md`](syntheses/global-frontier-report.md).

| # | ID | Question (short) | Priority | Horizon | Deep-dive path |
|---:|---|---|---:|---|---|
| 1 | CLM-2 | Alkali near-critical water: >90% F⁻ recovery from short-chain PFAS with <1% as CF4/C2F6? | 23.0 | 1-3 yr | [pfas-mass-balance-mineralization](domains/climate-materials/paths/pfas-mass-balance-mineralization/) |
| 2 | SEC-1 | 2nd-order masked ML-KEM, verified on silicon-validated RISC-V leakage model, survives 10⁶-trace TVLA at <5× overhead? | 20.5 | 1-3 yr | [pqc-riscv-leakage](domains/hardware-security/paths/pqc-riscv-leakage/) |
| 3 | CMP-1 | Analog IMC beats same-node digital by ≥10× in *system* energy on transformer inference? | 20.0 | 1-3 yr | *open thread* |
| 4 | PAI-3 | Edge multimodal stack with certified ≤10 ms worst-case latency, miss rate ≤10⁻⁶? | 20.0 | 1-3 yr | [deterministic-control-stacks](domains/physical-ai/paths/deterministic-control-stacks/) |
| 5 | CLM-1 | Fluorine-free polymer cooler matches P(VdF-HFP) on optics and 3-yr durability? | 18.0 | 1-3 yr | [fluorine-free-radiative-cooling](domains/climate-materials/paths/fluorine-free-radiative-cooling/) |
| 6 | CMP-2 | p-bit/thermodynamic hardware: 100× lower energy per *effective* sample than GPU? | 15.7 | 3-7 yr | partly via [memristive-ising-optimization](domains/computing/paths/memristive-ising-optimization/) (B-H3) |
| 7 | CLM-3 | Fluoride-tolerant catalyst with real turnover on aliphatic C-F bonds? | 13.0 | 3-7 yr | *open thread* |
| 8 | SEC-2 | On-die spiking monitor <10 µW detects glitch/EM fault injection? | 13.0 | 1-3 yr | *open thread* |
| 9 | PAI-1 | Structure-preserving learned simulators stay bounded over 10⁴ contact-rich steps? | 12.5 | 1-3 yr | *open thread* |
| 10 | SEC-3 | RISC-V fault-tolerance extensions defeat single-fault key recovery on ML-DSA? | 12.5 | 3-5 yr | *open thread* |
| 11 | PAI-2 | Event-native perception-to-actuation <1 ms at 10× lower power? | 9.0 | 1-3 yr | *open thread* |
| 12 | CMP-3 | Analog net trained fully in situ with a local rule, within 2 pts of backprop? | 8.0 | 3-7 yr | *open thread* |

### 2.2 Physical-sciences vectors

Ranked by **viability-gap score** (0-5): how rarely abstracts report long-duration, system-efficiency and reliability metrics. Higher means more new information per measurement.

| # | ID | Hypothesis (short) | Gap score | Path |
|---:|---|---|---:|---|
| 1 | PDE-H1 | Photonic preconditioner cuts 2D Poisson iterations >3× with total energy below digital | 4.63 | [analog-photonic-pde-solvers](domains/computing/paths/analog-photonic-pde-solvers/) |
| 2 | PDE-H2 | Closed-loop optical calibration holds >6-bit precision for 8 h under ±2 °C | 4.63 | same |
| 3 | MHD-H1 | Annular induction pump >30% wire-to-fluid efficiency, liquid tin at 600 °C, no coil cooling | 4.41 | [mhd-liquid-metal-transport](domains/energy-systems/paths/mhd-liquid-metal-transport/) |
| 4 | MHD-H2 | Ultrasonic flowmeter within 2% of reference for 1,000 h at 600 °C | 4.41 | same |
| 5 | UWBG-H1 | Ga2O3 MOSFETs on composite substrates carry ≥2× current density at same Tj | 4.23 | [uwbg-power-semiconductors](domains/energy-systems/paths/uwbg-power-semiconductors/) |
| 6 | UWBG-H2 | NiO/Ga2O3 diodes <10% leakage rise after 1,000 h HTRB | 4.23 | same |
| 7 | GEO-H1 | Alloy corrosion in acidic chloride/H2S brine ≥5× worse than in clean supercritical water | 4.12 | [supercritical-geothermal-materials](domains/energy-systems/paths/supercritical-geothermal-materials/) |
| 8 | GEO-H2 | SiC JFET electronics run 1,000 h at 400 °C, <10% drift, no cooling | 4.12 | same |
| 9 | LDES-H1 | Sulfide-additive iron anodes self-discharge <1%/week over 12 weeks | 3.94 | [long-duration-grid-storage](domains/energy-systems/paths/long-duration-grid-storage/) |
| 10 | LDES-H2 | In-situ H2 (GC) predicts capacity loss (r > 0.8), replacing months-long tests | 3.94 | same |

---

## 3. Findings by domain

### 3.1 Climate materials & remediation → [hub](domains/climate-materials/)

- **Crowded:** atmospheric-window emitters, passive heat dissipation, C-F bond activation (as a general topic), supercritical systems, carbon-capture sorbents, ML materials discovery.
- **Thin and stalling:** PDRC polymers (0.79× growth), PFAS destruction (0.94×), supercritical systems (0.88×). Attention is flat or falling exactly where the deciding problems sit.
- **Fluorine-free radiative cooling:**
  - *Virtually no paper addresses cooling plus PFAS compliance:* **CONFIRMED.** 2 of 3,597 papers.
  - *Top coolers rely almost exclusively on fluoropolymers:* **OVERSTATED.** Only 8% of abstracts name a fluorinated material, and fluorine-free materials reach the same optics (median R_solar 0.95 vs. 0.963).
  - *Durability is under-reported:* **CONFIRMED.** 31% of abstracts mention it, 11.5% mention humid climates, and the longest outdoor test is 6 months.
  - **Takeaway:** the real gap is proven durability, not optics.
- **PFAS mass balance:**
  - *High-destruction claims rarely close the fluorine balance:* **CONFIRMED.** Of 20 abstracts claiming ≥90% destruction, none reports a fluorine mass balance.
  - *Volatile fluorocarbons are a blind spot:* **CONFIRMED.** 1.7% of degradation papers mention them. For TFA, the main volatile risk is **CHF3** (GWP ~12,400-14,600), not CF4.
  - *Parent disappearance overstates mineralization:* **PARTLY CONFIRMED.** Median gap is 3 points, but 32% of pairs differ by >20 points.
- **Data-found white space:** radiative cooling × C-F chemistry, C-F × durability, and C-F × life-cycle all have 0 preprints.

### 3.2 Non-von-Neumann computing → [hub](domains/computing/)

- **Crowded:** thermodynamic/probabilistic, Ising machines, RRAM non-idealities, neuromorphic silicon, reversible computing. **Growing:** physical neural networks (3.7×).
- Four of five "frontier gaps" came back **CHALLENGED**: system energy accounting for analog IMC, analog attention, fair Ising benchmarks, and in-situ learning. These topics are already being published on, so the open problem is depth (unsolved despite attention), not neglect.
- **Memristive Ising:**
  - *~0.3% of neuromorphic/in-memory work targets combinatorial optimization:* **CONFIRMED.** 103 of 34,474 memristor papers.
  - *The space is a void:* **OVERSTATED.** Thin, not empty: 62 papers on memristive Hopfield optimization, plus Nature Electronics 2020 prior art.
  - *~1,000× GPU energy efficiency:* **NOT ESTABLISHED.** 0% of abstracts report time-to-solution, and the median measured problem size is 120 spins.
- **Photonic PDE solvers:** long-duration data in 2.6% of abstracts, system efficiency in 2.6%. Optics is natively linear, so nonlinear PDE terms need conversion that wipes out the gain. Treat it as a *preconditioner*, not a solver.
- **Data-found white space:** neuromorphic × combinatorial optimization (0.32%) and in-memory × combinatorial optimization (0.34%). Existing neuromorphic/IMC silicon could be repurposed as optimizers or samplers, an unclaimed low-capex route.

### 3.3 Physical AI & cyber-physical systems → [hub](domains/physical-ai/)

- **Fastest-growing area on the whole map:** vision-language-action models (~385× per-year growth, 2024-26 vs. 2021-23). World models for robotics are second (15.8×).
- **Deterministic control stacks:**
  - *Papers report average, not worst-case, latency:* **CONFIRMED.** 12.5% mention tail statistics, and the median stated latency is 90 ms.
  - *Foundation-model robotics lacks safety and timing guarantees:* **CONFIRMED.** Of 161 abstracts, 7.5% mention a safety mechanism, 0.6% report tail timing and 0% use a real-time MCU.
  - *Typical latency is 50-100 ms with 300 ms spikes:* **NOT TESTABLE** from abstracts, because tail data is never published. That absence is the gap.
  - **Takeaway:** safety comes from timing isolation and runtime assurance (Simplex, CBF filter), not from the model.
- **Data-found white space:** event camera × formal verification (0 preprints), learned simulator × formal verification (1).

### 3.4 Hardware security & PQC → [hub](domains/hardware-security/)

- **Accelerating:** ML-KEM side channels (9.1×), ML-DSA side channels and faults (6.3×), TinyML anomaly detection (4.7×).
- **PQC on RISC-V:**
  - *Masking proofs assume idealized leakage that real micro-architecture violates:* **PARTLY CONFIRMED.** The problem is known (Coco on Ibex, 2021), but its application to lattice PQC is thin: 4.3% of lattice-PQC physical-security papers use RISC-V, vs. 49.5% ARM.
  - *Masked implementations leak in <10k traces:* **PARTLY CONFIRMED.** Median 6,000 traces, minimum 9, but mostly on ARM.
  - *Stochastic clocking fixes leakage by design:* **OVERSTATED.** It is a hiding countermeasure with no proof; use it on top of masking, not instead of it.
- **Data-found white space:** lattice PQC × neuromorphic (0 preprints), lattice PQC × formal verification (3).

### 3.5 Energy & power systems → [hub](domains/energy-systems/)

| Path | Papers | Long-duration | System efficiency | Reliability | Gap score | Core tension |
|---|---:|---:|---:|---:|---:|---|
| Supercritical geothermal materials | 85 | 16.5% | 3.5% | 32.9% | 4.12 | Clean-water corrosion coupons vs. real H2S/chloride brine; SiC dies survive, but packaging fails first |
| Long-duration grid storage | 97 | 19.6% | 3.1% | 41.2% | 3.94 | Cycle life is reported; calendar self-discharge during multi-week rest is not |
| MHD liquid-metal transport | 87 | 10.3% | 1.1% | 24.1% | 4.41 | EM pump efficiency at industrial scale is unmeasured; coil cooling eats system efficiency |
| UWBG power semiconductors | 85 | 8.2% | 2.4% | 35.3% | 4.23 | Ga2O3's breakdown advantage is offset by poor thermal conductivity; records come from tiny devices |

---

## 4. Cross-domain bridges (expansion candidates)

8 of 16 measured bridges are **virgin or nascent**, meaning two mature fields with almost no overlap yet. These are the cheapest places to stake new ground. Full table: [`syntheses/global-frontier-report.md` §5](syntheses/global-frontier-report.md#5-cross-domain-bridges-where-one-fields-principle-could-unblock-another).

| Bridge | From → To | Preprints | Idea |
|---|---|---:|---|
| `ising_inverse_photonic_design` | computing → climate | 10 | Multilayer IR-emitter design is a QUBO; a real-value testbed for Ising hardware |
| `prob_hw_lattice_sampling` | computing → security | 15 | Physical entropy devices sample discrete Gaussians natively, with less leakage |
| `memristor_side_channel_puf` | computing → security | 15 | The device noise that ruins analog accuracy is good PUF entropy |
| `ml_for_pfas` | physical AI → climate | 19 | ML potentials on C-F scission states to screen catalysts and predict by-products |
| `prob_hw_for_molecular_sampling` | computing → climate | 21 | Physics-native samplers for rare high-barrier catalyst configurations (needs CMP-2) |
| `neuromorphic_power_trace_monitor` | computing → security | 27 | Run the side-channel classifier on-die as a micro-watt defender |
| `neural_operator_reactors` | physical AI → climate | 39 | Neural-operator surrogates in the SCWO reactor control loop (salt plugging, corrosion) |
| `radiative_cooling_ml_design` | physical AI → climate | 46 | ML inverse design of coolers (calibration bridge, expected to be populated) |

**Hub experiment:** physics-native samplers (CMP-2) feed three bridges at once: catalyst discovery, lattice-crypto sampling and stochastic physics simulation. If CMP-2 fails its kill criterion, all three close, so it carries the most information of any single experiment on the map.

---

## 5. Recommended portfolio

- **Do now (1-3 yr, high confidence):** CLM-2, SEC-1, CMP-1, PAI-3, CLM-1. Each is a measurement-and-engineering program with a clear kill criterion, and each de-risks a deadline: PFAS restrictions, the 2030-35 PQC migration, or safety certification.
- **Seed as options (3-7 yr):** CMP-2, CLM-3, SEC-2, PAI-1, SEC-3, PAI-2, CMP-3. Run the cheap falsification test first; each kill criterion costs well under 10% of the full program.
- **Fastest information per dollar** (from the [protocol portfolio](syntheses/lab-protocols-overview.md)): the PFAS headspace test (6-9 months, ~$150-250k) and RISC-V TVLA (commodity ChipWhisperer-class gear, results in weeks).
- **Highest technical risk/upside:** memristive Ising. Expect the kill criterion to fire unless the ADC-free design holds at N ≥ 800.

---

## 6. Caveats

- Literature counts measure **attention, not truth**. Keyword search misses synonyms, chemistry is under-indexed on arXiv (which inflates the climate white-space bonus), and 2024-26 is a partial window.
- Impact and feasibility scores are analyst judgments, made explicit so they can be argued with. Verdicts (CONFIRMED, OVERSTATED, ...) were computed mechanically from the cited counts.
- A **CHALLENGED** gap means the topic is already being published on, not that it is solved. The open problem there is depth, not neglect.
