"""Robustness of a repressilator (Elowitz & Leibler 2000 style, 6 ODEs, dimensionless) to parameter uncertainty.

dm_i/dt = -m_i + alpha/(1+p_j^n) + alpha0 ;  dp_i/dt = beta (m_i - p_i)   (j = repressor of gene i)
Parameters: alpha (max transcription), alpha0 (leak), beta (protein/mRNA decay ratio), n (Hill coefficient).
Question: with log-uniform parameter uncertainty of a given factor around a nominal point, what fraction of
parameter draws still oscillates, and which parameter dominates the loss of oscillation?
A draw "oscillates" if the late-time peak-to-peak amplitude of p_1 exceeds 5% of its mean AND a limit cycle is
sustained (amplitude in the last quarter within 20% of the previous quarter). Pure numerics, seeded.
"""
import json
import numpy as np
from scipy.integrate import solve_ivp
from scipy.stats import spearmanr

rng = np.random.default_rng(7)

def rhs(t, y, a, a0, b, n):
    m, p = y[:3], y[3:]
    rep = np.roll(p, 1)  # gene i repressed by protein i-1
    return np.concatenate([-m + a / (1 + rep**n) + a0, b * (m - p)])

def oscillates(a, a0, b, n):
    y0 = np.array([0, 0, 0, 1.0, 2.0, 3.0])
    T = 400.0
    sol = solve_ivp(rhs, (0, T), y0, args=(a, a0, b, n), t_eval=np.linspace(0, T, 4000), rtol=1e-6, atol=1e-9)
    if not sol.success:
        return False, 0.0
    p = sol.y[3]
    q3, q4 = p[2000:3000], p[3000:]
    amp3, amp4 = np.ptp(q3), np.ptp(q4)
    rel = amp4 / max(p[2000:].mean(), 1e-9)
    return bool(rel > 0.05 and abs(amp4 - amp3) < 0.2 * max(amp3, 1e-9)), float(rel)

nominal = {"alpha": 216.0, "alpha0": 0.216, "beta": 0.2, "n": 2.0}
print("nominal oscillates:", oscillates(*nominal.values()))
results = {"nominal_oscillates": oscillates(*nominal.values())[0], "by_factor": []}
for factor in [1.5, 2.0, 4.0]:
    N = 400
    lo = {k: np.log(v / factor) for k, v in nominal.items()}
    hi = {k: np.log(v * factor) for k, v in nominal.items()}
    draws = {k: np.exp(rng.uniform(lo[k], hi[k], N)) for k in nominal}
    draws["n"] = np.clip(draws["n"], 1.0, 6.0)
    ok, rel = [], []
    for i in range(N):
        o, r = oscillates(draws["alpha"][i], draws["alpha0"][i], draws["beta"][i], draws["n"][i])
        ok.append(o); rel.append(r)
    ok = np.array(ok)
    corr = {k: float(spearmanr(draws[k], ok.astype(float))[0]) for k in nominal}
    frac = float(ok.mean())
    se = float(np.sqrt(frac * (1 - frac) / N))
    results["by_factor"].append({"factor": factor, "draws": N, "frac_oscillating": frac, "binomial_se": se,
                                 "spearman_with_oscillation": corr})
    print(f"x{factor}: {frac:.3f} +- {se:.3f}  spearman {({k: round(v,2) for k,v in corr.items()})}")
json.dump(results, open("repressilator_robustness_results.json", "w"), indent=1)
