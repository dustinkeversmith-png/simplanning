# Tracker

*Single status board. Update it when a path changes status, a hypothesis is tested, or a thread is promoted.*

**Path status:** `idea` → `scoping` → `mapped` → `protocol-ready` → `active` → `concluded` / `killed`
**Hypothesis status:** `untested` · `testing` · `supported` · `falsified` · `parked`

## Research paths

| Path | Domain | Status | Linked vector | First decisive experiment | Est. time / cost |
|---|---|---|---|---|---|
| [fluorine-free-radiative-cooling](domains/climate-materials/paths/fluorine-free-radiative-cooling/) | climate-materials | protocol-ready | CLM-1 | 2,000 h xenon-arc race: 4 F-free coatings vs. P(VdF-HFP) | 4 mo, ~$60-120k |
| [pfas-mass-balance-mineralization](domains/climate-materials/paths/pfas-mass-balance-mineralization/) | climate-materials | protocol-ready | CLM-2 | TFA under HALT, sealed-headspace FTIR for CHF3, four-compartment F balance | 6-9 mo, ~$150-250k |
| [memristive-ising-optimization](domains/computing/paths/memristive-ising-optimization/) | computing | protocol-ready | CMP-2 (partial) | Hamiltonian fidelity + TTS99 on G-set (N ≥ 800) vs. GPU parallel tempering | 12-18 mo |
| [analog-photonic-pde-solvers](domains/computing/paths/analog-photonic-pde-solvers/) | computing | protocol-ready | n/a | Photonic preconditioner on 2D Poisson, wall-plug energy included | see protocol.md |
| [deterministic-control-stacks](domains/physical-ai/paths/deterministic-control-stacks/) | physical-ai | protocol-ready | PAI-3 | Heavy-tailed delay injection between VLA and MPC/CBF loop, 10⁴ episodes | 6-9 mo, ~$80-150k + 1-2 FTE |
| [pqc-riscv-leakage](domains/hardware-security/paths/pqc-riscv-leakage/) | hardware-security | protocol-ready | SEC-1 | TVLA at 10⁶ traces on masked ML-KEM, two RISC-V silicon targets | 9-12 mo |
| [supercritical-geothermal-materials](domains/energy-systems/paths/supercritical-geothermal-materials/) | energy-systems | protocol-ready | n/a | Alloy coupons: real-brine vs. DI supercritical water at 400 °C / 25 MPa | see protocol.md |
| [long-duration-grid-storage](domains/energy-systems/paths/long-duration-grid-storage/) | energy-systems | protocol-ready | n/a | 12-week rest self-discharge + GC HER tracking on iron anodes | see protocol.md |
| [mhd-liquid-metal-transport](domains/energy-systems/paths/mhd-liquid-metal-transport/) | energy-systems | protocol-ready | n/a | Annular induction pump on liquid-tin loop at 600 °C | see protocol.md |
| [uwbg-power-semiconductors](domains/energy-systems/paths/uwbg-power-semiconductors/) | energy-systems | protocol-ready | n/a | Ga2O3 on composite substrates: current density at fixed Tj; 1,000 h HTRB | see protocol.md |

## Hypotheses

| ID | Path | Short form | Status |
|---|---|---|---|
| A-H1 | fluorine-free-radiative-cooling | Mineral porous coatings match P(VdF-HFP) optics and 2,000 h weathering | untested |
| A-H2 | fluorine-free-radiative-cooling | Biodegradable matrices fail ≤3% ΔR over 12 months without a top coat | untested |
| A-H3 | fluorine-free-radiative-cooling | In humid tropics, selective emitters lose their edge over broadband | untested |
| C-H1 | pfas-mass-balance-mineralization | HALT defluorinates TFA/PFPrA ≥95% with <1% F as CHF3/CF4 | untested |
| C-H2 | pfas-mass-balance-mineralization | Head-group routes leave ≥10% F as short-chain PFCAs; HALT leaves <2% | untested |
| C-H3 | pfas-mass-balance-mineralization | Ca(OH)2 captures F⁻ as CaF2, cuts Ni-alloy corrosion ≥5× | untested |
| B-H1 | memristive-ising-optimization | ADC-free memristive Hopfield solver ≥10× lower energy-to-solution than GPU PT | untested |
| B-H2 | memristive-ising-optimization | Hamiltonian fidelity (σG/G), not annealing, limits accuracy | untested |
| B-H3 | memristive-ising-optimization | Diffusive-memristor spins give ≥10× effective samples per joule | untested |
| PDE-H1 | analog-photonic-pde-solvers | Photonic preconditioner >3× fewer iterations, lower total energy | untested |
| PDE-H2 | analog-photonic-pde-solvers | Closed-loop calibration holds >6-bit precision for 8 h | untested |
| E-H1 | deterministic-control-stacks | Three-tier stack keeps zero safety violations under 500 ms VLA delays | untested |
| E-H2 | deterministic-control-stacks | Embedded-GPU p99.9999 latency ≥5× median; partitioning brings it <1.5× | untested |
| E-H3 | deterministic-control-stacks | EVT pWCET from 10⁶ samples bounds the max over 10⁸ more | untested |
| D-H1 | pqc-riscv-leakage | Probing-verified masked ML-KEM still leaks within 10⁵ traces on RISC-V silicon | untested |
| D-H2 | pqc-riscv-leakage | Netlist-level verification scales to full ML-KEM decaps on Ibex in 48 h | untested |
| D-H3 | pqc-riscv-leakage | Clock jitter raises DL attack traces by ≤10×; cannot replace masking | untested |
| GEO-H1 | supercritical-geothermal-materials | Brine corrosion ≥5× worse than in DI supercritical water | untested |
| GEO-H2 | supercritical-geothermal-materials | Packaged SiC JFET electronics run 1,000 h at 400 °C | untested |
| LDES-H1 | long-duration-grid-storage | Sulfide-additive iron anodes <1%/week self-discharge | untested |
| LDES-H2 | long-duration-grid-storage | In-situ H2 predicts capacity loss (r > 0.8) | untested |
| MHD-H1 | mhd-liquid-metal-transport | Induction pump >30% wire-to-fluid efficiency at 600 °C | untested |
| MHD-H2 | mhd-liquid-metal-transport | Ultrasonic flowmeter within 2% over 1,000 h at 600 °C | untested |
| UWBG-H1 | uwbg-power-semiconductors | Composite-substrate Ga2O3 ≥2× current density | untested |
| UWBG-H2 | uwbg-power-semiconductors | NiO/Ga2O3 diodes <10% leakage rise after 1,000 h HTRB | untested |

## Open threads (not yet promoted to a path)

Pick one, run `scripts/new.sh path <domain> <slug> "Title"`, then move it to the table above.

| Thread | Domain | Source | Why it matters |
|---|---|---|---|
| CMP-1: analog IMC system energy vs. digital on transformers | computing | [report §3](syntheses/global-frontier-report.md) | Priority 20.0; settles analog's place in the AI roadmap |
| CMP-2: p-bit / thermodynamic energy per effective sample | computing | [report §3](syntheses/global-frontier-report.md) | Hub experiment; three bridges depend on it |
| CMP-3: fully in-situ analog training | computing | [landscape](domains/computing/landscape.md) | Hard bet, high impact |
| Repurpose neuromorphic/IMC silicon as optimizers or samplers | computing | [report §5.1](syntheses/global-frontier-report.md) | 0.3% overlap; low capex |
| CLM-3: fluoride-tolerant C-F cleavage catalyst | climate-materials | [landscape](domains/climate-materials/landscape.md) | Priority 13.0; maximum white-space bonus |
| Reactor materials for supercritical fluoride chemistry | climate-materials | [landscape §3](domains/climate-materials/landscape.md) | SUPPORTED gap; links to geothermal corrosion |
| PAI-1: long-horizon learned simulators | physical-ai | [landscape](domains/physical-ai/landscape.md) | Priority 12.5 |
| PAI-2: event-native closed-loop control | physical-ai | [landscape](domains/physical-ai/landscape.md) | Event camera × formal verification = 0 preprints |
| SEC-2: micro-watt neuromorphic tamper monitor | hardware-security | [landscape](domains/hardware-security/landscape.md) | Priority 13.0; pairs with the power-trace bridge |
| SEC-3: RISC-V fault-tolerance extensions for ML-DSA | hardware-security | [landscape](domains/hardware-security/landscape.md) | Priority 12.5 |
| PQC inside deterministic control and update paths | hardware-security | [landscape §3](domains/hardware-security/landscape.md) | SUPPORTED gap; links to physical-ai |
| Bridge: Ising inverse photonic design | computing → climate | [FINDINGS §4](FINDINGS.md#4-cross-domain-bridges-expansion-candidates) | Virgin bridge (10 preprints) |
| Bridge: probabilistic hardware for lattice sampling | computing → security | [FINDINGS §4](FINDINGS.md#4-cross-domain-bridges-expansion-candidates) | Nascent (15) |
| Bridge: memristor side-channel / PUF | computing → security | [FINDINGS §4](FINDINGS.md#4-cross-domain-bridges-expansion-candidates) | Nascent (15) |
| Bridge: ML for PFAS | physical-ai → climate | [FINDINGS §4](FINDINGS.md#4-cross-domain-bridges-expansion-candidates) | Nascent (19) |
| Bridge: neural-operator reactor control | physical-ai → climate | [FINDINGS §4](FINDINGS.md#4-cross-domain-bridges-expansion-candidates) | Nascent (39), growing 4.5× |

## Ventures

See [`ventures/README.md`](ventures/README.md).
