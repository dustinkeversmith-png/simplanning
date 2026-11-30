"""EXP-B4b: corrected fragment estimators, TFIM and XX chains (exact diagonalisation).

Estimator A (previous): open block differences  e_A(k) = E_open(k) - E_open(k-1)
Estimator B (corrected): periodic fragment      e_B(k) = E_ring(k) / k   (removes boundary energy by construction)
Exact references: TFIM  e = -(1/pi) Int_0^pi sqrt(1+h^2+2h cos q) dq   (J=1, H=-sum ZZ - h sum X)
                  XX    e = -4/pi                                       (H = sum XX+YY, Pauli)
Entanglement: von Neumann entropy of a half-ring cut (two boundaries) of the N=14 ring ground state.
For each (model, parameter, estimator) we fit the error for k=6..14 as exponential exp(-k/xi) vs power law k^-a
and report which fits better by R^2 on the log-error. Pure numerics.
"""
import json
import numpy as np
from scipy.sparse import kron, identity, csr_matrix
from scipy.sparse.linalg import eigsh
from scipy.integrate import quad

X = csr_matrix([[0, 1], [1, 0]], dtype=float)
Y = csr_matrix([[0, -1j], [1j, 0]], dtype=complex)
Z = csr_matrix([[1, 0], [0, -1]], dtype=float)
I2 = identity(2, format="csr")

def op(o, i, n):
    m = identity(1, format="csr")
    for j in range(n):
        m = kron(m, o if j == i else I2, format="csr")
    return m

def bonds(n, ring):
    return [(i, i + 1) for i in range(n - 1)] + ([(n - 1, 0)] if ring and n >= 3 else [])

def ham(model, n, h, ring):
    H = csr_matrix((2**n, 2**n), dtype=complex)
    if model == "TFIM":
        for i, j in bonds(n, ring):
            H = H - op(Z, i, n) @ op(Z, j, n)
        for i in range(n):
            H = H - h * op(X, i, n)
    else:  # XX
        for i, j in bonds(n, ring):
            H = H + op(X, i, n) @ op(X, j, n) + op(Y, i, n) @ op(Y, j, n)
    return H

def ground(model, n, h, ring):
    if n == 1:
        return (-h if model == "TFIM" else 0.0), None
    if n == 2 and ring:
        ring = False  # a 2-site "ring" is just one bond
    H = ham(model, n, h, ring)
    w, v = eigsh(H, k=1, which="SA")
    return float(w[0].real), v[:, 0]

def e_exact(model, h):
    if model == "XX":
        return -4 / np.pi
    return -quad(lambda q: np.sqrt(1 + h * h + 2 * h * np.cos(q)), 0, np.pi)[0] / np.pi

def entropy_ring(model, n, h):
    _, v = ground(model, n, h, True)
    s = np.linalg.svd(v.reshape(2 ** (n // 2), -1), compute_uv=False) ** 2
    s = s[s > 1e-14]
    return float(-(s * np.log(s)).sum())

def fit(ks, errs):
    ks = np.array(ks, float); le = np.log(np.maximum(errs, 1e-16))
    def r2(x):
        A = np.vstack([x, np.ones_like(x)]).T
        c, *_ = np.linalg.lstsq(A, le, rcond=None)
        res = le - A @ c
        return 1 - res.var() / le.var(), c[0]
    r_exp, s_exp = r2(ks); r_pow, s_pow = r2(np.log(ks))
    return {"r2_exponential": float(r_exp), "r2_power": float(r_pow),
            "better": "exponential" if r_exp > r_pow else "power",
            "exp_slope": float(s_exp), "power_exponent": float(s_pow)}

cases = [("TFIM", h) for h in [0.3, 0.6, 0.8, 1.0, 1.5, 2.0]] + [("XX", 0.0)]
KS = list(range(3, 15))
out = []
for model, h in cases:
    ei = e_exact(model, h)
    Eo = {k: ground(model, k, h, False)[0] for k in range(1, 15)}
    Er = {k: ground(model, k, h, True)[0] for k in KS}
    errA = {k: abs((Eo[k] - Eo[k - 1]) - ei) for k in range(3, 15)}
    errB = {k: abs(Er[k] / k - ei) for k in KS}
    ks_fit = list(range(6, 15))
    rec = {"model": model, "h": h, "S_halfring_N14": entropy_ring(model, 14, h), "e_exact": ei,
           "A_open_diff": {"err": {str(k): errA[k] for k in errA}, "fit": fit(ks_fit, [errA[k] for k in ks_fit])},
           "B_ring": {"err": {str(k): errB[k] for k in errB}, "fit": fit(ks_fit, [errB[k] for k in ks_fit])}}
    out.append(rec)
    print(f"{model} h={h:<4} S={rec['S_halfring_N14']:.3f} | A k=14:{errA[14]:.1e} ({rec['A_open_diff']['fit']['better']}) | "
          f"B k=14:{errB[14]:.1e} ({rec['B_ring']['fit']['better']}, exp={rec['B_ring']['fit']['exp_slope']:.2f}, pow={rec['B_ring']['fit']['power_exponent']:.2f})")
json.dump(out, open("fragments_corrected_results.json", "w"), indent=1)
