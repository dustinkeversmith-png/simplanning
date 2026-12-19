# Protocol: Analog Photonic PDE Solvers

*Dossier: [`dossier.md`](dossier.md).*

**Objective.** Measure whether photonic solvers improve end-to-end energy and time-to-accuracy for PDE workloads.

**Rig.**
- Programmable silicon-photonic MZI mesh with thermo-optic phase shifters and on-chip monitor photodiodes
- Temperature-controlled stage with deliberate ambient swing
- GPU baseline running a conjugate-gradient/multigrid solver with NVML power logging

**Metrics.** Effective bits vs. time; Iteration count to target residual; Total energy including laser wall-plug and conversion; Wall-clock time-to-solution

**Kill criteria.**
- No energy advantage at matched residual
- Precision below 4 bits after 1 hour

**Timeline / cost.** 9-12 months with an existing mesh, ~$150-300k.
