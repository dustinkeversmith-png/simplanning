# Protocol: PQC on RISC-V: Physical Leakage & Countermeasures

*From the 2026-11-05 lab-protocol pass. Dossier: [`dossier.md`](dossier.md). Portfolio view: [`syntheses/lab-protocols-overview.md`](../../../../syntheses/lab-protocols-overview.md).*

**Objective.** Measure the gap between probing-model-secure and silicon-secure masked ML-KEM on open RISC-V cores, and test netlist-verified masking plus hiding as a remedy.

**Hypotheses under test.**

- **D-H1:** A first-order masked ML-KEM decapsulation that passes a probing-model verifier but has NOT been verified at netlist level shows first-order TVLA leakage (|t| > 4.5) within 10^5 traces on real RISC-V silicon, caused by register-overwrite and forwarding transitions. *Falsified if:* No first-order leakage at 10^6 traces on two distinct RISC-V silicon targets (e.g., GD32VF103 Bumblebee and FE310 E31).
- **D-H2:** Netlist-level verification (Coco-style) scales to the full ML-KEM decapsulation critical path (masked decode/compare/A2B) on Ibex within 48 h of compute, and the verified code shows no first-order leakage at 10^6 traces on Ibex-on-FPGA and Ibex-based silicon. *Falsified if:* Verification fails to terminate in 7 days, or verified code still leaks at |t| > 4.5 (leakage outside the netlist model, e.g., coupling or power-network effects).
- **D-H3:** Clock randomisation or jitter raises DL-profiled attack trace counts by at most about 10x against an attacker with alignment preprocessing. It cannot replace masking. *Falsified if:* With jitter enabled, DL attacks with state-of-the-art alignment fail at 100x the traces needed without jitter.

**Materials / systems.** Targets: GD32VF103 (RISC-V Bumblebee), SiFive FE310 (CW308T-FE310), Ibex on Artix-7 (CW305), and OpenTitan Earl Grey silicon where available. Software: pqm4/pqriscv ML-KEM-768 reference and constant-time code, first- and second-order masked variants (ported), plus a netlist-verified variant.

**Test rig.**

- ChipWhisperer-Husky (or 1-5 GS/s oscilloscope) with shunt measurement on the core supply. CW308 UFO carrier
- Near-field EM probe (e.g., Langer RF-U 5-2) on an XYZ stage for localised EM
- Fault injection: ChipWhisperer crowbar voltage glitch, ChipSHOUTER EMFI. Optional laser station (1064 nm) on decapsulated parts
- Trace store >= 10^7 traces per target (fixed-vs-random and random-key sets)
- Verification: Coco or Coco-Alma flow on Ibex netlist (Yosys synthesis) and maskVerif for gadgets

**Procedure.**

1. Build each implementation with identical toolchain flags. Record cycle counts (overhead vs. unprotected)
2. TVLA first and second order, fixed-vs-random, 10^5 -> 10^6 -> 10^7 traces. Locate leaking cycles and map them to instructions
3. Profiled DL attacks (CNN/MLP, ASCAD-style) on message decode and the FO re-encryption compare. Report traces-to-key-rank-1
4. Run netlist verification on Ibex for the masked gadgets and then the full decapsulation path. Fix flagged instruction sequences and re-measure
5. Enable hiding (clock jitter, random delays, shuffling) and repeat the DL attacks with alignment preprocessing (D-H3)
6. Fault campaigns on the decapsulation (skip compare, corrupt re-encryption) and ML-DSA signing (loop abort), >=10^5 shots each. Log exploitable fault rate

**Measured quantities.** TVLA max |t| vs. trace count; Traces to key recovery (DL profiled); Cycle overhead (x); Verification time and outcome; Exploitable faults per 10^5 shots

**Failure metrics (kill criteria).**

- Netlist-verified code leaks |t| > 4.5 at <= 10^6 traces (D-H2 rejected, model incomplete)
- Masking overhead > 10x for first order (impractical for MCU deployment)
- Hiding raises DL attack traces < 10x (D-H3 confirmed: hiding is not a substitute)
- Exploitable fault rate > 10^-4 per shot on the decapsulation compare

**Timeline / cost (order of magnitude).** 9-12 months. ~$80-150k equipment (ChipWhisperer + EM + EMFI) plus 1.5 FTE. Laser FI adds ~$150k or a lab partnership.

**Why now (from the evidence).** Netlist-level verification of masked software on RISC-V already exists (Coco on Ibex, 2021), so the problem is known. Its application to full lattice PQC is thin: in the corpus, 93 lattice-PQC physical-security papers, of which 4.3% involve RISC-V (ARM 49.5%) and 12.9% involve formal verification or proofs. Journal-wide: 24 RISC-V vs. 159 ARM/Cortex-M papers.


