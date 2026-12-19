# Non-von-Neumann & Physics-Native Computing

**Scope:** thermodynamic/probabilistic computing (p-bits), Ising machines, analog in-memory computing, photonic accelerators, neuromorphic silicon, physical neural networks, on-chip learning.

## Key findings

- Device-level speed-ups are reported everywhere. **System-level energy against a fair baseline almost never is.** For memristive Ising work, 0% of abstracts report time-to-solution, and the median measured problem size is 120 spins (simulation-only papers: 1,214).
- Four of five assumed frontier gaps came back **CHALLENGED**: they are being published on, so the problem is depth, not neglect.
- Neuromorphic and in-memory substrates almost never target combinatorial optimization (≈0.3% overlap), even though they share the same relaxation physics as Ising machines. This is an unclaimed low-capex route.
- Photonic PDE solvers: 2.6% of abstracts report long-duration or system-efficiency data. Optics is natively linear, so the realistic role is as a **preconditioner**.
- Physical neural networks are the fastest-growing sub-theme here (3.7×).

Full macro map: [`landscape.md`](landscape.md).

## Research paths

| Path | Status | Question | Hypotheses |
|---|---|---|---|
| [memristive-ising-optimization](paths/memristive-ising-optimization/) | protocol-ready | Do memristive crossbars beat tuned GPU heuristics on energy-to-solution at N ≥ 800? | B-H1, B-H2, B-H3 |
| [analog-photonic-pde-solvers](paths/analog-photonic-pde-solvers/) | protocol-ready | Can photonic linear solvers cut total energy as preconditioners, with drift controlled? | PDE-H1, PDE-H2 |

## Open threads

- [ ] **CMP-1:** analog IMC ≥10× system energy over same-node digital on transformer inference (priority 20.0)
- [ ] **CMP-2:** p-bit / thermodynamic hardware, 100× energy per *effective* sample (hub experiment; three bridges depend on it)
- [ ] **CMP-3:** fully in-situ analog training within 2 points of backprop
- [ ] Repurpose existing neuromorphic/IMC chips as optimization or sampling engines
- [ ] Bridges out: **probabilistic hardware for lattice sampling** (→ security), **memristor PUF / side channel** (→ security), **probabilistic hardware for molecular sampling** (→ climate), **Ising inverse photonic design** (→ climate)

## Related

- Synthesis: [global report](../../syntheses/global-frontier-report.md) (CMP-1..3)
