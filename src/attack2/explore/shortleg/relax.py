#!/usr/bin/env python3
"""Relaxations of the top-block model, to see which condition kills a multiset.
Usage: relax.py m l1 l2 ... [--nodec] [--dec2] [--t S] [--w W]
  --nodec : drop 'lengths strictly decrease along each leg' entirely (labels set = lengths set, first label = first length)
  --dec2  : keep only L2 < L1 (x1 is the largest length of its leg's first two)
"""
import sys
sys.dont_write_bytecode = True
from ortools.sat.python import cp_model
a = sys.argv[1:]
def opt(name, default):
    if name in a:
        i = a.index(name); v = a[i+1]; del a[i:i+2]; return type(default)(v)
    return default
t = opt('--t', 120.0); w = opt('--w', 4)
nodec = '--nodec' in a; dec2 = '--dec2' in a
a = [x for x in a if not x.startswith('--')]
m = int(a[0]); lens = sorted(map(int, a[1:]), reverse=True); N = sum(lens)
md = cp_model.CpModel(); X = []; L = []
for i, l in enumerate(lens):
    xs = [md.NewIntVar(m+1, m+N, '') for _ in range(l)]; Ls = [xs[0]]
    for j in range(1, l):
        d = md.NewIntVar(m+1, m+N, ''); md.AddAbsEquality(d, xs[j]-xs[j-1])
        if not nodec and (not dec2 or j == 1): md.Add(d < Ls[-1])
        Ls.append(d)
    X.append(xs); L += Ls
md.AddAllDifferent([x for xs in X for x in xs]); md.AddAllDifferent(L)
s = cp_model.CpSolver(); s.parameters.max_time_in_seconds = t; s.parameters.num_workers = w
st = s.Solve(md)
print(s.StatusName(st), [tuple(s.Value(x) for x in xs) for xs in X] if st in (cp_model.OPTIMAL, cp_model.FEASIBLE) else '')
