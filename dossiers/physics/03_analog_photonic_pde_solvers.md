# Analog Photonic PDE Solvers: Triad-Tension Dossier

*Generated 2026-11-05 by `deep_physics_frontier.py`. Corpus: 76 relevant papers (sources: semantic_scholar 57, arxiv 19). Evidence types: unspecified 14, simulation 16, both 26, measured 20.*

## 1. The triad

| Target breakthrough | Physical limit | Deployment reality |
|---|---|---|
| Solving linear PDEs and wave problems by physical light propagation, faster and at lower energy than digital solvers | Phase errors from thermo-optic drift and fabrication variation, limited dynamic range, nonlinear terms (e.g., Navier-Stokes advection) hard to implement optically | Few demonstrations compare end-to-end energy and accuracy, including I/O conversion, against GPU solvers |

## 2. Literature volume (OpenAlex title+abstract search, or Semantic Scholar where marked (S2) after OpenAlex rate limits; Crossref bag-of-words totals for comparison only)

| Probe | OpenAlex | Crossref (noisy) | Query |
|---|---:|---:|---|
| `photonic_pde` | 5308 (S2) | 2226767 | `(photonic OR optical) AND ("partial differential equation" OR "differential equation")` |
| `photonic_linear_solver` | 730 (S2) | 6032343 | `(photonic OR optical) AND ("linear equation" OR "matrix inversion" OR "linear system") AND solver` |
| `photonic_navier_stokes` | 798 (S2) | 4267074 | `(photonic OR optical) AND ("Navier-Stokes" OR "fluid dynamics") AND (computing OR solver)` |
| `mzi_thermal_drift` | 64 (S2) | 61615 | `("Mach-Zehnder" OR MZI OR "photonic mesh") AND (thermal OR drift OR "phase error") AND calibration` |
| `photonic_energy_efficiency_system` | 23 (S2) | 3251882 | `(photonic OR optical) AND computing AND ("wall-plug" OR "system-level energy" OR "end-to-end energy")` |
| `analog_pde_solver` | 99 (S2) | 2337722 | `"analog computing" AND ("partial differential equation" OR "differential equation")` |

## 3. Unmeasured-metric test (share of abstracts mentioning each deployment metric)

| Metric | % of abstracts |
|---|---:|
| long_duration | 2.6% |
| system_efficiency | 2.6% |
| corrosion_rate | 0.0% |
| cost | 21.1% |
| reliability | 17.1% |
| scale | 7.9% |

- Abstracts with **only relative** claims (e.g., '30% better') and no absolute value with units: **0.0%**.
- Abstracts with at least one absolute value with units: 15.8%.
- Long-duration language combined with measured evidence: **1.3%**.
- Simulation-only abstracts: 21.1%.
- Abstracts stating a duration in hours: 0 (median stated None h, max None h).

## 4. Prior art

- Photonic and analog implementations of linear-system and matrix-inverse solvers, and optical/electronic analog differential-equation solvers.
- Programmable MZI meshes with in-situ calibration and self-configuration algorithms.
- Physics-inspired optical computing for wave equations via diffraction and metasurfaces.

## 5. Tensions to test

### Linear optics vs. nonlinear PDEs

Optics natively handles linear operators. Nonlinear terms need O-E-O conversion or iterative hybrid schemes, which reintroduce the conversion cost.

### Accuracy vs. drift

Effective precision of a few bits limits use to preconditioners or initial guesses unless drift is compensated.

### Core speed vs. system energy

Light-speed propagation is meaningless if DAC/ADC and laser wall-plug power dominate.

## 6. Author-stated limitations (abstracts, newest first)

- (2026, [OpenAlex](s2:c24db199c8cea8309f8df494e5de57876272fa04)) "However, it has remained unclear which problems such passive structures can represent, and at what cost, once encoding, precision, conditioning and readout are accounted for."
- (2026, [doi](https://doi.org/10.1088/1361-651x/aeb95b)) "Capturing all the relevant physics, however, is nontrivial."
- (2026, [doi](https://doi.org/10.3390/math14203669)) "Traditional analytical and numerical methods, however, faced high computational costs, cumbersome derivations, limited accuracy, and poor generality."
- (2026, [doi](https://doi.org/10.1117/12.3112401)) "Closing that gap, however, runs into a second obstacle that receives less attention than the shortage itself."
- (2026, [OpenAlex](s2:edc14fe1bb493c813bfeb8742ce582913868060f)) "We quantify this trade-off with the asymptotic count-based information rate, which prices dark counts and dead time in one unit and is attained by an optimally weighted moment estimator."
- (2026, [OpenAlex](s2:edc14fe1bb493c813bfeb8742ce582913868060f)) "At one known flux, however, the calibrated static splitter beats the MZI tree by 0.14-2.7 dB, and the penalty tends to twice the excess loss when dark counts dominate."
- (2026, [OpenAlex](s2:b67709f6f1079717773508ac98af76e1ce5dacaf)) "However, the lack of validated calibration protocols limits its universality and potential."
- (2026, [OpenAlex](s2:cb5d1561da913564c905a715a4040788e7da0106)) "Existing phase-shifter technologies face inherent trade-offs among power consumption, operating speed, modulation efficiency, optical loss, and thermal crosstalk, making it challenging to realize high-performance, large-scale programmable photonic circuits."
- (2026, [OpenAlex](s2:ba3b770d52c8e3dd1970cfd93e2012e999456381)) "However, harnessing this interference requires more than generating single photons, as they must remain mutually indistinguishable: a fragile condition that is hard to maintain within the technically demanding framework of a space mission, which includes a rocket launch, strong thermal drifts, and radiation."
- (2026, [OpenAlex](s2:31190ba328b7034b287b613b9ff109cb24593833)) "However, most on-chip polarization controllers still rely on traditional blind-search methods, whereas analytical optical-computing approaches remain insufficiently explored, particularly with respect to calibration and endless polarization control."
- (2026, [doi](https://doi.org/10.1364/josaa.608366)) "However, PCM weights mainly rely on absorption-based transmittance modulation, which is intrinsically more suitable for non-negative weights."
- (2026, [arXiv:2602.08269](https://arxiv.org/abs/2602.08269)) "However, their application has been hindered by the low analog accuracy due to the electro-optic distortion, material nonlinearities, and signal-to-noise ratios."

## 7. Falsifiable hypotheses

### PDE-H1
- **Hypothesis:** A photonic linear solver used as a preconditioner inside a digital iterative solver reduces iteration count by more than 3x for a 2D Poisson problem, with total energy below the digital-only baseline when laser wall-plug and conversion energy are included.
- **Falsified if:** Total energy at matched residual exceeds the digital baseline.

### PDE-H2
- **Hypothesis:** Closed-loop optical feedback calibration holds effective solver precision above 6 bits over 8 hours under +/-2 C ambient swings without per-iteration digital recalibration.
- **Falsified if:** Precision drops below 4 bits within 1 hour under the same conditions.

## 8. Protocol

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

## Appendix: most-cited papers in corpus

- 1931: Quantum Mechanics of Electrons in Crystal Lattices (-, 1044 cit., [doi](https://doi.org/10.1098/RSPA.1931.0019), evidence: unspecified)
- 1997: Discrete Breathers (-, 888 cit., [doi](https://doi.org/10.1016/S0370-1573(97)00068-9), evidence: simulation)
- 2004: Open quantum systems (-, 547 cit., [doi](https://doi.org/10.1142/S0218301394000164), evidence: unspecified)
- 2020: Analogue computing with metamaterials (Nature Reviews Materials, 397 cit., [doi](https://doi.org/10.1038/s41578-020-00243-2), evidence: unspecified)
- 2015: Perfect optics with imperfect components (-, 299 cit., [doi](https://doi.org/10.1364/OPTICA.2.000747), evidence: measured)
- 2006: Traceable 2-D Finite-Element Simulation of the Whispering-Gallery Modes of Axisymmetric Electromagnetic Resonators (IEEE transactions on microwave theory and techniques, 294 cit., [doi](https://doi.org/10.1109/TMTT.2007.897850), evidence: both)
- 2012: Information Transmission Using the Nonlinear Fourier Transform, Part I: Mathematical Tools (IEEE Transactions on Information Theory, 289 cit., [doi](https://doi.org/10.1109/TIT.2014.2321143), evidence: unspecified)
- 2019: A generalized model for description of propagation pulses in optical fiber (Optik (Stuttgart), 282 cit., [doi](https://doi.org/10.1016/J.IJLEO.2019.05.069), evidence: measured)
- 2023: Integrated lithium niobate microwave photonic processing engine (Nature, 223 cit., [doi](https://doi.org/10.1038/s41586-024-07078-9), evidence: measured)
- 2019: Canceling Thermal Cross-Talk Effects in Photonic Integrated Circuits (Journal of Lightwave Technology, 107 cit., [doi](https://doi.org/10.1109/JLT.2019.2892512), evidence: simulation)
- 2016: 60  dB high-extinction auto-configured Mach-Zehnder interferometer. (Optics Letters, 105 cit., [doi](https://doi.org/10.1364/OL.41.005318), evidence: measured)
- 2020: The diamond mesh, a phase-error- and loss-tolerant field-programmable MZI-based optical processor for optical neural networks. (Optics Express, 77 cit., [doi](https://doi.org/10.1364/oe.395441), evidence: measured)
- 2020: Parallel Programming of an Arbitrary Feedforward Photonic Network (IEEE Journal of Selected Topics in Quantum Electronics, 66 cit., [doi](https://doi.org/10.1109/jstqe.2020.2997849), evidence: both)
- 2020: Theoretical and Experimental Analysis of a 4 × 4 Reconfigurable MZI-Based Linear Optical Processor (Journal of Lightwave Technology, 64 cit., [doi](https://doi.org/10.1109/JLT.2020.2966949), evidence: both)
- 2019: A Single Layer Neural Network Implemented by a $4\times 4$ MZI-Based Optical Processor (IEEE Photonics Journal, 61 cit., [doi](https://doi.org/10.1109/JPHOT.2019.2952562), evidence: both)
- 2020: Analyzing and generating multimode optical fields using self-configuring networks (Optica, 57 cit., [doi](https://doi.org/10.1364/optica.391592), evidence: unspecified)
- 2026: Unifying Physical Backpropagation (arXiv.org, 7 cit., [doi](https://doi.org/10.48550/arXiv.2608.11585), evidence: both)
- 2026: Universal Broadband Linear Optical Transformations by an Interlaced Structured Integrated Photonic Processor (-, 2 cit., [OpenAlex](s2:7bd76a2236a8bfad83e163ad4beb47fe128f12af), evidence: measured)
- 2026: Light pulse propagation through a dielectric slab. I. Retarded integral equations and their local finite-difference solution (-, 1 cit., [OpenAlex](s2:d6103732b81541cae23b48639ec315dbbdd6a106), evidence: both)
- 2026: Cosmological Correlators from Scattering Amplitudes: A Review (-, 1 cit., [OpenAlex](s2:81575d2621ead48cfdd85584054fd223689ad1f5), evidence: unspecified)

## Method notes

OpenAlex counts use the title_and_abstract.search filter. Crossref counts are bag-of-words relevance totals and are not boolean, so treat them as noise-level context. Metric mentions are regex-detected in abstracts, so they show what authors *report up front*, not what the full papers contain.
