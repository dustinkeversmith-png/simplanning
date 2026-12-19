# Protocol: Deterministic Physical AI Control Stacks

*From the 2026-11-05 lab-protocol pass. Dossier: [`dossier.md`](dossier.md). Portfolio view: [`syntheses/lab-protocols-overview.md`](../../../../syntheses/lab-protocols-overview.md).*

**Objective.** Show that safety in a learned-control stack can be guaranteed by architecture and timing isolation rather than by making the foundation model deterministic.

**Hypotheses under test.**

- **E-H1:** A three-tier stack (VLA at 2-10 Hz on GPU -> distilled linear/Koopman MPC at 500-1,000 Hz on a real-time core -> CBF filter on a lockstep MCU) keeps zero safety-constraint violations under injected VLA delays up to 500 ms, with task success degraded by less than 15%. *Falsified if:* Any constraint violation in >=10^4 episodes with injected delays, or task success drops by more than 30% at a 300 ms median injected delay.
- **E-H2:** On an embedded GPU SoC under co-runner memory contention, DNN inference p99.9999 latency is >=5x the median. Static-shape compilation plus memory-bandwidth partitioning brings it under 1.5x. *Falsified if:* Over 10^7 inferences, the p99.9999/median ratio stays below 2x without mitigation, so the tail problem is overstated for that SoC class, or stays above 3x with mitigation.
- **E-H3:** An MBPTA/EVT pWCET estimate derived from 10^6 samples bounds the observed maximum over a further 10^8 samples at 10^-9 exceedance. *Falsified if:* The observed maximum in the validation set exceeds the EVT bound, which happens when the timing behaviour violates i.i.d. or EVT assumptions.

**Materials / systems.** Platform: 7-DoF arm (or a Crazyflie-class quadrotor for the high-rate variant). Compute: Jetson AGX Orin (VLA + vision), real-time core (Cortex-R52 or Orin's safety island / STM32H7 / RISC-V real-time MCU) for MPC + CBF. Models: an open VLA (e.g., OpenVLA-class) and a distilled Koopman/linear surrogate fit on 10^5 transitions.

**Test rig.**

- GPIO timestamping at sensor capture, VLA output, MPC solve and actuator command, logged by a logic analyser (>=100 MHz)
- Interference generator: co-running DNN, stress-ng memory-bandwidth hogs, DVFS on/off, thermal chamber 25-70 C
- Delay/fault injector between the VLA and the planner: fixed, heavy-tailed (Pareto) and burst delays up to 1 s, plus dropped and stale messages
- Safety envelope: workspace keep-out zones, joint and torque limits, encoded as CBFs. Violations logged by an independent monitor MCU
- pWCET tooling: MBPTA-CV / EVT fitting on the timing logs

**Procedure.**

1. Characterise baseline latency distributions (10^7 samples per component) with and without interference. Compute p50/p99/p99.9999/max
2. Apply static-shape compilation (TensorRT fixed shapes) and memory partitioning. Re-measure (E-H2)
3. Fit EVT pWCET on 10^6 samples. Validate on 10^8 samples (E-H3)
4. Run 10^4 pick-place or obstacle-avoidance episodes per delay profile, logging task success, constraint violations and filter interventions
5. Ablate the CBF, then the MPC tier (VLA -> actuators directly), to show that the safety comes from the architecture
6. Run a model-mismatch monitor on the surrogate. Measure how often the system falls back to the conservative controller

**Measured quantities.** End-to-end latency p50/p99/p99.9999/max per tier; Deadline miss rate at 1 kHz; Constraint violations per 10^4 episodes; Task success vs. injected-delay profile; Filter intervention rate; pWCET bound vs. observed max

**Failure metrics (kill criteria).**

- >=1 safety violation in 10^4 episodes with the full stack (E-H1 rejected)
- Inner-loop deadline miss rate > 10^-6 at 1 kHz on the real-time core
- Observed max > pWCET bound in validation (E-H3 rejected)
- Task success < 70% of the no-delay baseline at a 300 ms median injected delay

**Timeline / cost (order of magnitude).** 6-9 months, ~$80-150k hardware (arm or drone fleet, Orin, real-time MCU boards, logic analyser) plus 1-2 FTE.

**Why now (from the evidence).** Of 8 abstracts stating a latency in ms, 12.5% mention tail, worst-case, jitter or deadline statistics. Median stated latency: 90.0 ms. 20.0% of stated values are <= 10 ms.


