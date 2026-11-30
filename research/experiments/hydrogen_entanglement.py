"""Bipartite (left half | right half of sites) entanglement entropy of the FCI ground state of H_N chains.

Basis for the cut: Loewdin-orthogonalised atomic site orbitals. The FCI vector is rotated from MO to site basis,
then the Schmidt matrix between left-site and right-site Fock spaces is built with the fermionic sign
(-1)^{n_alpha(R) * n_beta(L)} from reordering alpha_L alpha_R beta_L beta_R -> (alpha_L beta_L)(alpha_R beta_R).
Validation: a single Slater determinant must reproduce the free-fermion formula from the left-block 1-RDM.
"""
import json, sys
import numpy as np
from scipy.linalg import fractional_matrix_power
from pyscf import gto, scf, fci
from pyscf.fci import cistring

def schmidt_entropy(ci, norb, nelec, nL):
    na, nb = nelec
    sa = cistring.make_strings(range(norb), na)
    sb = cistring.make_strings(range(norb), nb)
    maskL = (1 << nL) - 1
    pc = lambda x: bin(int(x)).count("1")
    Lkeys, Rkeys, entries = {}, {}, []
    for ia, a in enumerate(sa):
        aL, aR = int(a) & maskL, int(a) >> nL
        for ib, b in enumerate(sb):
            c = ci[ia, ib]
            if abs(c) < 1e-14:
                continue
            bL, bR = int(b) & maskL, int(b) >> nL
            sign = -1.0 if (pc(aR) * pc(bL)) % 2 else 1.0
            lk = Lkeys.setdefault((aL, bL), len(Lkeys))
            rk = Rkeys.setdefault((aR, bR), len(Rkeys))
            entries.append((lk, rk, sign * c))
    M = np.zeros((len(Lkeys), len(Rkeys)))
    for lk, rk, v in entries:
        M[lk, rk] += v
    s2 = np.linalg.svd(M, compute_uv=False) ** 2
    s2 = s2[s2 > 1e-14]
    return float(-(s2 * np.log(s2)).sum()), float(s2.sum())

def setup(N, R):
    mol = gto.M(atom=[("H", (0, 0, i * R)) for i in range(N)], basis="sto-3g", unit="Angstrom", verbose=0)
    mf = scf.RHF(mol); mf.kernel()
    S = mol.intor("int1e_ovlp")
    X = fractional_matrix_power(S, -0.5).real          # Loewdin site orbitals in the AO basis
    u = mf.mo_coeff.T @ S @ X                           # u[i,j] = <MO_i | site_j>
    return mol, mf, u

def validate(N=6, R=1.2):
    mol, mf, u = setup(N, R)
    na = nb = N // 2
    ci_mo = np.zeros((cistring.num_strings(N, na),) * 2); ci_mo[0, 0] = 1.0   # HF determinant
    ci_site = fci.addons.transform_ci(ci_mo, (na, nb), u)
    S_mine, norm = schmidt_entropy(ci_site, N, (na, nb), N // 2)
    # free-fermion reference: eigenvalues of the left-block 1-RDM (per spin) in the site basis
    occ = mf.mo_occ > 0
    P = (u[occ].T @ u[occ])                              # alpha 1-RDM in site basis
    nu = np.linalg.eigvalsh(P[: N // 2, : N // 2]); nu = np.clip(nu, 1e-12, 1 - 1e-12)
    S_ref = float(2 * np.sum(-nu * np.log(nu) - (1 - nu) * np.log(1 - nu)))
    print(f"validation (HF determinant, N={N}): schmidt={S_mine:.6f} free-fermion={S_ref:.6f} norm={norm:.6f}")
    return abs(S_mine - S_ref) < 1e-6

if __name__ == "__main__":
    assert validate(), "entropy routine failed validation"
    N = int(sys.argv[1]) if len(sys.argv) > 1 else 10
    RS = [float(x) for x in sys.argv[2].split(",")]
    out = []
    for R in RS:
        mol, mf, u = setup(N, R)
        cis = fci.FCI(mf); e, ci = cis.kernel()
        ci_site = fci.addons.transform_ci(ci, (N // 2, N // 2), u)
        S, norm = schmidt_entropy(ci_site, N, (N // 2, N // 2), N // 2)
        out.append({"N": N, "R": R, "E_fci": float(e), "S_half": S, "norm": norm})
        print(f"R={R:<4} S_half={S:.4f} (norm {norm:.6f})", flush=True)
    json.dump(out, open(f"hydrogen_entanglement_N{N}_results.json", "w"), indent=1)
