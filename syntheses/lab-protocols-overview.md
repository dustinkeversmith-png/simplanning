# Lab Protocols Overview: Five Frontier Edge Cases

*Generated 2026-11-05. Each protocol is designed to **falsify** a specific hypothesis cheaply. Kill criteria are stated before any experiment, and every claim in the source catalog was first checked against journal-wide literature (see each path's `dossier.md` under `domains/`).*

## Summary

| # | Edge case | Catalog claim verdicts | First decisive experiment | Time / cost |
|---|---|---|---|---|
| 1 | [Fluoropolymer-Free Radiative Cooling](../domains/climate-materials/paths/fluorine-free-radiative-cooling/) | CONFIRMED; OVERSTATED; CONFIRMED | 2,000 h xenon-arc race: 4 fluorine-free coatings vs. P(VdF-HFP), CIC-verified F content | Accelerated arm: 4 months, ~$60-120k with existing spectrometers |
| 2 | [Memristive & Spiking Ising / Combinatorial Systems](../domains/computing/paths/memristive-ising-optimization/) | CONFIRMED; OVERSTATED; NOT ESTABLISHED | Hamiltonian-fidelity + TTS99 on G-set (N >= 800) on an existing RRAM chip vs. tuned GPU parallel tempering | 12-18 months with access to an existing RRAM test chip |
| 3 | [Closed Mass-Balance PFAS Mineralization](../domains/climate-materials/paths/pfas-mass-balance-mineralization/) | CONFIRMED; PARTLY CONFIRMED; CONFIRMED | TFA under HALT with sealed-headspace FTIR for CHF3 + four-compartment F balance | 6-9 months, ~$150-250k given access to 19F NMR and LC-HRMS |
| 4 | [PQC on RISC-V: Physical Leakage & Countermeasures](../domains/hardware-security/paths/pqc-riscv-leakage/) | PARTLY CONFIRMED; PARTLY CONFIRMED; OVERSTATED | TVLA at 10^6 traces on probing-secure masked ML-KEM on two RISC-V silicon targets | 9-12 months |
| 5 | [Deterministic Physical AI Control Stacks](../domains/physical-ai/paths/deterministic-control-stacks/) | CONFIRMED; CONFIRMED; NOT TESTABLE FROM ABSTRACTS | Heavy-tailed delay injection between VLA and an MPC/CBF inner loop, 10^4 episodes | 6-9 months, ~$80-150k hardware (arm or drone fleet, Orin, real-time MCU boards, logic analyser) plus 1-2 FTE |

## Portfolio logic

- **Fastest information per dollar:** C (6-9 months; one decisive headspace measurement settles whether low-temperature TFA mineralisation is climate-positive) and D (the equipment is commodity ChipWhisperer-class gear, and TVLA results arrive within weeks).
- **Highest regulatory urgency:** A (the PFAS restriction timeline) and D (PQC migration deadlines, 2030-2035).
- **Highest technical risk / upside:** B. Most published advantages lack fair baselines, so expect the kill criterion to fire unless the ADC-free architecture holds at N >= 800.
- **Architecture, not model:** E. Safety comes from timing isolation and runtime assurance, and the experiment is designed to show the VLA can be arbitrarily late without a safety violation.


## Caveats

- Cost and timeline figures are order-of-magnitude planning estimates, not quotes.
- Prior-art pointers are orientation, not a systematic review. Run a targeted literature check before committing funds to each arm.
- Catalog figures not reproduced by this run (e.g., '1000x', '<10,000 traces', '300 ms spikes') are treated as hypotheses, and the protocols are built to measure them.
