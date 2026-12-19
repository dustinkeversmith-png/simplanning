# Deterministic Physical AI Control Stacks

| | |
|---|---|
| **Domain** | [physical-ai](../../) |
| **Status** | protocol-ready |
| **Linked vector** | PAI-3 (priority 20.0) |
| **Opened** | 2026-11-05 |
| **Last updated** | 2026-12-18 |

## Question

Can a learned high-level policy (VLA) sit inside a certifiable stack with worst-case latency of 10 ms or less and zero safety violations, however late the model is?

## What we know

- Papers report average, not worst-case, latency: **CONFIRMED** (12.5% mention tails; median 90 ms).
- Foundation-model robotics lacks safety and timing guarantees: **CONFIRMED**. Of 161 abstracts, 7.5% mention a safety mechanism and 0% use a real-time MCU.
- '50-100 ms average, 300 ms spikes': **NOT TESTABLE** from abstracts, because tail data is never published.

## Hypotheses

- **E-H1:** A three-tier stack (VLA at 2-10 Hz on GPU -> distilled linear/Koopman MPC at 500-1,000 Hz on a real-time core -> CBF filter on a lockstep MCU) keeps zero safety-constraint violations under injected VLA delays up to 500 ms, with task success degraded by less than 15%.
  - *Falsified if:* Any constraint violation in >=10^4 episodes with injected delays, or task success drops by more than 30% at a 300 ms median injected delay.
  - Status: untested
- **E-H2:** On an embedded GPU SoC under co-runner memory contention, DNN inference p99.9999 latency is >=5x the median. Static-shape compilation plus memory-bandwidth partitioning brings it under 1.5x.
  - *Falsified if:* Over 10^7 inferences, the p99.9999/median ratio stays below 2x without mitigation, so the tail problem is overstated for that SoC class, or stays above 3x with mitigation.
  - Status: untested
- **E-H3:** An MBPTA/EVT pWCET estimate derived from 10^6 samples bounds the observed maximum over a further 10^8 samples at 10^-9 exceedance.
  - *Falsified if:* The observed maximum in the validation set exceeds the EVT bound, which happens when the timing behaviour violates i.i.d. or EVT assumptions.
  - Status: untested

## Next steps

- [ ] Inject heavy-tailed delays between the VLA and the MPC/CBF inner loop over 10⁴ episodes (arm or drone, Orin, real-time MCU).
- [ ] Measure p99.9999 latency under co-runner contention, with and without bandwidth partitioning (E-H2).

## Files

- [`dossier.md`](dossier.md): evidence, verdicts, prior art, hypotheses
- [`protocol.md`](protocol.md): experiment plan, rig, kill criteria
- `notes.md`: add a running log here once work starts (see `templates/path/notes.md`)

## Expand this path

- Add a hypothesis: append `### <ID>-H<n>` to the "Falsifiable hypotheses" section of `dossier.md` and a row to [`TRACKER.md`](../../../../TRACKER.md)
- Spin off a sub-question: `scripts/new.sh path physical-ai <new-slug> "Title"`
- Turn it into a project or company: `scripts/new.sh venture <slug> "Title"`
