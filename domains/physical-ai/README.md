# Physical AI & Cyber-Physical Systems

**Scope:** vision-language-action (VLA) models, world models for robotics, learned physics simulators, event-based sensing, sim-to-real, safe learning control, deterministic inference / WCET.

## Key findings

- VLA is the fastest-growing sub-theme on the entire map (~385× per-year growth, 2024-26 vs. 2021-23). World models for robotics are second (15.8×).
- Latency is reported as an **average**, not as a worst case. Only 12.5% of latency-stating abstracts mention tails or deadlines, and the median stated latency is 90 ms (VLA: 143 ms).
- Of 161 foundation-model robotics abstracts, 7.5% mention a safety mechanism, 0.6% report tail timing, and 0% use a real-time MCU.
- **Implication:** certifiable safety has to come from the architecture (timing isolation, Simplex fallback, CBF filter), not from proving the network correct.
- White space found in the data: event camera × formal verification (0 preprints), learned simulator × formal verification (1).

Full macro map: [`landscape.md`](landscape.md).

## Research paths

| Path | Status | Question | Hypotheses |
|---|---|---|---|
| [deterministic-control-stacks](paths/deterministic-control-stacks/) | protocol-ready | Can a tiered stack keep learned policies safe under arbitrary VLA lateness, with certified worst-case latency? | E-H1, E-H2, E-H3 |

## Open threads

- [ ] **PAI-1:** structure-preserving learned simulators bounded over 10⁴ contact-rich steps
- [ ] **PAI-2:** event-native perception-to-actuation under 1 ms
- [ ] Asynchronous multimodal fusion under a 10 ms budget (CHALLENGED: depth problem)
- [ ] Bridges in: **fault injection on CPS** (from security), **analog MPC**, **neuromorphic event robotics** (from computing)

## Related

- Synthesis: [global report](../../syntheses/global-frontier-report.md) (PAI-1..3)
