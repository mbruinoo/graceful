#!/usr/bin/env python3
"""All-DU (zigzag) top blocks with few translation pieces.
Legs sorted by b (second label) increasing; a 'break' at i when the step (db, dc, da) from leg i to i+1
differs from the step from i-1 to i.  Minimise breaks.
Usage: python3 pieces.py m k [--time T] [--sum]   (--sum: also require the sum frame: c-b in B, a-b in C)"""
import sys
sys.dont_write_bytecode = True
import argparse
from ortools.sat.python import cp_model
from sat3 import check


def solve(m, k, tl=120, workers=8, sumframe=False, hint=None, extra=None):
    lo, hi = m + 1, m + 3 * k
    M = cp_model.CpModel()
    b = [M.NewIntVar(lo, hi, f"b{i}") for i in range(k)]
    c = [M.NewIntVar(lo, hi, f"c{i}") for i in range(k)]
    a = [M.NewIntVar(lo, hi, f"a{i}") for i in range(k)]
    M.AddAllDifferent(b + c + a)
    L2 = [M.NewIntVar(lo, hi, f"L2{i}") for i in range(k)]
    L3 = [M.NewIntVar(lo, hi, f"L3{i}") for i in range(k)]
    for i in range(k):
        M.Add(L2[i] == a[i] - b[i]); M.Add(L3[i] == c[i] - b[i]); M.Add(c[i] < a[i])
    M.AddAllDifferent(a + L2 + L3)
    if sumframe:
        p = [M.NewIntVar(0, k - 1, "") for i in range(k)]; q = [M.NewIntVar(0, k - 1, "") for i in range(k)]
        M.AddAllDifferent(p); M.AddAllDifferent(q)
        for i in range(k):
            M.AddElement(p[i], b, L3[i]); M.AddElement(q[i], c, L2[i])
    for i in range(k - 1): M.Add(b[i] < b[i + 1])
    brk = []
    for i in range(1, k - 1):
        z = M.NewBoolVar("")
        for v in (b, c, a):
            M.Add(v[i + 1] - v[i] == v[i] - v[i - 1]).OnlyEnforceIf(z.Not())
        brk.append(z)
    M.Minimize(sum(brk))
    if extra: extra(M, b, c, a)
    S = cp_model.CpSolver(); S.parameters.max_time_in_seconds = tl; S.parameters.num_workers = workers
    r = S.Solve(M)
    if r in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        return ("OPT" if r == cp_model.OPTIMAL else "FEAS"), int(S.ObjectiveValue()), [(S.Value(a[i]), S.Value(b[i]), S.Value(c[i])) for i in range(k)]
    return ("UNSAT" if r == cp_model.INFEASIBLE else "UNKNOWN"), None, None


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("m", type=int); ap.add_argument("k", type=int)
    ap.add_argument("--time", type=float, default=120); ap.add_argument("--sum", action="store_true"); ap.add_argument("--bbottom", action="store_true")
    A = ap.parse_args()
    ext = (lambda M,b,c,a: [M.Add(x <= A.m + A.k) for x in b]) if A.bbottom else None
    st, obj, legs = solve(A.m, A.k, A.time, 8, A.sum, extra=ext)
    print(st, "breaks", obj)
    if legs:
        assert check(A.m, A.k, [list(l) for l in legs])
        for x1, x2, x3 in legs:
            print(f"b={x2:4d} c={x3:4d} a={x1:4d}   L3={x3-x2:4d} L2={x1-x2:4d}")
