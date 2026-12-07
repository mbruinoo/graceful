#!/usr/bin/env python3
"""CP-SAT model for a top block of k legs of length 3 at offset m.
Usage: python3 sat3.py m k [--pat DU] [--time 60] [--workers 8] [--json]
--pat XY restricts every leg's second and third moves (D = down, U = up, * = free), e.g. DU, UD, D*.
Prints the legs (x1 x2 x3), one per line, sorted by x1 descending, or UNSAT / UNKNOWN."""
import sys
sys.dont_write_bytecode = True
import argparse, json
from ortools.sat.python import cp_model


def build(m, k, pat="**", extra=None):
    N = 3 * k
    lo, hi = m + 1, m + N
    M = cp_model.CpModel()
    # assignment of labels: for each label v and slot (leg i, position j)
    x = [[M.NewIntVar(lo, hi, f"x{i}_{j}") for j in range(3)] for i in range(k)]
    L2 = [M.NewIntVar(lo, hi, f"a{i}") for i in range(k)]
    L3 = [M.NewIntVar(lo, hi, f"b{i}") for i in range(k)]
    M.AddAllDifferent([x[i][j] for i in range(k) for j in range(3)])
    M.AddAllDifferent([x[i][0] for i in range(k)] + L2 + L3)
    s2 = [M.NewBoolVar(f"s2_{i}") for i in range(k)]  # true = up
    s3 = [M.NewBoolVar(f"s3_{i}") for i in range(k)]
    for i in range(k):
        M.Add(x[i][1] - x[i][0] == L2[i]).OnlyEnforceIf(s2[i])
        M.Add(x[i][0] - x[i][1] == L2[i]).OnlyEnforceIf(s2[i].Not())
        M.Add(x[i][2] - x[i][1] == L3[i]).OnlyEnforceIf(s3[i])
        M.Add(x[i][1] - x[i][2] == L3[i]).OnlyEnforceIf(s3[i].Not())
        M.Add(x[i][0] > L2[i])
        M.Add(L2[i] > L3[i])
        if pat[0] == 'U': M.Add(s2[i] == 1)
        if pat[0] == 'D': M.Add(s2[i] == 0)
        if pat[1] == 'U': M.Add(s3[i] == 1)
        if pat[1] == 'D': M.Add(s3[i] == 0)
    for i in range(k - 1):
        M.Add(x[i][0] > x[i + 1][0])
    if extra: extra(M, x, L2, L3, s2, s3)
    return M, x


def solve(m, k, pat="**", tl=60, workers=8, extra=None):
    M, x = build(m, k, pat, extra)
    S = cp_model.CpSolver()
    S.parameters.max_time_in_seconds = tl
    S.parameters.num_workers = workers
    r = S.Solve(M)
    if r in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        return "SAT", [[S.Value(v) for v in leg] for leg in x]
    if r == cp_model.INFEASIBLE:
        return "UNSAT", None
    return "UNKNOWN", None


def check(m, k, legs):
    N = 3 * k
    R = set(range(m + 1, m + N + 1))
    labs = [v for l in legs for v in l]
    lens = []
    for a, b, c in legs:
        l1, l2, l3 = a, abs(a - b), abs(b - c)
        if not (l1 > l2 > l3): return False
        lens += [l1, l2, l3]
    return len(legs) == k and sorted(labs) == sorted(R) and sorted(lens) == sorted(R)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("m", type=int); ap.add_argument("k", type=int)
    ap.add_argument("--pat", default="**"); ap.add_argument("--time", type=float, default=60)
    ap.add_argument("--workers", type=int, default=8); ap.add_argument("--json", action="store_true")
    a = ap.parse_args()
    st, legs = solve(a.m, a.k, a.pat, a.time, a.workers)
    if a.json:
        print(json.dumps({"m": a.m, "k": a.k, "status": st, "legs": legs}))
    else:
        print(st)
        if legs:
            assert check(a.m, a.k, legs)
            for l in legs: print(*l, " lens", l[0], abs(l[0]-l[1]), abs(l[1]-l[2]))
