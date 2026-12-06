#!/usr/bin/env python3
"""CP-SAT search for structured deals of the spider with K legs of length L.

Generalised deal G(t,K,L): numbers and labels both exactly [t+1, t+KL], centre at 0
(t = 0 is an ordinary valid deal).

Structures (option --mode):
  free    : any deal (each leg's numbers decreasing)
  level   : level-by-level window deal: the j-th numbers of all legs are the block
            [t+(L-j)K+1, t+(L-j+1)K]
  zig     : additionally zigzag signs (up, down, up, ...)
  alpha   : zigzag, labels after an odd number of moves above all labels after an even number

Usage: lvlsat.py K L [t] [--mode level] [--time 30] [--show]
"""
import sys, argparse
from ortools.sat.python import cp_model


def solve(K, L, t=0, mode="level", tl=30.0, workers=4, extra=None):
    m = K * L
    lo, hi = t + 1, t + m
    md = cp_model.CpModel()
    w = [[None] * (L + 1) for _ in range(K)]
    x = [[None] * (L + 1) for _ in range(K)]
    up = [[None] * (L + 1) for _ in range(K)]
    for s in range(K):
        x[s][0] = 0
        for j in range(1, L + 1):
            if mode in ("level", "zig", "alpha"):
                a = t + (L - j) * K + 1
                w[s][j] = md.NewIntVar(a, a + K - 1, f"w{s}_{j}")
            else:
                w[s][j] = md.NewIntVar(lo, hi, f"w{s}_{j}")
            x[s][j] = md.NewIntVar(lo, hi, f"x{s}_{j}")
            if j == 1:
                md.Add(x[s][1] == w[s][1])
                continue
            if mode in ("zig", "alpha"):
                if j % 2 == 0:
                    md.Add(x[s][j] == x[s][j - 1] - w[s][j])
                else:
                    md.Add(x[s][j] == x[s][j - 1] + w[s][j])
            else:
                b = md.NewBoolVar(f"u{s}_{j}")
                up[s][j] = b
                md.Add(x[s][j] == x[s][j - 1] + w[s][j]).OnlyEnforceIf(b)
                md.Add(x[s][j] == x[s][j - 1] - w[s][j]).OnlyEnforceIf(b.Not())
            md.Add(w[s][j] < w[s][j - 1])
    allw = [w[s][j] for s in range(K) for j in range(1, L + 1)]
    allx = [x[s][j] for s in range(K) for j in range(1, L + 1)]
    md.AddAllDifferent(allw)
    md.AddAllDifferent(allx)
    if mode == "alpha":
        # odd-position labels all above even-position labels: odd labels are the top ceil(L/2)K
        nodd = K * ((L + 1) // 2)
        for s in range(K):
            for j in range(1, L + 1):
                if j % 2 == 1:
                    md.Add(x[s][j] >= hi - nodd + 1)
                else:
                    md.Add(x[s][j] <= hi - nodd)
    # symmetry: legs sorted by first number
    for s in range(K - 1):
        md.Add(w[s][1] < w[s + 1][1])
    if extra:
        extra(md, w, x, up)
    sv = cp_model.CpSolver()
    sv.parameters.max_time_in_seconds = tl
    sv.parameters.num_workers = workers
    r = sv.Solve(md)
    if r in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        legs = []
        for s in range(K):
            legs.append([(sv.Value(w[s][j]), sv.Value(x[s][j])) for j in range(1, L + 1)])
        return "SAT", legs
    if r == cp_model.INFEASIBLE:
        return "UNSAT", None
    return "UNKNOWN", None


def check(legs, t=0):
    K = len(legs)
    L = len(legs[0])
    m = K * L
    nums = sorted(a for l in legs for a, _ in l)
    labs = sorted(b for l in legs for _, b in l)
    rng = list(range(t + 1, t + m + 1))
    if nums != rng or labs != rng:
        return False
    for l in legs:
        prev = 0
        pw = None
        for i, (a, b) in enumerate(l):
            if abs(b - prev) != a:
                return False
            if i == 0 and b != a:
                return False
            if pw is not None and a >= pw:
                return False
            prev, pw = b, a
    return True


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("K", type=int)
    ap.add_argument("L", type=int)
    ap.add_argument("t", type=int, nargs="?", default=0)
    ap.add_argument("--mode", default="level")
    ap.add_argument("--time", type=float, default=30)
    ap.add_argument("--show", action="store_true")
    a = ap.parse_args()
    st, legs = solve(a.K, a.L, a.t, a.mode, a.time)
    print(a.K, a.L, a.t, a.mode, st, "" if legs is None else ("ok" if check(legs, a.t) else "BAD"))
    if legs and a.show:
        for l in legs:
            print("  nums", [p for p, _ in l], "labs", [q for _, q in l])
