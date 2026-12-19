# Venture: PFAS Fluorine-Balance Audit

| | |
|---|---|
| **Status** | idea |
| **Built on** | [pfas-mass-balance-mineralization](../domains/climate-materials/paths/pfas-mass-balance-mineralization/), [FINDINGS §3.1](../FINDINGS.md#31-climate-materials--remediation--hub) |
| **Opened** | 2026-12-18 |
| **Last updated** | 2026-12-18 |

*Seeded from the findings as a worked example of the venture template. Everything below is a starting hypothesis, not validated.*

## One-liner

Independent verification that a PFAS destruction technology actually mineralizes fluorine, measuring all four compartments (aqueous F⁻, residual organic F, gas phase, solids/walls) rather than parent disappearance.

## Problem

None of the 20 abstracts claiming ≥90% PFAS destruction reports a fluorine mass balance, and only 1.7% of degradation papers look at volatile fluorocarbons. Treatment vendors, utilities and regulators cannot tell real destruction from conversion into shorter chains or into CHF3, a gas with GWP ~12,400+.

## Insight / unfair advantage

The measurement stack (19F-NMR, combustion ion chromatography/TOF, LC-HRMS, sealed-headspace FTIR/GC-MS) exists, but nobody packages it as a standard audit. The repo's protocol already defines a four-compartment balance and its kill criteria.

## Offering

- Fluorine-balance audit of a vendor's process on standard feeds (PFOA, PFBA, TFA)
- A published audit protocol and pass/fail certificate
- Later: a reference reactor for in-house TFA/HALT benchmarking

## Customers and market

- PFAS treatment technology vendors who need credible claims
- Water utilities and remediation contractors running procurement
- Regulators and standards bodies writing destruction-efficiency rules

## Riskiest assumptions → cheapest tests

| Assumption | Test | Kill signal | Status |
|---|---|---|---|
| Vendors want third-party balance data | 10 discovery calls with treatment vendors and utilities | <3 would pay or require it | untested |
| Head-group routes really leave substantial organic F (C-H2) | Run the C-H2 comparison on one feed | <2% residual organic F across routes | untested |
| A four-compartment audit can be run at sellable cost | Cost out a single audit from the protocol | >$50k per audit | untested |

## Competition and prior art

*To do: commercial PFAS analytical labs, EPA methods (OTM-45, Method 1621), academic mass-balance groups.*

## Next steps

- [ ] Map the existing analytical labs and the methods they already offer
- [ ] Check what destruction-efficiency rules currently require (EU/US)

## Log

- 2026-12-18: opened from the findings consolidation.
