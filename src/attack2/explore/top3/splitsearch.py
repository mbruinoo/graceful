#!/usr/bin/env python3
"""Search all-DU top blocks (k legs of length 3, offset m) with a split at T.  Usage: splitsearch.py m k T"""
import sys
sys.dont_write_bytecode = True
from ortools.sat.python import cp_model
from families import is_block
from splits import splits

def run(m, k, T, tl=120, gen=False):
    lo, hi = m + 1, m + 3 * k
    M = cp_model.CpModel()
    b = [M.NewIntVar(lo, hi, "") for i in range(k)]; c = [M.NewIntVar(lo, hi, "") for i in range(k)]
    a = [M.NewIntVar(lo, hi, "") for i in range(k)]
    L2 = [M.NewIntVar(lo, hi, "") for i in range(k)]; L3 = [M.NewIntVar(lo, hi, "") for i in range(k)]
    M.AddAllDifferent(a + b + c); M.AddAllDifferent(a + L2 + L3)
    def g(v):
        z = M.NewBoolVar(""); M.Add(v > T).OnlyEnforceIf(z); M.Add(v <= T).OnlyEnforceIf(z.Not()); return z
    for i in range(k):
        M.Add(L2[i] == a[i] - b[i]); M.Add(L3[i] == c[i] - b[i]); M.Add(c[i] < a[i])
        gb = g(b[i]); M.Add(g(a[i]) == gb + g(L2[i])); M.Add(g(c[i]) == gb + g(L3[i]))
    for i in range(k - 1): M.Add(a[i] > a[i + 1])
    S = cp_model.CpSolver(); S.parameters.max_time_in_seconds = tl; S.parameters.num_workers = 8
    r = S.Solve(M)
    if r in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        legs = [(S.Value(a[i]), S.Value(b[i]), S.Value(c[i])) for i in range(k)]
        assert is_block(m, k, legs) and T in splits(m, legs)
        return "SAT", legs
    return ("UNSAT" if r == cp_model.INFEASIBLE else "UNKNOWN"), None

if __name__ == "__main__":
    m, k, T = map(int, sys.argv[1:4])
    st, legs = run(m, k, T)
    print(st)
    if legs:
        for l in sorted(legs, key=lambda l: l[1]): print(l, "L2", l[0]-l[1], "L3", l[2]-l[1])
