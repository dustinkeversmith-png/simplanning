# Energy & Power Systems

**Scope:** extreme-environment energy hardware: supercritical geothermal, long-duration grid storage, liquid-metal heat transport, ultra-wide-bandgap power electronics. Seeded by the Nov 2026 physical-sciences pass (OpenAlex/Crossref/arXiv, 430 papers in total; the photonic PDE path from that pass lives under [computing](../computing/paths/analog-photonic-pde-solvers/)).

There is no `landscape.md` for this domain yet. Writing one is an open thread.

## Key findings

All four paths share one pattern: **long-duration, system-efficiency and reliability numbers are rarely reported**. Viability-gap scores (0-5; higher means more missing):

| Path | Papers | Long-duration | System efficiency | Reliability | Gap score |
|---|---:|---:|---:|---:|---:|
| Supercritical geothermal materials | 85 | 16.5% | 3.5% | 32.9% | 4.12 |
| Long-duration grid storage | 97 | 19.6% | 3.1% | 41.2% | 3.94 |
| MHD liquid-metal transport | 87 | 10.3% | 1.1% | 24.1% | 4.41 |
| UWBG power semiconductors | 85 | 8.2% | 2.4% | 35.3% | 4.23 |

- **Geothermal:** corrosion is tested in clean supercritical water, not in real chloride/H2S brine. SiC dies survive the heat; packaging fails first.
- **Storage:** cycle life is reported; calendar self-discharge during multi-week rest, which decides multi-day economics, is not.
- **MHD:** EM pump efficiency at industrial flow rates is rarely measured end-to-end, and coil cooling costs system efficiency.
- **UWBG:** Ga2O3's breakdown advantage is offset by low thermal conductivity, and record numbers come from small devices.

## Research paths

| Path | Status | Question | Hypotheses |
|---|---|---|---|
| [supercritical-geothermal-materials](paths/supercritical-geothermal-materials/) | protocol-ready | How much worse is real-brine corrosion, and can packaged electronics survive 400 °C? | GEO-H1, GEO-H2 |
| [long-duration-grid-storage](paths/long-duration-grid-storage/) | protocol-ready | Can additives stop iron-anode self-discharge, and can H2 evolution screen it fast? | LDES-H1, LDES-H2 |
| [mhd-liquid-metal-transport](paths/mhd-liquid-metal-transport/) | protocol-ready | Can EM pumps and ultrasonic meters work efficiently and reliably at 600 °C? | MHD-H1, MHD-H2 |
| [uwbg-power-semiconductors](paths/uwbg-power-semiconductors/) | protocol-ready | Do composite substrates fix Ga2O3's thermal limit, and are NiO/Ga2O3 diodes reliable? | UWBG-H1, UWBG-H2 |

## Open threads

- [ ] Write a domain `landscape.md` (growth curves, saturation map) like the other four domains
- [ ] Link geothermal corrosion with supercritical PFAS reactor materials (shared alloys, shared fluoride/chloride attack)
- [ ] Liquid-metal loops as a heat-transfer medium for supercritical geothermal or industrial heat
