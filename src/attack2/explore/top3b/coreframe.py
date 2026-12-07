#!/usr/bin/env python3
"""Core-frame test.  k = 2m+1+s legs: a core of n = 2m+1-s+e zigzag legs whose second labels,
third lengths and second lengths are three intervals of width n (positions free), plus k-n free legs
(any directions).  Usage: coreframe.py m s [e] [time] [--fixb lo] """
import sys
sys.dont_write_bytecode = True
sys.path.insert(0, "../top3")
from sat3 import build, check
from ortools.sat.python import cp_model

m, s = int(sys.argv[1]), int(sys.argv[2])
e = int(sys.argv[3]) if len(sys.argv) > 3 else 0
tl = float(sys.argv[4]) if len(sys.argv) > 4 else 60
k = 2 * m + 1 + s; n = 2 * m + 1 - s + e
lo, hi = m + 1, m + 3 * k
CPS = '--cp' in sys.argv


def extra(M, x, L2, L3, s2, s3):
    x0 = M.NewIntVar(lo - 1, hi, "x0"); y0 = M.NewIntVar(lo - 1, hi, "y0"); z0 = M.NewIntVar(lo - 1, hi, "z0")
    core = [M.NewBoolVar(f"core{i}") for i in range(k)]
    M.Add(sum(core) == n)
    for i in range(k):
        M.Add(s2[i] == 0).OnlyEnforceIf(core[i]); M.Add(s3[i] == 1).OnlyEnforceIf(core[i])
        M.Add(x[i][1] >= x0 + 1).OnlyEnforceIf(core[i]); M.Add(x[i][1] <= x0 + n).OnlyEnforceIf(core[i])
        M.Add(L3[i] >= y0 + 1).OnlyEnforceIf(core[i]); M.Add(L3[i] <= y0 + n).OnlyEnforceIf(core[i])
        M.Add(L2[i] >= z0 + 1).OnlyEnforceIf(core[i]); M.Add(L2[i] <= z0 + n).OnlyEnforceIf(core[i])
        if CPS:
            # core c - x0 - y0 - (n+1) and a - x0 - z0 - (n+1) lie in [-m, m] minus the central comb
            okv = [t for t in range(-m, m + 1) if not (abs(t) <= s - 1 and (t - s + 1) % 2 == 0)]
            u = M.NewIntVar(-3 * hi, 3 * hi, ""); w = M.NewIntVar(-3 * hi, 3 * hi, "")
            M.Add(u == x[i][2] - x0 - y0 - (n + 1)); M.Add(w == x[i][0] - x0 - z0 - (n + 1))
            uu = M.NewIntVarFromDomain(cp_model.Domain.FromValues(okv), ""); ww = M.NewIntVarFromDomain(cp_model.Domain.FromValues(okv), "")
            M.Add(u == uu).OnlyEnforceIf(core[i]); M.Add(w == ww).OnlyEnforceIf(core[i])
    extra.v = (x0, y0, z0, core)


M, x = build(m, k, "**", extra)
S = cp_model.CpSolver(); S.parameters.max_time_in_seconds = tl; S.parameters.num_workers = 4
r = S.Solve(M)
print(m, s, e, S.StatusName(r))
if r in (cp_model.OPTIMAL, cp_model.FEASIBLE):
    legs = [[S.Value(v) for v in l] for l in x]
    assert check(m, k, legs)
    x0, y0, z0, core = extra.v
    print("bands: b", S.Value(x0) + 1, "p", S.Value(y0) + 1, "q", S.Value(z0) + 1, "width", n)
    for i, (a, b, c) in enumerate(sorted(legs, key=lambda l: l[1])):
        print(f"({a},{b},{c}) L2={abs(a-b)} L3={abs(b-c)}")
