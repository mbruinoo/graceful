#!/usr/bin/env python3
"""Level-window deals (lvlsat.py, mode level) with an objective that makes them regular:
minimise the number of breaks in second differences of w_j(s) along s (legs sorted by first number),
plus sign changes along s.  Usage: regsat.py K L [t] [--time T]"""
import sys, argparse
from ortools.sat.python import cp_model
from lvlsat import solve, check

def extra_reg(md, w, x, up):
    K = len(w); L = len(w[0]) - 1
    pen = []
    for j in range(2, L + 1):
        for s in range(K - 2):
            d = md.NewIntVar(-4 * K, 4 * K, "")
            md.Add(d == w[s + 2][j] - 2 * w[s + 1][j] + w[s][j])
            b = md.NewBoolVar("")
            md.Add(d == 0).OnlyEnforceIf(b.Not())
            pen.append(b)
        for s in range(K - 1):
            b = md.NewBoolVar("")
            md.Add(up[s][j] == up[s + 1][j]).OnlyEnforceIf(b.Not())
            pen.append(b)
    md.Minimize(sum(pen))

if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("K", type=int); ap.add_argument("L", type=int)
    ap.add_argument("t", type=int, nargs="?", default=0)
    ap.add_argument("--time", type=float, default=60)
    a = ap.parse_args()
    st, legs = solve(a.K, a.L, a.t, "level", a.time, extra=extra_reg)
    print(a.K, a.L, a.t, st, legs and check(legs, a.t))
    if legs:
        for j in range(a.L):
            print("w%d" % (j + 1), [l[j][0] for l in legs])
        for j in range(a.L):
            sg = ["+" if (l[j][1] - (l[j-1][1] if j else 0)) > 0 else "-" for l in legs]
            print("s%d" % (j + 1), "".join(sg), " x", [l[j][1] for l in legs])
