#!/usr/bin/env python3
"""Fat deals (CP-SAT).

A *fat leg* of odd width k = 2t+1 and length L is a walk of window centres:
number centres N_1 > N_2 > ... > N_L, label centres P_1 = N_1, P_j = P_{j-1} +- N_j.
A *fat deal* for widths k_1..k_G (sum K) is a set of fat legs whose number windows
[N - t, N + t] tile [1, KL] and whose label windows [P - t, P + t] tile [1, KL].
A fat deal gives a valid deal of the spider with K legs of length L (fatdeal.py expands it).

Usage: fatsat.py L k1 k2 ... [--time T]
"""
import sys
from ortools.sat.python import cp_model


def fatsolve(L, widths, tl=30.0, workers=4, extra=None, res=0):
    """res: a reserved block [1, res] of numbers and labels (filled by any valid deal with res edges)."""
    G = len(widths)
    K = sum(widths)
    m = K * L + res
    md = cp_model.CpModel()
    N = [[None] * (L + 1) for _ in range(G)]
    P = [[None] * (L + 1) for _ in range(G)]
    ups = [[None] * (L + 1) for _ in range(G)]
    nint, pint = [], []
    for g, k in enumerate(widths):
        t = (k - 1) // 2
        for j in range(1, L + 1):
            N[g][j] = md.NewIntVar(1 + t, m - t, "")
            P[g][j] = md.NewIntVar(1 + t, m - t, "")
            nint.append(md.NewFixedSizeIntervalVar(N[g][j] - t, k, ""))
            pint.append(md.NewFixedSizeIntervalVar(P[g][j] - t, k, ""))
            if j == 1:
                md.Add(P[g][1] == N[g][1])
            else:
                md.Add(N[g][j] < N[g][j - 1])
                b = md.NewBoolVar("")
                ups[g][j] = b
                md.Add(P[g][j] == P[g][j - 1] + N[g][j]).OnlyEnforceIf(b)
                md.Add(P[g][j] == P[g][j - 1] - N[g][j]).OnlyEnforceIf(b.Not())
    if res:
        nint.append(md.NewFixedSizeIntervalVar(1, res, ""))
        pint.append(md.NewFixedSizeIntervalVar(1, res, ""))
    md.AddNoOverlap(nint)
    md.AddNoOverlap(pint)
    # symmetry: equal widths ordered by first centre
    for g in range(G - 1):
        if widths[g] == widths[g + 1]:
            md.Add(N[g][1] < N[g + 1][1])
    if extra:
        extra(md, N, P, ups)
    sv = cp_model.CpSolver()
    sv.parameters.max_time_in_seconds = tl
    sv.parameters.num_workers = workers
    r = sv.Solve(md)
    if r in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        return "SAT", [[(sv.Value(N[g][j]), sv.Value(P[g][j])) for j in range(1, L + 1)] for g in range(G)]
    return ("UNSAT" if r == cp_model.INFEASIBLE else "UNKNOWN"), None


if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    tl = 30.0
    res = 0
    if "--res" in sys.argv:
        res = int(sys.argv[sys.argv.index("--res") + 1])
        args.remove(sys.argv[sys.argv.index("--res") + 1])
    if "--time" in sys.argv:
        tl = float(sys.argv[sys.argv.index("--time") + 1])
        args.remove(sys.argv[sys.argv.index("--time") + 1])
    L = int(args[0])
    widths = [int(a) for a in args[1:]]
    st, sol = fatsolve(L, widths, tl, res=res)
    print("L", L, "widths", widths, "res", res, st, flush=True)
    if sol:
        for k, leg in zip(widths, sol):
            print("  k=%d  N" % k, [a for a, _ in leg], " P", [b for _, b in leg])
