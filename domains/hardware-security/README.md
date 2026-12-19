# Hardware Security & Post-Quantum Cryptography

**Scope:** side-channel and fault resistance of ML-KEM / ML-DSA, masking and its verification, RISC-V security, accelerator side channels, neuromorphic and TinyML tamper sensing.

## Key findings

- ML-KEM side-channel work is accelerating fast (9.1×), as is ML-DSA side-channel and fault work (6.3×).
- Masking proofs assume idealized leakage. The mismatch with real micro-architecture is known (Coco on Ibex, 2021), but it has **not been carried to full lattice PQC**: 4.3% of lattice-PQC physical-security papers use RISC-V, vs. 49.5% ARM.
- Attacks on masked lattice code: median 6,000 traces, minimum 9; the highest masking order broken is 3. Evidence is mostly from ARM.
- Stochastic clocking and asynchronous logic are hiding countermeasures with no proof. Treat them as a trace-count multiplier on top of verified masking.
- White space found in the data: lattice PQC × neuromorphic (0 preprints), lattice PQC × formal verification (3).

Full macro map: [`landscape.md`](landscape.md).

## Research paths

| Path | Status | Question | Hypotheses |
|---|---|---|---|
| [pqc-riscv-leakage](paths/pqc-riscv-leakage/) | protocol-ready | Does netlist-verified masked ML-KEM survive 10⁶-trace TVLA on real RISC-V silicon? | D-H1, D-H2, D-H3 |

## Open threads

- [ ] **SEC-2:** on-die spiking monitor under 10 µW detecting glitch/EM fault injection
- [ ] **SEC-3:** RISC-V fault-tolerance extensions vs. single-fault key recovery on ML-DSA
- [ ] Combined side-channel + fault attacks on masked PQC (MIXED gap)
- [ ] PQC inside deterministic control and update paths (SUPPORTED gap; links to physical-ai)
- [ ] Bridges in: **neuromorphic power-trace monitor**, **probabilistic hardware for lattice sampling**, **memristor PUF** (from computing)

## Related

- Synthesis: [global report](../../syntheses/global-frontier-report.md) (SEC-1..3)
