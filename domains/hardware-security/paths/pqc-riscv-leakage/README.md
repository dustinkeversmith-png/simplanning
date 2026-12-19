# PQC on RISC-V: Physical Leakage & Countermeasures

| | |
|---|---|
| **Domain** | [hardware-security](../../) |
| **Status** | protocol-ready |
| **Linked vector** | SEC-1 (priority 20.5) |
| **Opened** | 2026-11-05 |
| **Last updated** | 2026-12-18 |

## Question

Does masked ML-KEM, verified at netlist level against the real RISC-V micro-architecture, actually resist side-channel attacks on silicon?

## What we know

- Masking proofs assume idealized leakage: **PARTLY CONFIRMED**. The problem is known (Coco/Ibex 2021) but not scaled to lattice PQC; 4.3% of papers use RISC-V vs. 49.5% ARM.
- Masked code leaks in <10k traces: **PARTLY CONFIRMED**. Median 6,000, minimum 9, mostly on ARM.
- Stochastic clocking decouples leakage by design: **OVERSTATED**. It is hiding with no proof.

## Hypotheses

- **D-H1:** A first-order masked ML-KEM decapsulation that passes a probing-model verifier but has NOT been verified at netlist level shows first-order TVLA leakage (|t| > 4.5) within 10^5 traces on real RISC-V silicon, caused by register-overwrite and forwarding transitions.
  - *Falsified if:* No first-order leakage at 10^6 traces on two distinct RISC-V silicon targets (e.g., GD32VF103 Bumblebee and FE310 E31).
  - Status: untested
- **D-H2:** Netlist-level verification (Coco-style) scales to the full ML-KEM decapsulation critical path (masked decode/compare/A2B) on Ibex within 48 h of compute, and the verified code shows no first-order leakage at 10^6 traces on Ibex-on-FPGA and Ibex-based silicon.
  - *Falsified if:* Verification fails to terminate in 7 days, or verified code still leaks at |t| > 4.5 (leakage outside the netlist model, e.g., coupling or power-network effects).
  - Status: untested
- **D-H3:** Clock randomisation or jitter raises DL-profiled attack trace counts by at most about 10x against an attacker with alignment preprocessing. It cannot replace masking.
  - *Falsified if:* With jitter enabled, DL attacks with state-of-the-art alignment fail at 100x the traces needed without jitter.
  - Status: untested

## Next steps

- [ ] Run TVLA at 10⁶ traces on probing-secure masked ML-KEM on two RISC-V silicon targets (ChipWhisperer-class gear; results in weeks).
- [ ] Try scaling Coco-style netlist verification to the full decaps critical path (D-H2).

## Files

- [`dossier.md`](dossier.md): evidence, verdicts, prior art, hypotheses
- [`protocol.md`](protocol.md): experiment plan, rig, kill criteria
- `notes.md`: add a running log here once work starts (see `templates/path/notes.md`)

## Expand this path

- Add a hypothesis: append `### <ID>-H<n>` to the "Falsifiable hypotheses" section of `dossier.md` and a row to [`TRACKER.md`](../../../../TRACKER.md)
- Spin off a sub-question: `scripts/new.sh path hardware-security <new-slug> "Title"`
- Turn it into a project or company: `scripts/new.sh venture <slug> "Title"`
