#!/usr/bin/env python3
"""Referee AJ: second, independent method (CP-SAT) for the existence of a top block.
Variables: x[i][j] label of vertex j of leg i; d[i][j] its length |x[i][j-1]-x[i][j]| (x[i][-1] = 0).
AllDifferent on labels (domain m+1..m+N) and on lengths (domain m+1..m+N); lengths strictly decreasing along each leg.
Usage: satcheck.py m l1 l2 ...  [--nodec]"""
import sys
sys.dont_write_bytecode = True
from ortools.sat.python import cp_model
args = [a for a in sys.argv[1:] if not a.startswith('--')]; nodec = '--nodec' in sys.argv
m = int(args[0]); legs = list(map(int, args[1:])); N = sum(legs); lo, hi = m + 1, m + N
M = cp_model.CpModel(); X = []; D = []
for i, l in enumerate(legs):
    xs = [M.NewIntVar(lo, hi, f'x{i}_{j}') for j in range(l)]
    ds = [M.NewIntVar(lo, hi, f'd{i}_{j}') for j in range(l)]
    M.Add(ds[0] == xs[0])
    for j in range(1, l):
        M.AddAbsEquality(ds[j], xs[j - 1] - xs[j])
        if not nodec: M.Add(ds[j] < ds[j - 1])
    X += xs; D += ds
M.AddAllDifferent(X); M.AddAllDifferent(D)
# symmetry: equal legs ordered by first label
for i in range(len(legs) - 1):
    if legs[i] == legs[i + 1]:
        pass
S = cp_model.CpSolver(); S.parameters.num_workers = 4; S.parameters.max_time_in_seconds = 600
r = S.Solve(M); print(legs, 'nodec' if nodec else '', S.StatusName(r), round(S.WallTime(), 1))
