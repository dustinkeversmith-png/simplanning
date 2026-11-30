"""Do fragment (cluster-expansion) energies converge, and does it track entanglement?

Model: open transverse-field Ising chain H = -sum Z_i Z_{i+1} - h sum X_i  (J=1, critical at h=1).
Fragment estimate of the bulk energy per site from contiguous blocks of size k:
    e_k = E0(k) - E0(k-1)        (exact diagonalisation of each block)
Exact thermodynamic limit (free fermions): e_inf = -(1/pi) * Int_0^pi sqrt(1 + h^2 + 2h cos q) dq
Entanglement: half-chain von Neumann entropy of the ground state of an N=14 open chain.
Everything here is measured by exact numerics; nothing is assumed.
"""
import json
import numpy as np
from scipy.sparse import kron, identity, csr_matrix
from scipy.sparse.linalg import eigsh
from scipy.integrate import quad

X = csr_matrix([[0, 1], [1, 0]], dtype=float)
Z = csr_matrix([[1, 0], [0, -1]], dtype=float)
I2 = identity(2, format="csr")

def op(o, i, n):
    m = identity(1, format="csr")
    for j in range(n):
        m = kron(m, o if j == i else I2, format="csr")
    return m

def ham(n, h):
    H = csr_matrix((2**n, 2**n))
    for i in range(n - 1):
        H = H - op(Z, i, n) @ op(Z, i + 1, n)
    for i in range(n):
        H = H - h * op(X, i, n)
    return H

def ground(n, h):
    if n == 1:
        return -h, np.array([1.0, 1.0]) / np.sqrt(2)
    w, v = eigsh(ham(n, h), k=1, which="SA")
    return w[0], v[:, 0]

def e_inf(h):
    f = lambda q: np.sqrt(1 + h * h + 2 * h * np.cos(q))
    return -quad(f, 0, np.pi)[0] / np.pi

def entropy(n, h):
    _, v = ground(n, h)
    s = np.linalg.svd(v.reshape(2 ** (n // 2), -1), compute_uv=False) ** 2
    s = s[s > 1e-14]
    return float(-(s * np.log(s)).sum())

out = []
for h in [0.3, 0.6, 0.8, 0.9, 1.0, 1.1, 1.5, 2.0]:
    E = {k: ground(k, h)[0] for k in range(1, 15)}
    ei = e_inf(h)
    errs = {k: abs((E[k] - E[k - 1]) - ei) for k in range(2, 15)}
    out.append({"h": h, "S_half_N14": entropy(14, h), "e_inf": ei,
                "abs_err_by_k": {str(k): float(v) for k, v in errs.items()}})
    print(f"h={h:<4} S={out[-1]['S_half_N14']:.3f} err k=4:{errs[4]:.2e} k=8:{errs[8]:.2e} k=14:{errs[14]:.2e}")
json.dump(out, open("tfim_fragments_results.json", "w"), indent=1)
