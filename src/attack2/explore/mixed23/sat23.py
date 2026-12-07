#!/usr/bin/env python3
"""CP-SAT model for a mixed top block at offset m: a legs of length 2, b legs of length 3, c legs of length 1.
Usage: python3 sat23.py m a b [c] [--time 60]
Prints SAT and the legs (outward labels), UNSAT or UNKNOWN. Every SAT block is checked from the definition."""
import sys
sys.dont_write_bytecode = True
from ortools.sat.python import cp_model


def is_block(m, legs):
    """Definition: labels and edge lengths are each exactly m+1..m+N, lengths strictly decrease outward."""
    N = sum(len(l) for l in legs)
    R = list(range(m + 1, m + N + 1))
    labs, lens = [], []
    for l in legs:
        prev, last = 0, None
        for v in l:
            d = abs(v - prev)
            if last is not None and not d < last: return False
            lens.append(d); labs.append(v); last = d; prev = v
    return sorted(labs) == R and sorted(lens) == R


def build(m, a, b, c=0):
    shape = [1] * c + [2] * a + [3] * b
    N = sum(shape)
    lo, hi = m + 1, m + N
    M = cp_model.CpModel()
    x = [[M.NewIntVar(lo, hi, "") for _ in range(s)] for s in shape]
    d = [[x[i][0]] + [M.NewIntVar(lo, hi, "") for _ in range(1, s)] for i, s in enumerate(shape)]
    M.AddAllDifferent([v for l in x for v in l])
    M.AddAllDifferent([v for l in d for v in l])
    for i, s in enumerate(shape):
        for j in range(1, s):
            u = M.NewBoolVar("")
            M.Add(x[i][j] - x[i][j - 1] == d[i][j]).OnlyEnforceIf(u)
            M.Add(x[i][j - 1] - x[i][j] == d[i][j]).OnlyEnforceIf(u.Not())
            M.Add(d[i][j] < d[i][j - 1])
    for i in range(len(shape) - 1):
        if shape[i] == shape[i + 1]: M.Add(x[i][0] > x[i + 1][0])
    return M, x


def solve(m, a, b, c=0, tl=60, workers=4, seed=0):
    M, x = build(m, a, b, c)
    S = cp_model.CpSolver()
    S.parameters.max_time_in_seconds = tl
    S.parameters.num_workers = workers
    S.parameters.random_seed = seed
    r = S.Solve(M)
    if r in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        legs = [[S.Value(v) for v in l] for l in x]
        assert is_block(m, legs)
        return "SAT", legs
    if r == cp_model.INFEASIBLE: return "UNSAT", None
    return "UNKNOWN", None


if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    tl = 60.0
    if "--time" in sys.argv: tl = float(sys.argv[sys.argv.index("--time") + 1]); args.remove(sys.argv[sys.argv.index("--time") + 1])
    m, a, b = map(int, args[:3]); c = int(args[3]) if len(args) > 3 else 0
    st, legs = solve(m, a, b, c, tl)
    print(st)
    if legs:
        for l in sorted(legs, key=lambda l: -l[0]): print(*l)
