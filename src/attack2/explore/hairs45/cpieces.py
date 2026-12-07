#!/usr/bin/env python3
"""Search: permutation tau of R = [1,2m+1] minus {m+1} made of P translation pieces tau(r) = r + d_p on
consecutive runs of R, with sums r + tau(r) = [m+2, 3m+2] minus {2m+2} (each once).
Usage: cpieces.py m P [time]"""
import sys
from ortools.sat.python import cp_model
m, P = int(sys.argv[1]), int(sys.argv[2]); tl = float(sys.argv[3]) if len(sys.argv) > 3 else 30
R = [r for r in range(1, 2 * m + 2) if r != m + 1]; n = len(R)
M = cp_model.CpModel()
d = [M.NewIntVar(-2 * m - 1, 2 * m + 1, f"d{p}") for p in range(P)]
piece = [M.NewIntVar(0, P - 1, f"p{i}") for i in range(n)]
M.Add(piece[0] == 0); M.Add(piece[-1] == P - 1)
for i in range(n - 1):
    M.Add(piece[i + 1] >= piece[i]); M.Add(piece[i + 1] <= piece[i] + 1)
tau = []
for i, r in enumerate(R):
    t = M.NewIntVar(1, 2 * m + 1, ""); M.Add(t != m + 1)
    for p in range(P):
        b = M.NewBoolVar(""); M.Add(piece[i] == p).OnlyEnforceIf(b); M.Add(piece[i] != p).OnlyEnforceIf(b.Not())
        M.Add(t == r + d[p]).OnlyEnforceIf(b)
    tau.append(t)
M.AddAllDifferent(tau)
sums = [M.NewIntVar(m + 2, 3 * m + 2, "") for _ in R]
for s, t, r in zip(sums, tau, R): M.Add(s == t + r); M.Add(s != 2 * m + 2)
M.AddAllDifferent(sums)
S = cp_model.CpSolver(); S.parameters.max_time_in_seconds = tl; S.parameters.num_workers = 4
st = S.Solve(M)
if st in (cp_model.OPTIMAL, cp_model.FEASIBLE):
    pcs = {}
    for i, r in enumerate(R): pcs.setdefault(S.Value(piece[i]), []).append(r)
    print(m, P, "SAT", [(v[0], v[-1], S.Value(d[p])) for p, v in sorted(pcs.items())])
else: print(m, P, S.StatusName(st))
