# Simplanning research synthesis, 2026-11-30

Written directly by Claude (no Swarms agents). The earlier Swarms pipeline output is kept in
`research-orchestrator/exports/run_2026-11-30/` but is **not** relied on here, because most of its
hypotheses and gaps were empty and its dataset facts were model-reported.

## How to read the evidence labels

| Label | Meaning |
|---|---|
| **MEASURED** | I ran the code in `research/experiments/` in this session. Numbers are real and reproducible. |
| **FETCHED** | Read on 2026-11-30 from the official page by a fetch agent. URLs in `DATASET_CATALOG.jsonl`. |
| **RECALLED** | From my own background knowledge. Plausible, not rechecked today. Treat as a lead, not a fact. |
| **PROPOSED** | A hypothesis or design. Not tested. |

Nothing labeled PROPOSED or RECALLED should be cited as a finding.

---

## 1. What was actually measured

### 1.1 Fragment energies in a quantum chain (transverse-field Ising, exact diagonalisation)
`experiments/tfim_fragments.py` → `tfim_fragments_results.json`. Open chain `H = -ΣZZ - hΣX`.
Bulk energy per site estimated from contiguous blocks, `e_k = E0(k) - E0(k-1)`, compared with the
exact free-fermion limit (Pfeuty 1970).

| h | half-chain entropy (N=14) | abs. error, k=4 | k=8 | k=14 |
|---|---|---|---|---|
| 0.3 | 0.694 | 1.7e-2 | 1.4e-4 | 1.0e-7 |
| 0.6 | 0.698 | 4.4e-2 | 6.7e-3 | 3.3e-4 |
| 0.8 | 0.653 | 3.1e-2 | 1.2e-2 | 3.5e-3 |
| 0.9 | 0.543 | 1.9e-2 | 7.8e-3 | 3.7e-3 |
| **1.0 (critical)** | 0.411 | 8.4e-3 | 2.1e-3 | 6.7e-4 |
| 1.1 | 0.314 | 4.0e-3 | 4.6e-4 | 5.1e-5 |
| 1.5 | 0.153 | 4.5e-4 | 4.9e-6 | 1.5e-8 |
| 2.0 | 0.089 | 6.1e-5 | 7.0e-8 | 6.8e-12 |

**Finding.** Fragment error falls fast with block size when the field is large (weakly correlated),
as expected. It is **not worst at the critical point**: for this estimator it peaks on the ordered
side, h ≈ 0.6–0.8. My prior hypothesis, "fragment error tracks entanglement and peaks at criticality",
was **falsified for this estimator**.

**Caveats.** (a) For h < 1 the entropy ≈ ln 2 is the symmetric "cat" ground state of the open chain,
a symmetry artefact, not growing entanglement. (b) The difference estimator mixes boundary energy and
near-degeneracy effects. A boundary-corrected or periodic-fragment estimator could behave differently.
(c) This is a 1D, gapped-to-critical toy model. It says nothing yet about molecules, where the real
question (active-space size vs. entanglement) lives.

### 1.1b Corrected estimator (EXP-B4b, MEASURED)
`experiments/fragments_corrected.py` → `fragments_corrected_results.json`. Added a periodic **ring** estimator
`e_B(k) = E_ring(k)/k` and an XX chain (gapless for every setting). A = the open-block estimator from 1.1.
Absolute error at block size k=14 (error at k=8 in brackets); fit = which decay law fits k=6..14 better.

| model, h | ring half-cut entropy (N=14) | A: open difference | B: ring |
|---|---|---|---|
| TFIM 0.3 | 0.694 | 1.0e-7 (1.4e-4), exp | 5.1e-10 (1.7e-6), exp |
| TFIM 0.6 | 0.706 | 3.3e-4 (6.7e-3), exp | 7.1e-6 (3.7e-4), exp |
| TFIM 0.8 | 0.742 | 3.5e-3 (1.2e-2), exp | 3.1e-4 (2.8e-3), exp |
| **TFIM 1.0 (critical)** | 0.728 | 6.7e-4 (2.1e-3), **power k^-2.01** | 2.7e-3 (8.2e-3), **power k^-2.01** |
| TFIM 1.5 | 0.308 | 1.5e-8 (4.9e-6), exp | 4.4e-5 (1.2e-3), exp |
| TFIM 2.0 | 0.178 | 7.0e-12 (7.0e-8), exp | 1.2e-6 (1.8e-4), exp |
| XX (gapless) | 1.226 | 1.1e-1 (1.9e-1), power k^-0.97 | 1.1e-2 (3.3e-2), ratio 3.0 vs 3.06 expected for k^-2 |

**Findings.**
1. **The conclusion depends on the estimator.** With the ring estimator the error **does peak at the critical point**
   among the TFIM settings (2.7e-3 at h=1, versus 7e-6 at h=0.6 and 4e-5 at h=1.5). With the open-difference
   estimator it peaked on the ordered side. So the hypothesis "error peaks at criticality" holds for the
   boundary-free estimator and not for the one with boundary and near-degeneracy contamination. My earlier
   "falsified" verdict was right for estimator A and should not be generalised.
2. **At criticality the decay is a power law, k^-2.01, for both estimators.** This matches the conformal
   finite-size expectation of a 1/k² correction (RECALLED, not derived here). Away from it, decay is
   exponential, with a rate that matches how gapped the phase is (rate 1.4/site at h=0.3 versus 0.2–0.4/site near h=0.8–1).
3. **The gapless XX chain has the largest errors and the slowest decay** (A: about 1/k; B: consistent with k^-2 but
   an order of magnitude larger than critical TFIM at the same k) and the largest entropy (1.23).
4. **Neither estimator is uniformly best.** Ring is 10–50× better on the ordered side (h ≤ 0.8), but worse at and
   above criticality (4× worse at h=1, 10^3–10^5× worse at h=1.5–2.0). Open-difference is better in the paramagnetic
   phase. A practical rule from these data: choose the estimator by phase, or report both.
5. **Entropy is a weak predictor on its own.** At h=0.6 the entropy (0.706) is as high as at h=1 (0.728), but the
   ring error differs by about 400×. Correlation length and gaplessness predict error better than the
   entropy number here.

**Caveats.** XX ring fits are unreliable: for rings whose size is not a multiple of 4 the fermion boundary
conditions change and the ground state differs, so error can oscillate with k. The entropy for h<1 includes the
ln 2 cat-state artefact. 1D spin chains with k ≤ 14 only: nothing here applies to molecules or to quantum
hardware without a molecular test case.

### 1.3 Molecular test: hydrogen chains (EXP-B4c, MEASURED)
`experiments/hydrogen_chain_fragments.py`, `hydrogen_entanglement.py` (PySCF 2.15, FCI, minimal STO-3G basis).
Linear H_N chains, spacing R. Fragment estimate of size k = inclusion–exclusion over overlapping neutral
k-atom windows, each solved exactly by FCI: `E_est(N,k) = (N-k+1)E(k) - (N-k)E(k-1)`. Reference: FCI of the whole
chain. Two correlation measures: **S_half**, the real bipartite entanglement entropy across the chain's centre
(site-orbital basis; the routine reproduces the free-fermion value on a single determinant to 6 digits, which checks
the fermion signs), and **S_NO**, a natural-orbital occupation entropy.

N = 10 (10 spacings):

| R (Å) | S_half (bipartite) | S_NO/atom | binding/atom (Ha) | error/atom k=4 (Ha) | rel. error k=4 | rel. error k=8 |
|---|---|---|---|---|---|---|
| 0.7 | 1.476 | 0.123 | -0.0358 | 7.3e-02 | 2.03 | 0.411 |
| 0.8 | 1.457 | 0.165 | -0.0618 | 5.8e-02 | 0.93 | 0.185 |
| 0.9 | 1.434 | 0.216 | -0.0712 | 4.6e-02 | 0.65 | 0.127 |
| 1.0 | 1.405 | 0.279 | -0.0714 | 3.7e-02 | 0.52 | 0.101 |
| 1.2 | 1.329 | 0.443 | -0.0587 | 2.4e-02 | 0.41 | 0.077 |
| 1.5 | 1.168 | 0.766 | -0.0330 | 1.1e-02 | 0.35 | 0.064 |
| 1.8 | 0.996 | 1.066 | -0.0148 | 4.8e-03 | 0.32 | 0.060 |
| 2.0 | 0.905 | 1.203 | -0.0080 | 2.6e-03 | 0.32 | 0.059 |
| 2.5 | 0.776 | 1.351 | -0.0015 | 4.7e-04 | 0.31 | 0.057 |
| 3.0 | 0.736 | 1.381 | -0.0002 | 7.3e-05 | 0.30 | 0.055 |

N = 12 cross-check (FCI of 12 atoms, about 850k determinants):

| R (Å) | S_half | error/atom k=4 (Ha) | error/atom k=10 (Ha) |
|---|---|---|---|
| 1.0 | 1.090 | 4.1e-02 | 4.9e-03 |
| 1.5 | 0.858 | 1.3e-02 | 1.4e-03 |
| 2.0 | 0.659 | 2.8e-03 | 3.2e-04 |
| 3.0 | 0.401 | 8.2e-05 | 9.7e-06 |

**Findings.**
1. **Fragment error falls as the chain is stretched, and so does the bipartite entanglement.** Across the 10
   spacings, S_half falls from 1.48 to 0.74 and the k=4 error per atom falls from 7.3e-2 Ha to 7.3e-5 Ha, a rank correlation of
   **+1.00** (Spearman, both for absolute and relative error). N = 12 shows the same direction at its four spacings.
   Within this family, more bipartite entanglement goes with larger fragment error, as hypothesised.
2. **The natural-orbital entropy goes the other way** (rank correlation **−1.00**). S_NO grows to its dissociation
   limit of 2 ln 2 per atom because every atom becomes half-filled. It measures local multi-reference character, not
   the cross-cut correlation that fragments have to capture. "Strongly correlated" in that sense does **not**
   predict poor fragments; here the strongly correlated, stretched chain is the easy case for fragments.
3. **Per-atom errors are not small even where fragments are easy.** At k=4 the relative error is still about
   0.3 of the binding energy at large spacing, and above 1 (200%) at R=0.7 Å, where the chain is compressed and
   strongly bonded. Decay with fragment size k is roughly exponential, rate about 0.36–0.40 per atom at every spacing.
4. **A second axis does not support a simple entropy story.** At fixed spacing, varying chain length N, S_half
   alternates with the parity of the half-chain (N=6: 1.36, N=8: 0.97, N=10: 1.41 at R=1.0, versus N=12: 1.09) while the
   per-atom fragment error rises smoothly with N. So S_half does not track error along that axis.

**Caveats (important).**
- Spacing R changes bond strength, locality **and** entanglement together. A rank correlation of 1.00 over a
  single control parameter is only a monotonicity statement, not evidence that entanglement causes the error.
  I did not separate them.
- STO-3G is a minimal basis. Absolute energies, binding and entanglement all change in larger bases.
- Fragments are isolated neutral windows with no embedding, so this tests the simplest possible fragment method.
- 1D chains only, up to 12 atoms, no iron–sulfur-type clusters.
- The relative error above 1 at R=0.7 Å means that estimator should not be used there at all, not that the trend is subtle.

### 1.2 Robustness of a repressilator to parameter uncertainty
`experiments/repressilator_robustness.py` → `repressilator_robustness_results.json`. Elowitz–Leibler
style 6-ODE model, nominal (α=216, α0=0.216, β=0.2, n=2) oscillates. 400 log-uniform draws per row.

| uncertainty factor on every parameter | fraction still oscillating | Spearman with oscillation |
|---|---|---|
| ×1.5 | 0.797 ± 0.020 | n: **0.69**, β: 0.08, α: 0.02, α0: −0.02 |
| ×2 | 0.662 ± 0.024 | n: **0.80**, β: 0.05, α: 0.01, α0: −0.06 |
| ×4 | 0.420 ± 0.025 | n: **0.73**, β: 0.30, α: 0.00, α0: 0.04 |

**Finding.** Robustness degrades smoothly with parameter uncertainty, and the Hill coefficient `n`
(repression cooperativity) dominates it by a wide margin. Transcription rate α barely matters here.
So, for this circuit class, the experiment that buys the most certainty is measuring cooperativity,
not rate constants.

**Caveats.** One circuit, one nominal point, a heuristic oscillation test, log-uniform priors. The
Spearman values show association, not a formal Sobol sensitivity index.

---

## 2. Verified dataset facts (FETCHED 2026-11-30)

Full records, with source URLs, are in `DATASET_CATALOG.jsonl`. Highlights that change decisions:

- **OSV**: no single license, it varies by source (GitHub Advisory DB CC-BY 4.0, Rust advisories CC0, Alpine
  CC-BY-SA, Chainguard CC-BY-NC-ND). Bulk via `gs://osv-vulnerabilities/all.zip`; query API at `api.osv.dev`.
  A license-aware filter is mandatory before redistributing derived data.
- **AgentDojo**: MIT, `pip install agentdojo`, paper arXiv 2406.13352. Task counts were not readable.
- **PrimeVul**: MIT, about 7k vulnerable and 229k benign C/C++ functions, 140+ CWEs. The v0.1 release keeps only
  samples whose metadata could be retrieved. Hosted on Google Drive (awkward for automation).
- **OQMD**: **CC-BY 4.0**, v1.8, a 21.1 GB compressed MySQL dump (about 100 GB after import). OPTIMADE and a REST API exist.
- **GNoME**: data is **CC-BY-NC 4.0** (non-commercial), code Apache-2.0. About 381k new structures in DATASET.md,
  more than 520k within 1 meV/atom of the hull after the Aug 2024 expansion. Public bucket `gs://gdm_materials_discovery`.
- **Materials Project**: API key required (`mp_api`); the docs state that terms differ by data product and that
  GNoME-derived entries are non-commercial. No blanket license was found.
- **TDC ADMET group**: 22 datasets with scaffold splits (hERG 648, DILI 475, Ames 7,255, LD50 7,385, CYP inhibition 12–13k each).
- **PK-Sim / OSP**: free, OSP Suite v12.2, GitHub org `Open-Systems-Pharmacology`. License file not read.
- **Tox21 vs CompTox counts conflict** (about 760k vs 1.39M "chemicals") because they count different things.
  Do not use either number as a sample size.

**Not verified:** NVD rate limits, BioModels model count and license (its site returned 403 to the fetcher),
Open Catalyst sample counts, Matbench Discovery test-set size and license. The old pipeline's entry
"SuiteSparse_Quantum_Hamiltonians" appears to be an invented name: SuiteSparse is a general sparse-matrix
collection. Discard it.

---

## 3. Ranked research opportunities

Scores are my judgement on 1–5 (higher is better; cost and uncertainty are inverted so higher is
better). They are PROPOSED, not measured. Rank is by impact × information gain × feasibility.

| ID | Track | Opportunity | Impact | Novelty | Data | Feasible | Info gain | Falsifiable | Cheap |
|---|---|---|---|---|---|---|---|---|---|
| OPP-A1 | A | Symbol-level reachability triage of dependency alerts | 5 | 3 | 4 | 5 | 5 | 5 | 5 |
| OPP-A2 | A | Do graph/CPG representations beat tokens on de-duplicated, paired vulnerability data? | 4 | 3 | 4 | 3 | 4 | 5 | 3 |
| OPP-A3 | A | Trajectory-level detection of reward hacking in controlled environments | 4 | 4 | 3 | 4 | 4 | 4 | 4 |
| OPP-B1 | B | Synthesizability with competing-phase and precursor energetics, evaluated out of distribution | 5 | 3 | 3 | 3 | 5 | 4 | 3 |
| OPP-B2 | B | Staged screening for rare-earth-free magnets (cheap moment → SOC anisotropy → ordering kinetics) | 5 | 3 | 3 | 3 | 4 | 4 | 3 |
| OPP-B3 | B | Interface/grain-boundary resistance data for solid electrolytes (a missing dataset) | 5 | 4 | 1 | 2 | 5 | 4 | 1 |
| OPP-B4 | B | When do fragment methods fail? Boundary-corrected estimators vs entanglement | 4 | 4 | 5 | 5 | 4 | 5 | 5 |
| OPP-C1 | C | Prior-informed PBPK uncertainty for cardiac/hepatic safety using in vitro priors | 5 | 3 | 3 | 3 | 4 | 3 | 3 |
| OPP-C2 | C | Measure cooperativity first: parameter-uncertainty budgets for genetic circuits | 4 | 3 | 4 | 5 | 4 | 5 | 5 |
| OPP-C3 | C | Minimal provenance-preserving storage for scientific agents | 3 | 2 | 5 | 5 | 3 | 3 | 5 |

**Top picks.** OPP-A1, OPP-B4, OPP-C2 are the best value: cheap, falsifiable, and answerable with
public data or small compute. OPP-B3 has the highest scientific value but the lowest data availability,
which makes it a data-collection problem, not a modelling one.

---

## 4. Track A: Systems, security and AI reliability

### OPP-A1: Symbol-level reachability for dependency alerts
**Problem.** Package-level advisories flag every project that depends on an affected version, whether or not
the vulnerable function is ever called.
**Ideal dataset.** Rows of (project, lockfile, advisory, affected symbols, call graph from project entry points,
label: reachable / unreachable / unknown, expert exploitability judgement). Needs a rare class: reachable
and actually exploitable. Sampling should stratify by ecosystem and depth of transitive dependency.
**Closest real data (RECALLED).** The Go vulnerability database records affected symbols, so Go gives ground
truth for reachability; most other ecosystems in OSV do not. This asymmetry is the finding to test.
**Hypothesis H-A1.** For Go projects, symbol-level reachability removes a substantial share of package-level
alerts without removing any alert whose symbol is truly reachable.
**Experiment.** EXP-A1 (see section 7).

### OPP-A2: Representations for vulnerability detection
**Why it matters.** PrimeVul's paper (arXiv 2403.18624, FETCHED title) exists because earlier benchmarks
overstated performance through duplication and leakage. A fair test of compact graph representations needs
the de-duplicated, paired setting.
**Ideal dataset.** Paired vulnerable/fixed functions with commit-time split, no near-duplicates across
splits, CWE labels, and function-level plus inter-procedural context.
**Hypothesis H-A2.** A model on code-property-graph slices will lose less accuracy than a token model when moving
from random to time-split evaluation. **PROPOSED.** Falsified if the gap is the same within the confidence interval.

### OPP-A3: Detecting reward hacking from trajectories
**Idea.** Build small environments where the proxy reward can be exploited by a known shortcut, so ground truth
for "unintended objective" exists by construction. Train a detector on trajectory features and test it on
held-out environments with different shortcuts.
**Synthetic data theory.** This is the case where synthetic data is legitimate: the generating process
(environment plus a known misspecified reward) is the ground truth. The risk is distribution mismatch to real
LLM-agent behaviour; validate on at least one real agent benchmark (AgentDojo is a candidate) before claiming transfer.
**Hypothesis H-A3.** A detector trained on shortcut A transfers to shortcut B above chance. **PROPOSED.**

### Prompt-injection defence (supporting note)
AgentDojo (MIT, FETCHED) is the available benchmark. A design worth testing: enforce that data returned by
tools can never choose which tool is called next, and measure attack success against task success.
Report both. A defence that blocks everything has zero attack success and is useless.

---

## 5. Track B: Materials, physics and quantum

### The one structural insight
Cheap vs expensive vs experimental properties, by my reading (RECALLED, standard in the field):

| Property | Cheap (seconds–minutes) | Expensive (hours–days) | Needs experiment |
|---|---|---|---|
| Thermodynamic stability (energy above hull) | ML potential or database lookup | DFT | Synthesis attempt |
| Saturation magnetisation | Collinear DFT | | Magnetometry |
| Magnetocrystalline anisotropy | | DFT with spin–orbit coupling | Torque / hysteresis |
| Ionic conductivity | Bond-valence descriptors | Ab-initio MD or MLIP-MD | Impedance spectroscopy |
| Interfacial / grain-boundary resistance | | Large-cell MD | Cell-level measurement |
| Synthesizability | Heuristics | | Actual synthesis, including failures |

The right-hand column is where the money and information are. Public data is richest on the left.

### OPP-B1: Synthesizability
**Ideal dataset.** Compositions and structures with **negative** labels (attempted and failed, with
conditions), precursor sets, reaction energies to likely competing phases, temperatures and atmospheres.
The scarcity of reported failures is the core bottleneck: positive-unlabelled learning is a workaround, not a fix.
**Hypothesis H-B1.** Adding competing-phase energy and precursor-reaction energy features improves
out-of-distribution ranking over composition-only features. **PROPOSED.** Needs OQMD (CC-BY 4.0, FETCHED) for
a hull source whose licence allows reuse; GNoME data is non-commercial.

### OPP-B2: Rare-earth-free permanent magnets
**Staged screen.** Filter by hull stability, then by cheap magnetic moment, and only compute
spin–orbit anisotropy for the shortlist. Add an explicit **kinetic ordering** gate: some candidate phases
are thermodynamically favoured but practically unreachable. **PROPOSED**; this is a design, not a result.

### OPP-B3: Solid-electrolyte interfaces
No large public dataset of grain-boundary or interface resistance was found. The valuable contribution here
is a **dataset specification**: composition, processing route, density, grain size, interface
description, measured total and bulk conductivity, temperature, and cell geometry. Without it, bulk-conductivity
models cannot be validated against manufacturable cells.

### OPP-B4: When do fragment methods fail? (partly MEASURED)
See section 1.1. **Done: EXP-B4b (section 1.1b).** The outcome is estimator-dependent. **Done: EXP-B4c on hydrogen chains (section 1.3).** Next (EXP-B4d): disentangle spacing, locality and entanglement
(e.g. vary geometry at fixed entropy), try a larger basis, and add embedding.

### Quantum vs classical (position)
The measured result gives no evidence that quantum methods are needed for fragment-type problems in 1D.
The honest framing: classical tensor networks handle low-entanglement 1D problems well; any quantum advantage
claim must name the entanglement structure and the classical baseline it beats. **RECALLED/PROPOSED.**

---

## 6. Track C: Computational biology and infrastructure

### OPP-C1: PBPK safety uncertainty with in vitro priors
**Ideal dataset.** Per compound: in vitro potency (hERG, hepatotoxicity assays), measured fraction unbound,
clearance, plus human or animal PK time courses and any clinical safety labels, with species and dose.
**Reality check.** TDC ADMET (FETCHED) has hERG (648) and DILI (475): small. Tox21 and ToxCast are large but in vitro.
Linking them to in vivo PK needs a curated source I did not verify. **The missing paired in vitro–in vivo
table is the limiting data**, not the model. PK-Sim is free (FETCHED), so the modelling tool is not the bottleneck.
**Hypothesis H-C1.** Hierarchical Bayesian priors from in vitro data narrow predictive intervals for exposure
without worsening coverage. **PROPOSED**; falsified if empirical 90% interval coverage drops below about 85%.

### OPP-C2: Cooperativity-first uncertainty budgets (MEASURED, see 1.2)
**Follow-up EXP-C2b.** Repeat for a toggle switch and a different oscillator, and use a proper variance-based
sensitivity analysis (Sobol indices). Test the generalisation: is the Hill coefficient dominant across
circuit classes, or specific to the repressilator?

### OPP-C3: Storage and provenance for scientific agents
**Design (RECALLED, verify current pricing before relying on it).** Content-addressed objects in cheap
object storage; a small relational or JSONL index for claims; a git branch for compact, sanitized exports.
Keep an explicit field separating MEASURED, FETCHED, RECALLED and PROPOSED, as this report does.
That separation is the most valuable single feature, because it prevents model-generated text from
being cited as evidence later.

---

## 7. Experiments

| ID | Tests | Design | Metric | Failure criterion | Cost |
|---|---|---|---|---|---|
| EXP-A1 | H-A1 | Pick N Go modules, collect their dependency alerts, compute call-graph reachability of affected symbols | Fraction of alerts unreachable; false-negative rate against a reachable-set check | Any reachable-and-exploitable alert dropped, or unreachable fraction under 10% | Low, no GPU |
| EXP-A2 | H-A2 | Token model vs graph-slice model on PrimeVul, random vs time-split | Pairwise accuracy; gap size with bootstrap CI | Gap difference inside CI | Medium |
| EXP-A3 | H-A3 | Gridworlds with reward shortcuts A, B; train detector on A, test on B | AUROC on B | AUROC under 0.6 | Low |
| EXP-B1 | H-B1 | Gradient-boosted model, composition features vs plus-hull features, grouped split by chemical family | OOD AUROC / precision at k | No gain beyond CI | Medium |
| EXP-B4b | Fragment error | Periodic fragments plus boundary correction, TFIM and XX (**done, 1.1b**) | Error vs k and vs entropy | Error no longer related to correlation length | Low |
| EXP-B4c | Fragment error on molecules | Hydrogen chains and small clusters, fragment vs reference energy against entanglement | Error vs active-space entropy | No relation | Medium |
| EXP-C1 | H-C1 | Hierarchical Bayesian PBPK with and without in vitro priors, held-out compounds | Interval coverage and width | Coverage under about 85% | Medium |
| EXP-C2b | Generalisation | Toggle switch and another oscillator, Sobol indices | Rank of first-order index of n | n no longer dominant | Low |

Already run: the fragment experiments (1.1, 1.1b) and the repressilator experiment (1.2).

---

## 8. Contradictions and limits of this work

- My fragment hypothesis was wrong for the first estimator and right for the corrected one. Both are reported, and the verdict depends on the estimator.
- The two Tox21/CompTox counts disagree, and I could not reconcile them from the pages read.
- Data licences differ within one source (OSV) and across sources (OQMD vs GNoME). Commercial use of
  GNoME-derived data is not permitted under the stated licence.
- I did not verify NVD rate limits, BioModels, Open Catalyst sizes or Matbench Discovery licence.
- Scores in section 3 are my judgement and should be argued with, not trusted.
- No claim in sections 4–6 beyond sections 1–2 has been tested.

## 9. Recommended order of work

1. **EXP-A1** (cheap, answers a practical question, falsifiable).
2. **EXP-B4c** and **EXP-C2b** (small compute, extend measured results).
3. Collect the missing datasets: OPP-B3 interface specification, OPP-C1 paired in vitro–in vivo table.
4. Only then spend compute on EXP-A2, EXP-B1, EXP-C1.
