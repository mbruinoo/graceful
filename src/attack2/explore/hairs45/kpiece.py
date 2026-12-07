#!/usr/bin/env python3
"""Top blocks made of k-step translation pieces plus free gadget legs.
Piece p (size n_p, sign e_p = +-1): leg i = 1..n_p has x1 = A_p + e_p*i, x2 = B_p - e_p*i,
x_{j+2} = x_j - k (j odd), x_j + k (j even)   [lengths A-B+2e i, then -k each level].
Usage: kpiece.py L m k 'n1,n2,...' G [time]"""
import sys
sys.dont_write_bytecode = True
from ortools.sat.python import cp_model
from cpsat import check

def solve(L, m, k, sizes, G, tl=60, workers=4, extra=None):
    N = L * k; lo, hi = m + 1, m + N
    M = cp_model.CpModel(); legs = []; info = []
    for p, n in enumerate(sizes):
        A = M.NewIntVar(-hi, 2 * hi, f"A{p}"); B = M.NewIntVar(-hi, 2 * hi, f"B{p}"); e = M.NewBoolVar(f"e{p}")
        info.append((A, B, e))
        for i in range(1, n + 1):
            x1 = M.NewIntVar(lo, hi, ""); x2 = M.NewIntVar(lo, hi, "")
            M.Add(x1 == A + i).OnlyEnforceIf(e); M.Add(x1 == A - i).OnlyEnforceIf(e.Not())
            M.Add(x2 == B - i).OnlyEnforceIf(e); M.Add(x2 == B + i).OnlyEnforceIf(e.Not())
            row = [x1, x2]
            for j in range(2, L):
                row.append(row[j - 2] + (-k if j % 2 == 0 else k))
            legs.append(row)
    for g in range(G):
        legs.append([M.NewIntVar(lo, hi, "") for j in range(L)])
    labs, lens = [], []
    for row in legs:
        prev, pl = 0, None
        for j, x in enumerate(row):
            if j >= 2 and not isinstance(x, cp_model.IntVar):
                xv = M.NewIntVar(lo, hi, ""); M.Add(xv == x); x = xv; row[j] = x
            l = M.NewIntVar(lo, hi, "")
            M.AddAbsEquality(l, x - prev)
            if pl is not None: M.Add(pl > l)
            labs.append(x); lens.append(l); prev, pl = x, l
    M.AddAllDifferent(labs); M.AddAllDifferent(lens)
    if extra: extra(M, legs, info)
    S = cp_model.CpSolver(); S.parameters.max_time_in_seconds = tl; S.parameters.num_workers = workers
    r = S.Solve(M)
    if r in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        out = [[S.Value(v) for v in row] for row in legs]; assert check(L, m, out)
        return "SAT", out, [(S.Value(A), S.Value(B), S.Value(e)) for A, B, e in info]
    return S.StatusName(r), None, None

if __name__ == "__main__":
    L, m, k = map(int, sys.argv[1:4]); sizes = [int(s) for s in sys.argv[4].split(",") if s]
    G = int(sys.argv[5]); tl = float(sys.argv[6]) if len(sys.argv) > 6 else 60
    st, legs, info = solve(L, m, k, sizes, G, tl)
    print(st, info)
    if legs:
        for row in legs: print(" ".join(f"{v - m:4d}" for v in row))
