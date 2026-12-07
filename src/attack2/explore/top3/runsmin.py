#!/usr/bin/env python3
"""Zigzag blocks with B = [m+1, m+k]; minimise the number of runs of A inside J = [m+k+1, m+3k].
Usage: runsmin.py m k [time]"""
import sys
sys.dont_write_bytecode = True
from ortools.sat.python import cp_model
from families import is_block
m, k = int(sys.argv[1]), int(sys.argv[2]); tl = float(sys.argv[3]) if len(sys.argv) > 3 else 60
lo, hi = m + 1, m + 3 * k
M = cp_model.CpModel()
J = list(range(m + k + 1, m + 3 * k + 1))
isA = {v: M.NewBoolVar("") for v in J}
c = [M.NewIntVar(m + k + 1, hi, "") for i in range(k)]; a = [M.NewIntVar(m + k + 1, hi, "") for i in range(k)]
b = [m + 1 + i for i in range(k)]
M.AddAllDifferent(c + a)
L2 = [M.NewIntVar(lo, hi, "") for i in range(k)]; L3 = [M.NewIntVar(lo, hi, "") for i in range(k)]
for i in range(k):
    M.Add(L2[i] == a[i] - b[i]); M.Add(L3[i] == c[i] - b[i]); M.Add(c[i] < a[i])
M.AddAllDifferent(a + L2 + L3)
# link isA: v in A iff some a[i]==v
for v in J:
    eqs = []
    for i in range(k):
        z = M.NewBoolVar(""); M.Add(a[i] == v).OnlyEnforceIf(z); M.Add(a[i] != v).OnlyEnforceIf(z.Not()); eqs.append(z)
    M.Add(sum(eqs) == isA[v])
starts = []
for v in J:
    s = M.NewBoolVar("")
    if v == J[0]: M.Add(s == isA[v])
    else: M.AddBoolAnd([isA[v], isA[v - 1].Not()]).OnlyEnforceIf(s); M.AddBoolOr([isA[v].Not(), isA[v - 1]]).OnlyEnforceIf(s.Not())
    starts.append(s)
M.Minimize(sum(starts))
S = cp_model.CpSolver(); S.parameters.max_time_in_seconds = tl; S.parameters.num_workers = 8
r = S.Solve(M)
print(S.StatusName(r), "runs", S.ObjectiveValue() if r in (cp_model.OPTIMAL, cp_model.FEASIBLE) else None)
if r in (cp_model.OPTIMAL, cp_model.FEASIBLE):
    legs = [(S.Value(a[i]), b[i], S.Value(c[i])) for i in range(k)]
    assert is_block(m, k, legs)
    print("A row:", "".join("A" if S.Value(isA[v]) else "c" for v in J))
    for x1, x2, x3 in legs: print(f"b={x2:4d} c={x3:4d} a={x1:4d}  L3={x3-x2:4d} L2={x1-x2:4d}")
