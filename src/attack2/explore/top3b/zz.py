#!/usr/bin/env python3
"""Zigzag top blocks of legs of length 3 (legs b < c < a; lengths a, a-b, c-b), CP-SAT with
type-word variables.  Label types: X (second label b), Y (third label c), Z (first label a).
Length types: 1 (= a), 2 (= a-b), 3 (= c-b).
Usage: zz.py m k [--time T] [--seed S] [--minruns] [--xbottom] [--workers W]
Prints the type words and the legs."""
import sys
sys.dont_write_bytecode = True
import argparse
from ortools.sat.python import cp_model


def is_block(m, k, legs):
    if len(legs) != k: return False
    R = list(range(m + 1, m + 3 * k + 1)); labs, lens = [], []
    for x1, x2, x3 in legs:
        l1, l2, l3 = x1, abs(x1 - x2), abs(x2 - x3)
        if not (l1 > l2 > l3): return False
        labs += [x1, x2, x3]; lens += [l1, l2, l3]
    return sorted(labs) == R and sorted(lens) == R


def model(m, k, extra=None):
    lo, hi = m + 1, m + 3 * k
    V = range(lo, hi + 1)
    M = cp_model.CpModel()
    # leg i has second label b_i; b sorted increasing
    b = [M.NewIntVar(lo, hi, f"b{i}") for i in range(k)]
    p = [M.NewIntVar(lo, hi, f"p{i}") for i in range(k)]   # L3
    q = [M.NewIntVar(lo, hi, f"q{i}") for i in range(k)]   # L2
    c = [M.NewIntVar(lo, hi, f"c{i}") for i in range(k)]
    a = [M.NewIntVar(lo, hi, f"a{i}") for i in range(k)]
    for i in range(k):
        M.Add(c[i] == b[i] + p[i]); M.Add(a[i] == b[i] + q[i]); M.Add(p[i] < q[i])
    for i in range(k - 1): M.Add(b[i] < b[i + 1])
    M.AddAllDifferent(b + c + a)
    M.AddAllDifferent(a + p + q)
    # type booleans
    T = {}
    for v in V:
        for nm, arr in (("X", b), ("Y", c), ("Z", a), ("2", q), ("3", p)):
            zs = []
            for i in range(k):
                z = M.NewBoolVar("")
                M.Add(arr[i] == v).OnlyEnforceIf(z); M.Add(arr[i] != v).OnlyEnforceIf(z.Not())
                zs.append(z)
            t = M.NewBoolVar(f"{nm}{v}"); M.Add(sum(zs) == t); T[nm, v] = t
        M.Add(T["X", v] + T["Y", v] + T["Z", v] == 1)
        M.Add(T["Z", v] + T["2", v] + T["3", v] == 1)
    if extra: extra(M, b, c, a, p, q, T)
    return M, b, c, a, p, q, T


def changes(M, T, names, V):
    out = []
    V = list(V)
    for j in range(1, len(V)):
        for nm in names:
            s = M.NewBoolVar("")
            M.AddBoolAnd([T[nm, V[j]], T[nm, V[j - 1]].Not()]).OnlyEnforceIf(s)
            M.AddBoolOr([T[nm, V[j]].Not(), T[nm, V[j - 1]]]).OnlyEnforceIf(s.Not())
            out.append(s)
    return out


def run(m, k, tl=60, seed=0, minruns=False, workers=8, extra=None):
    M, b, c, a, p, q, T = model(m, k, extra)
    V = range(m + 1, m + 3 * k + 1)
    if minruns == 2:
        M.Minimize(sum(changes(M, T, "X", V)) + sum(changes(M, T, "Z", V)))
    elif minruns:
        M.Minimize(sum(changes(M, T, "XYZ", V)) + sum(changes(M, T, "Z23", V)))
    S = cp_model.CpSolver(); S.parameters.max_time_in_seconds = tl
    S.parameters.num_workers = workers; S.parameters.random_seed = seed
    r = S.Solve(M)
    if r not in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        return S.StatusName(r), None, None
    legs = [(S.Value(a[i]), S.Value(b[i]), S.Value(c[i])) for i in range(k)]
    assert is_block(m, k, legs)
    w1 = "".join(n for v in V for n in "XYZ" if S.Value(T[n, v]))
    w2 = "".join(n for v in V for n in "Z23" if S.Value(T[n, v]))
    return S.StatusName(r), legs, (w1, w2)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("m", type=int); ap.add_argument("k", type=int)
    ap.add_argument("--time", type=float, default=60); ap.add_argument("--seed", type=int, default=0)
    ap.add_argument("--minruns", type=int, default=0); ap.add_argument("--workers", type=int, default=8)
    ap.add_argument("--xbottom", action="store_true"); ap.add_argument("--l3bottom", action="store_true")
    A = ap.parse_args()
    def ex(M, b, c, a, p, q, T):
        if A.xbottom:
            for i in range(A.k): M.Add(b[i] == A.m + 1 + i)
        if A.l3bottom:
            for i in range(A.k): M.Add(p[i] <= A.m + A.k)
    st, legs, w = run(A.m, A.k, A.time, A.seed, A.minruns, A.workers, ex)
    print(A.m, A.k, st)
    if legs:
        print("labels :", w[0]); print("lengths:", w[1])
        for x1, x2, x3 in sorted(legs, key=lambda l: l[1]):
            print(f"b={x2:4d} c={x3:4d} a={x1:4d}  L3={x3-x2:4d} L2={x1-x2:4d}")
