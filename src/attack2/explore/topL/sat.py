#!/usr/bin/env python3
"""CP-SAT model for a top block with given leg lengths at offset m, and an independent checker.

Usage: sat.py m l1 l2 ... [--t SECONDS] [--w WORKERS]
       sat.py m --eq L k ...
Prints SAT + block (checked from the definition), UNSAT (proved infeasible by CP-SAT), or UNKNOWN.
"""
import sys
sys.dont_write_bytecode = True
from ortools.sat.python import cp_model


def check_block(m, legs):
    """legs: list of label tuples (x1 nearest centre).  Returns None if a valid top block at offset m."""
    N = sum(len(l) for l in legs)
    labs, lens = [], []
    for leg in legs:
        if len(leg) < 1:
            return "empty leg"
        prev, pl = 0, None
        for x in leg:
            d = abs(x - prev)
            if pl is not None and d >= pl:
                return f"lengths not decreasing on {leg}"
            labs.append(x)
            lens.append(d)
            prev, pl = x, d
        if leg[0] <= 0:
            return "first label not positive"
    want = list(range(m + 1, m + N + 1))
    if sorted(labs) != want:
        return "labels are not m+1..m+N"
    if sorted(lens) != want:
        return "lengths are not m+1..m+N"
    return None


def solve(m, lens, tlimit=300.0, workers=8, hint=None):
    N = sum(lens)
    lo, hi = m + 1, m + N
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
        X.append(xs)
        Lv.append(Ls)
    allx = [x for xs in X for x in xs]
    allL = [d for Ls in Lv for d in Ls]
    md.AddAllDifferent(allx)
    md.AddAllDifferent(allL[:])
    # symmetry: equal-length legs ordered by first label
    for i in range(len(lens) - 1):
        if lens[i] == lens[i + 1]:
            md.Add(X[i][0] > X[i + 1][0])
    s = cp_model.CpSolver()
    s.parameters.max_time_in_seconds = tlimit
    s.parameters.num_workers = workers
    st = s.Solve(md)
    if st in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        legs = [tuple(s.Value(x) for x in xs) for xs in X]
        err = check_block(m, legs)
        if err:
            raise SystemExit("CHECK FAILED " + err)
        return "SAT", legs
    if st == cp_model.INFEASIBLE:
        return "UNSAT", None
    return "UNKNOWN", None


def main():
    args = sys.argv[1:]
    t, w = 300.0, 8
    if "--t" in args:
        i = args.index("--t"); t = float(args[i + 1]); del args[i:i + 2]
    if "--w" in args:
        i = args.index("--w"); w = int(args[i + 1]); del args[i:i + 2]
    m = int(args[0])
    if args[1] == "--eq":
        lens = [int(args[2])] * int(args[3])
    else:
        lens = sorted((int(a) for a in args[1:]), reverse=True)
    st, legs = solve(m, lens, t, w)
    print(st, " ".join("(" + ",".join(map(str, l)) + ")" for l in legs) if legs else "")


if __name__ == "__main__":
    main()
