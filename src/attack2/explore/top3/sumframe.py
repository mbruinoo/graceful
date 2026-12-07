#!/usr/bin/env python3
"""Sum frame for top blocks of legs of length 3.
Data: a set B of k labels, a permutation pi of B, a bijection rho: B -> C, where
C = {b + pi(b)} and A = {b + rho(b)}, with A, B, C partitioning I = [m+1, m+3k] and rho(b) > pi(b).
Leg for b: labels (b + rho(b), b, b + pi(b)), lengths (b + rho(b), rho(b), pi(b)) -- a zigzag (up, down, up).
Usage: python3 sumframe.py m k [--time T] [--bbottom]"""
import sys
sys.dont_write_bytecode = True
import argparse
from ortools.sat.python import cp_model
from sat3 import check


def solve(m, k, tl=60, workers=8, bbottom=False, extra=None):
    lo, hi = m + 1, m + 3 * k
    M = cp_model.CpModel()
    b = [M.NewIntVar(lo, hi, f"b{i}") for i in range(k)]
    c = [M.NewIntVar(lo, hi, f"c{i}") for i in range(k)]
    a = [M.NewIntVar(lo, hi, f"a{i}") for i in range(k)]
    p = [M.NewIntVar(0, k - 1, f"p{i}") for i in range(k)]
    q = [M.NewIntVar(0, k - 1, f"q{i}") for i in range(k)]
    M.AddAllDifferent(b + c + a)
    M.AddAllDifferent(p); M.AddAllDifferent(q)
    for i in range(k):
        pi = M.NewIntVar(lo, hi, f"pi{i}"); rh = M.NewIntVar(lo, hi, f"rh{i}")
        M.AddElement(p[i], b, pi); M.AddElement(q[i], c, rh)
        M.Add(c[i] == b[i] + pi); M.Add(a[i] == b[i] + rh); M.Add(rh > pi)
        if bbottom: M.Add(b[i] <= m + k)
    for i in range(k - 1): M.Add(b[i] < b[i + 1])
    if extra: extra(M, b, c, a)
    S = cp_model.CpSolver(); S.parameters.max_time_in_seconds = tl; S.parameters.num_workers = workers
    r = S.Solve(M)
    if r in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        return "SAT", [(S.Value(a[i]), S.Value(b[i]), S.Value(c[i])) for i in range(k)]
    return ("UNSAT" if r == cp_model.INFEASIBLE else "UNKNOWN"), None


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("m", type=int); ap.add_argument("k", type=int)
    ap.add_argument("--time", type=float, default=60); ap.add_argument("--bbottom", action="store_true")
    A = ap.parse_args()
    st, legs = solve(A.m, A.k, A.time, 8, A.bbottom)
    print(st)
    if legs:
        assert check(A.m, A.k, [list(l) for l in legs])
        for x1, x2, x3 in legs:
            print(f"b={x2:4d} c={x3:4d} a={x1:4d}   pi={x3-x2:4d} rho={x1-x2:4d}")
