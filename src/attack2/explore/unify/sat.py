#!/usr/bin/env python3
"""CP-SAT existence of a top block at offset m for a count vector n = (n1, ..., nL). Independent of dfs.cpp.
Usage: sat.py m n1 n2 ... [--t SECONDS]   prints SAT <legs> (checked from the definition) | UNSAT | UNKNOWN
"""
import sys
sys.dont_write_bytecode = True
from ortools.sat.python import cp_model
from common import check_block


def solve(m, n, tlimit=300.0, workers=4):
    lens = [i + 1 for i, c in enumerate(n) for _ in range(c)]
    lens.sort(reverse=True)
    N = sum(lens); lo, hi = m + 1, m + N
    md = cp_model.CpModel()
    X, Lv = [], []
    for i, l in enumerate(lens):
        xs = [md.NewIntVar(lo, hi, f"x{i}_{j}") for j in range(l)]
        Ls = [xs[0]]
        for j in range(1, l):
            d = md.NewIntVar(lo, hi, f"L{i}_{j}")
            md.AddAbsEquality(d, xs[j] - xs[j - 1])
            md.Add(d < Ls[-1])
            Ls.append(d)
        X.append(xs); Lv.append(Ls)
    md.AddAllDifferent([x for xs in X for x in xs])
    md.AddAllDifferent([d for Ls in Lv for d in Ls])
    for i in range(len(lens) - 1):
        if lens[i] == lens[i + 1]:
            md.Add(X[i][0] > X[i + 1][0])
    s = cp_model.CpSolver()
    s.parameters.max_time_in_seconds = tlimit
    s.parameters.num_workers = workers
    st = s.Solve(md)
    if st in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        legs = [tuple(s.Value(x) for x in xs) for xs in X]
        assert check_block(m, legs) is None
        return 'SAT', legs
    if st == cp_model.INFEASIBLE:
        return 'UNSAT', None
    return 'UNKNOWN', None


if __name__ == '__main__':
    args = [a for a in sys.argv[1:]]
    t = 300.0
    if '--t' in args:
        i = args.index('--t'); t = float(args[i + 1]); del args[i:i + 2]
    m = int(args[0]); n = tuple(int(a) for a in args[1:])
    r, legs = solve(m, n, t)
    print(r, legs if legs else '')
