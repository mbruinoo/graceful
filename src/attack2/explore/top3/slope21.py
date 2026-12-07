#!/usr/bin/env python3
"""Zigzag blocks with B = [m+1, m+k]; minimise the number of distinct values of c - 2b plus of a + b
(pieces where c doubles b and a reflects b).  Usage: slope21.py m k [time]"""
import sys
sys.dont_write_bytecode = True
from ortools.sat.python import cp_model
from families import is_block
m, k = int(sys.argv[1]), int(sys.argv[2]); tl = float(sys.argv[3]) if len(sys.argv) > 3 else 60
lo, hi = m + 1, m + 3 * k
M = cp_model.CpModel()
b = [m + 1 + i for i in range(k)]
c = [M.NewIntVar(m + k + 1, hi, "") for i in range(k)]; a = [M.NewIntVar(m + k + 1, hi, "") for i in range(k)]
M.AddAllDifferent(c + a)
L2 = [M.NewIntVar(lo, hi, "") for i in range(k)]; L3 = [M.NewIntVar(lo, hi, "") for i in range(k)]
for i in range(k):
    M.Add(L2[i] == a[i] - b[i]); M.Add(L3[i] == c[i] - b[i]); M.Add(c[i] < a[i])
M.AddAllDifferent(a + L2 + L3)
cost = []
for name, expr, rng in (("u", lambda i: c[i] - 2 * b[i], range(-3 * k - 2 * m, 3 * k + m)), ("v", lambda i: a[i] + b[i], range(2 * m, 2 * m + 5 * k))):
    used = {}
    for i in range(k):
        e = M.NewIntVar(min(rng), max(rng), ""); M.Add(e == expr(i))
        for val in rng:
            pass
    # distinct-count via pairwise "same" booleans: leg i is a 'leader' if no earlier leg has the same value
    vals = [M.NewIntVar(min(rng), max(rng), "") for i in range(k)]
    for i in range(k): M.Add(vals[i] == expr(i))
    for i in range(k):
        same = []
        for j in range(i):
            z = M.NewBoolVar(""); M.Add(vals[i] == vals[j]).OnlyEnforceIf(z); M.Add(vals[i] != vals[j]).OnlyEnforceIf(z.Not()); same.append(z)
        lead = M.NewBoolVar("")
        if same:
            M.AddBoolOr(same + [lead])
        else:
            M.Add(lead == 1)
        cost.append(lead)
M.Minimize(sum(cost))
S = cp_model.CpSolver(); S.parameters.max_time_in_seconds = tl; S.parameters.num_workers = 8
r = S.Solve(M)
print(S.StatusName(r), "cost", S.ObjectiveValue() if r in (cp_model.OPTIMAL, cp_model.FEASIBLE) else None)
if r in (cp_model.OPTIMAL, cp_model.FEASIBLE):
    legs = [(S.Value(a[i]), b[i], S.Value(c[i])) for i in range(k)]
    assert is_block(m, k, legs)
    for x1, x2, x3 in legs: print(f"b={x2:4d} c={x3:4d} a={x1:4d}  c-2b={x3-2*x2:4d} a+b={x1+x2:4d}  L3={x3-x2:4d} L2={x1-x2:4d}")
