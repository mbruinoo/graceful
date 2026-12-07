#!/usr/bin/env python3
"""Zigzag length-3 blocks with prescribed sets X (second labels), Y (third), Z (first),
P3 (third lengths), P2 (second lengths); minimise translation breaks.
Legs sorted by b; a break at i when (p[i]-p[i-1], q[i]-q[i-1]) != (p[i+1]-p[i], q[i+1]-q[i]).
Used as a library: solve(X, Y, Z, P3, P2, tl, minbreaks)."""
import sys
sys.dont_write_bytecode = True
from ortools.sat.python import cp_model


def dom(M, vals, name):
    return M.NewIntVarFromDomain(cp_model.Domain.FromValues(sorted(vals)), name)


def solve(X, Y, Z, P3, P2, tl=60, minbreaks=True, workers=4, seed=0, slopes=None):
    X = sorted(X); k = len(X)
    assert len(Y) == len(Z) == len(P3) == len(P2) == k
    M = cp_model.CpModel()
    p = [dom(M, P3, f"p{i}") for i in range(k)]
    q = [dom(M, P2, f"q{i}") for i in range(k)]
    c = [dom(M, Y, f"c{i}") for i in range(k)]
    a = [dom(M, Z, f"a{i}") for i in range(k)]
    for i in range(k):
        M.Add(c[i] == X[i] + p[i]); M.Add(a[i] == X[i] + q[i]); M.Add(p[i] < q[i])
    for arr in (p, q, c, a): M.AddAllDifferent(arr)
    if minbreaks:
        br = []
        for i in range(1, k - 1):
            e1 = M.NewBoolVar(""); e2 = M.NewBoolVar("")
            M.Add(p[i + 1] - p[i] == p[i] - p[i - 1]).OnlyEnforceIf(e1)
            M.Add(q[i + 1] - q[i] == q[i] - q[i - 1]).OnlyEnforceIf(e2)
            bk = M.NewBoolVar(""); M.AddBoolOr([e1.Not(), e2.Not()]).OnlyEnforceIf(bk)
            M.AddBoolAnd([e1, e2]).OnlyEnforceIf(bk.Not())
            # also a break where b jumps
            if X[i + 1] - X[i] != X[i] - X[i - 1]: M.Add(bk == 1)
            br.append(bk)
        M.Minimize(sum(br))
    S = cp_model.CpSolver(); S.parameters.max_time_in_seconds = tl
    S.parameters.num_workers = workers; S.parameters.random_seed = seed
    r = S.Solve(M)
    if r not in (cp_model.OPTIMAL, cp_model.FEASIBLE): return S.StatusName(r), None
    return S.StatusName(r), [(S.Value(a[i]), X[i], S.Value(c[i])) for i in range(k)]


def show(legs):
    prev = None
    for a, b, c in legs:
        print(f"b={b:4d} c={c:4d} a={a:4d}  p={c-b:4d} q={a-b:4d}")
