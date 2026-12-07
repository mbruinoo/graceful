#!/usr/bin/env python3
"""CP-SAT search for a top block of k equal legs of length L at offset m.
Usage: cpsat.py L m k [time] [--zig]   (--zig: force every leg to zigzag up,down,up,...)
Prints SAT and the legs (labels outward), INFEASIBLE, or UNKNOWN."""
import sys
sys.dont_write_bytecode = True
from ortools.sat.python import cp_model

def solve(L, m, k, tl=60.0, zig=False, workers=4, fix=None):
    N = L * k; lo, hi = m + 1, m + N
    M = cp_model.CpModel()
    x = [[M.NewIntVar(lo, hi, f"x{i}_{j}") for j in range(L)] for i in range(k)]
    ln = [[None] * L for _ in range(k)]
    for i in range(k):
        ln[i][0] = x[i][0]
        for j in range(1, L):
            v = M.NewIntVar(lo, hi, f"l{i}_{j}")
            if zig:
                if j % 2 == 1: M.Add(v == x[i][j - 1] - x[i][j])
                else: M.Add(v == x[i][j] - x[i][j - 1])
            else:
                M.AddAbsEquality(v, x[i][j] - x[i][j - 1])
            ln[i][j] = v
        for j in range(L - 1):
            M.Add(ln[i][j] > ln[i][j + 1])
    M.AddAllDifferent([v for r in x for v in r])
    M.AddAllDifferent([v for r in ln for v in r])
    for i in range(k - 1):
        M.Add(x[i][0] > x[i + 1][0])
    if fix: fix(M, x, ln)
    S = cp_model.CpSolver(); S.parameters.max_time_in_seconds = tl; S.parameters.num_workers = workers
    r = S.Solve(M)
    if r in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        return "SAT", [[S.Value(v) for v in row] for row in x]
    return ("INFEASIBLE" if r == cp_model.INFEASIBLE else "UNKNOWN"), None

def check(L, m, legs):
    N = L * len(legs)
    labs = [v for l in legs for v in l]
    lens = []
    for l in legs:
        if len(l) != L: return False
        p = [0] + l
        d = [abs(p[j + 1] - p[j]) for j in range(L)]
        if any(d[j] <= d[j + 1] for j in range(L - 1)): return False
        lens += d
    rng = list(range(m + 1, m + N + 1))
    return sorted(labs) == rng and sorted(lens) == rng

if __name__ == "__main__":
    a = [s for s in sys.argv[1:] if not s.startswith("--")]
    L, m, k = map(int, a[:3]); tl = float(a[3]) if len(a) > 3 else 60
    st, legs = solve(L, m, k, tl, zig="--zig" in sys.argv)
    if legs: assert check(L, m, legs)
    print(f"L={L} m={m} k={k}", st, legs if legs else "")
