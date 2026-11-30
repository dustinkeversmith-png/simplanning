"""EXP-B4c: fragment (cluster/increment) expansion vs exact FCI on linear hydrogen chains, STO-3G.

Open chain of N equally spaced H atoms (spacing R, Angstrom). An isolated fragment of m atoms is solved exactly by
FCI, and in a uniform open chain every contiguous m-atom window is identical, so the size-k fragment estimate is
    E_est(N,k) = (N-k+1) E(k) - (N-k) E(k-1)        (inclusion-exclusion over overlapping windows)
(k=1 gives N*E(1) = non-interacting atoms). Reference: E_FCI(N). Error per atom = (E_est - E_FCI)/N.
Multi-reference character: S_NO = natural-orbital occupation entropy of the FCI 1-RDM,
    S_NO = 2 * sum_i s(n_i/2),  s(x) = -x ln x - (1-x) ln(1-x),
a per-state measure of correlation strength (NOT a bipartite entanglement entropy).
Caveats built in: minimal basis STO-3G, neutral fragments only, no environment embedding.
"""
import json, sys, time
import numpy as np
from pyscf import gto, scf, fci

N = int(sys.argv[1]) if len(sys.argv) > 1 else 10
RS = [float(x) for x in sys.argv[2].split(",")] if len(sys.argv) > 2 else [0.8, 1.0, 1.5, 2.0, 2.5, 3.0]

def chain_energy(m, R, want_rdm=False):
    mol = gto.M(atom=[("H", (0, 0, i * R)) for i in range(m)], basis="sto-3g", spin=m % 2, unit="Angstrom", verbose=0)
    mf = scf.ROHF(mol) if m % 2 else scf.RHF(mol)
    mf.kernel()
    cis = fci.FCI(mf)
    e, ci = cis.kernel()
    if want_rdm:
        rdm1 = cis.make_rdm1(ci, mol.nao, mol.nelec)
        return float(e), np.linalg.eigvalsh(rdm1)
    return float(e), None

def s_no(occ):
    x = np.clip(np.asarray(occ) / 2.0, 1e-12, 1 - 1e-12)
    return float(2 * np.sum(-x * np.log(x) - (1 - x) * np.log(1 - x)))

results = []
for R in RS:
    t0 = time.time()
    E = {}
    for m in range(1, N + 1):
        e, occ = chain_energy(m, R, want_rdm=(m == N))
        E[m] = e
        if m == N:
            sno = s_no(occ)
    est = {k: (N - k + 1) * E[k] - (N - k) * E[k - 1] if k > 1 else N * E[1] for k in range(1, N)}
    est[N] = E[N]
    err = {str(k): (est[k] - E[N]) / N for k in range(1, N + 1)}
    results.append({"R": R, "N": N, "E_fci": E[N], "S_NO": sno, "S_NO_per_atom": sno / N,
                    "err_per_atom_by_k": err, "E_fragments": {str(m): E[m] for m in E}})
    print(f"R={R:<4} S_NO/atom={sno/N:.3f} | err/atom: k=2:{err['2']:+.2e} k=4:{err['4']:+.2e} k=6:{err['6']:+.2e} k={N-2}:{err[str(N-2)]:+.2e}  ({time.time()-t0:.0f}s)", flush=True)
json.dump(results, open(f"hydrogen_chain_fragments_N{N}_results.json", "w"), indent=1)
