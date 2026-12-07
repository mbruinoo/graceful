#!/usr/bin/env python3
"""Search: permutation sigma of R = [1,2m+2] minus {al, al+m+1} with jumps r - sigma(r) = [-m,m] minus {0},
sigma made of P reflection pieces sigma(r) = c_p - r on consecutive runs of R.
Usage: cpieces2.py m al P [time]"""
import sys
from ortools.sat.python import cp_model
m, al, P = map(int, sys.argv[1:4]); tl = float(sys.argv[4]) if len(sys.argv) > 4 else 30
k = 2 * m + 2
R = [r for r in range(1, k + 1) if r not in (al, al + m + 1)]; n = len(R)
M = cp_model.CpModel()
c = [M.NewIntVar(0, 2 * k + 2, f"c{p}") for p in range(P)]
piece = [M.NewIntVar(0, P - 1, f"p{i}") for i in range(n)]
M.Add(piece[0] == 0); M.Add(piece[-1] == P - 1)
for i in range(n - 1):
    M.Add(piece[i + 1] >= piece[i]); M.Add(piece[i + 1] <= piece[i] + 1)
sig = []
for i, r in enumerate(R):
    t = M.NewIntVar(1, k, ""); M.Add(t != al); M.Add(t != al + m + 1)
    for p in range(P):
        b = M.NewBoolVar(""); M.Add(piece[i] == p).OnlyEnforceIf(b); M.Add(piece[i] != p).OnlyEnforceIf(b.Not())
        M.Add(t == c[p] - r).OnlyEnforceIf(b)
    sig.append(t)
M.AddAllDifferent(sig)
jm = [M.NewIntVar(-m, m, "") for _ in R]
for j, t, r in zip(jm, sig, R): M.Add(j == r - t); M.Add(j != 0)
M.AddAllDifferent(jm)
S = cp_model.CpSolver(); S.parameters.max_time_in_seconds = tl; S.parameters.num_workers = 4
st = S.Solve(M)
if st in (cp_model.OPTIMAL, cp_model.FEASIBLE):
    pcs = {}
    for i, r in enumerate(R): pcs.setdefault(S.Value(piece[i]), []).append(r)
    print(m, al, P, "SAT", [(v[0], v[-1], S.Value(c[p])) for p, v in sorted(pcs.items())])
else: print(m, al, P, S.StatusName(st))
