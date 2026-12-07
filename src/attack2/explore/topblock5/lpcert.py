"""LP relaxation of the class-block model (edge variables in [0,1]); phase-1 LP gives the infeasibility
measure and dual weights (a Farkas-type certificate) when the relaxation is infeasible.
usage: python3 lpcert.py m k T"""
import sys
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import lil_matrix

def model(m, k, T):
    lo, hi = m + 1, m + 2 * k; E = []
    for u in range(lo, hi + 1):
        for v in range(lo, hi + 1):
            if u == v: continue
            x = abs(u - v)
            if x < lo or x > hi or x >= u: continue
            a, b, c = (v, x, u) if v < u else (u, x, v)
            if T is not None and (a > T) + (b > T) != (c > T): continue
            E.append((u, v))
    Z = list(range(lo, hi + 1)); n = len(E)
    A = lil_matrix((2 * len(Z), n)); bvec = np.zeros(2 * len(Z))
    for j, (u, v) in enumerate(E):
        A[u - lo, j] += 1; A[v - lo, j] += 1                 # label z used once (as u or v)
        A[len(Z) + abs(u - v) - lo, j] += 1; A[len(Z) + v - lo, j] -= 1   # number z: #x=z equals #outer=z ... (u covers itself)
    bvec[:len(Z)] = 1
    return E, Z, A.tocsr(), bvec

def phase1(m, k, T):
    E, Z, A, b = model(m, k, T); n = len(E); r = A.shape[0]
    from scipy.sparse import hstack, identity
    Aeq = hstack([A, identity(r), -identity(r)]).tocsr()
    c = np.concatenate([np.zeros(n), np.ones(2 * r)])
    bounds = [(0, 1)] * n + [(0, None)] * (2 * r)
    res = linprog(c, A_eq=Aeq, b_eq=b, bounds=bounds, method='highs')
    return res, E, Z

if __name__ == "__main__":
    m, k, T = map(int, sys.argv[1:4])
    res, E, Z = phase1(m, k, T)
    print(m, k, T, "phase-1 LP optimum (0 = relaxation feasible):", round(res.fun, 6))
    if res.fun > 1e-7:
        y = res.eqlin.marginals; nz = len(Z)
        print("label weights   :", {z: round(y[i], 3) for i, z in enumerate(Z) if abs(y[i]) > 1e-9})
        print("number weights  :", {z: round(y[nz + i], 3) for i, z in enumerate(Z) if abs(y[nz + i]) > 1e-9})
