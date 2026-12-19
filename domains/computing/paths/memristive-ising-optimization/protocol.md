# Protocol: Memristive & Spiking Ising / Combinatorial Systems

*From the 2026-11-05 lab-protocol pass. Dossier: [`dossier.md`](dossier.md). Portfolio view: [`syntheses/lab-protocols-overview.md`](../../../../syntheses/lab-protocols-overview.md).*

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


