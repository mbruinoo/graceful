#!/usr/bin/env python3
"""Exploration: mixed block with the lower-frame gadget of the pure case fixed and the rest free.
k = 2m+1+t legs: 2t gadget legs of length 2, core of 2m+1-t legs, b of them of length 3.
G1_i = (top+1-i, m+i), G2_j = up legs with x2 = 4m+1+b+2j.  Usage: gadget_try.py m t b"""
import sys
sys.dont_write_bytecode = True
from ortools.sat.python import cp_model
from sat23 import is_block
m, t, b = map(int, sys.argv[1:4])
a = 2*m + 1 + t - b; N = 2*a + 3*b; top = m + N; lo = m + 1
M = cp_model.CpModel()
shape = [2]*(a) + [3]*b
x = [[M.NewIntVar(lo, top, "") for _ in range(s)] for s in shape]
d = [[x[i][0]] + [M.NewIntVar(lo, top, "") for _ in range(1, s)] for i, s in enumerate(shape)]
M.AddAllDifferent([v for l in x for v in l]); M.AddAllDifferent([v for l in d for v in l])
for i, s in enumerate(shape):
    for j in range(1, s):
        u = M.NewBoolVar("")
        M.Add(x[i][j] - x[i][j-1] == d[i][j]).OnlyEnforceIf(u); M.Add(x[i][j-1] - x[i][j] == d[i][j]).OnlyEnforceIf(u.Not())
        M.Add(d[i][j] < d[i][j-1])
for i in range(1, t+1):
    M.Add(x[i-1][0] == top + 1 - i); M.Add(x[i-1][1] == m + i)
for j in range(1, t+1):
    M.Add(x[t+j-1][1] == 4*m + 1 + b + 2*j); M.Add(x[t+j-1][0] < x[t+j-1][1])
S = cp_model.CpSolver(); S.parameters.max_time_in_seconds = 60; S.parameters.num_workers = 4
r = S.Solve(M); print(S.StatusName(r))
if r in (cp_model.OPTIMAL, cp_model.FEASIBLE):
    legs = [[S.Value(v) for v in l] for l in x]; assert is_block(m, legs)
    for l in sorted(legs, key=lambda l: -l[0]): print(l, [l[0]] + [abs(l[i]-l[i-1]) for i in range(1, len(l))])
