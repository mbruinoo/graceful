#!/usr/bin/env python3
"""Affine families for the K-leg problem: permutation tau of R = [1,2m+1] minus {m+1} with
sums r + tau(r) = [m+2, 3m+2] minus {2m+2}, made of P translation pieces tau(r) = r + d_p on
consecutive runs of R.  m = 4a + res; run p ends at R-index E_p = ue*a + ve, d_p = ud*a + vd (shared).
Usage: cpfam.py res P 'a1,a2,a3' [time]"""
import sys
from ortools.sat.python import cp_model
res, P = int(sys.argv[1]), int(sys.argv[2]); As = [int(x) for x in sys.argv[3].split(",")]
tl = float(sys.argv[4]) if len(sys.argv) > 4 else 60
M = cp_model.CpModel()
ue = [M.NewIntVar(0, 8, "") for p in range(P)]; ve = [M.NewIntVar(-12, 12, "") for p in range(P)]
ud = [M.NewIntVar(-8, 8, "") for p in range(P)]; vd = [M.NewIntVar(-12, 12, "") for p in range(P)]
for a in As:
    m = 4 * a + res; R = [r for r in range(1, 2 * m + 2) if r != m + 1]; n = len(R)
    E = [ue[p] * a + ve[p] for p in range(P)]
    M.Add(E[P - 1] == n)
    for p in range(P - 1): M.Add(E[p] >= 1 if p == 0 else E[p] > E[p - 1])
    M.Add(E[0] >= 1)
    for p in range(1, P): M.Add(E[p] > E[p - 1])
    tau = []; sums = []
    for i, r in enumerate(R, start=1):
        # piece index of position i: number of E_p < i
        t = M.NewIntVar(1, 2 * m + 1, ""); M.Add(t != m + 1)
        bs = []
        for p in range(P):
            b = M.NewBoolVar(""); bs.append(b)
            # i in piece p  <=>  E_{p-1} < i <= E_p
            if p > 0: M.Add(E[p - 1] < i).OnlyEnforceIf(b)
            M.Add(E[p] >= i).OnlyEnforceIf(b)
            M.Add(t == r + ud[p] * a + vd[p]).OnlyEnforceIf(b)
        M.AddExactlyOne(bs)
        tau.append(t)
        s = M.NewIntVar(m + 2, 3 * m + 2, ""); M.Add(s == t + r); M.Add(s != 2 * m + 2); sums.append(s)
    M.AddAllDifferent(tau); M.AddAllDifferent(sums)
S = cp_model.CpSolver(); S.parameters.max_time_in_seconds = tl; S.parameters.num_workers = 4
st = S.Solve(M)
if st in (cp_model.OPTIMAL, cp_model.FEASIBLE):
    print(res, P, "SAT", [(S.Value(ue[p]), S.Value(ve[p]), S.Value(ud[p]), S.Value(vd[p])) for p in range(P)])
else: print(res, P, S.StatusName(st))
