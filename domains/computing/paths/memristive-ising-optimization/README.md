# Memristive & Spiking Ising / Combinatorial Systems

| | |
|---|---|
| **Domain** | [computing](../../) |
| **Status** | protocol-ready |
| **Linked vector** | CMP-2 (partial, via B-H3) |
| **Opened** | 2026-11-05 |
| **Last updated** | 2026-12-18 |

## Question

Do memristive crossbars and spiking substrates solve combinatorial optimization or sample Boltzmann distributions more efficiently than tuned GPU heuristics, at meaningful problem sizes?

## What we know

- ~0.3% of neuromorphic/in-memory work targets combinatorial optimization: **CONFIRMED** (103 of 34,474 memristor papers).
- The space is a void: **OVERSTATED**. It is thin, not empty: 62 memristive Hopfield optimization papers, plus Nature Electronics 2020 prior art.
- ~1,000× GPU energy efficiency: **NOT ESTABLISHED**. 0% report time-to-solution, and the median measured problem size is 120 spins.

## Hypotheses

- **B-H1:** A continuous-time memristive Hopfield/Ising solver (nonvolatile 1T1R crossbar for J, comparator spins, tunable read-noise annealing, no ADC in the loop) reaches >=10x lower energy-to-solution than GPU parallel tempering at matched TTS99 on G-set Max-Cut instances with N >= 800.
  - *Falsified if:* At N >= 800, energy-to-solution including peripheral and programming energy (amortised over the batch) is within 10x of an optimised GPU PT/SB baseline, or TTS99 diverges.
  - Status: untested
- **B-H2:** Hamiltonian fidelity, not annealing quality, limits memristive Ising accuracy. The residual energy gap correlates more strongly with conductance error in J (sigma_G/G) than with the annealing schedule.
  - *Falsified if:* Under a sweep of programmed J error (sigma_G/G from 1% to 15%) and annealing schedules, the schedule explains more variance in the residual energy than J error does.
  - Status: untested
- **B-H3:** Volatile diffusive memristors used as stochastic spins (true-random, tunable bias) let a crossbar sample Boltzmann distributions with the effective sample size per joule >=10x that of digital pseudo-random p-bit emulation.
  - *Falsified if:* Device-to-device and cycle-to-cycle bias drift requires per-spin calibration often enough that the calibration energy erases the advantage.
  - Status: untested

## Next steps

- [ ] Measure Hamiltonian fidelity and TTS99 on G-set (N ≥ 800) on an existing RRAM test chip vs. GPU parallel tempering.
- [ ] Expect the kill criterion to fire unless the ADC-free design holds at scale.

## Files

- [`dossier.md`](dossier.md): evidence, verdicts, prior art, hypotheses
- [`protocol.md`](protocol.md): experiment plan, rig, kill criteria
- `notes.md`: add a running log here once work starts (see `templates/path/notes.md`)

## Expand this path

- Add a hypothesis: append `### <ID>-H<n>` to the "Falsifiable hypotheses" section of `dossier.md` and a row to [`TRACKER.md`](../../../../TRACKER.md)
- Spin off a sub-question: `scripts/new.sh path computing <new-slug> "Title"`
- Turn it into a project or company: `scripts/new.sh venture <slug> "Title"`
