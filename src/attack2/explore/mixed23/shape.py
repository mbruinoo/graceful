#!/usr/bin/env python3
"""Banded shape for a + b = 2m+1 (a legs of 2, b legs of 3), indices u in [0,2m]:
   x2 = m+1+u (bottom band B), 3-leg: L3 = m+1+tau(u) in B, x3 = 3m+2+(u+tau(u)-m) in M = [3m+2, 3m+1+b],
   L2 in M, x1 = x2+L2 in T;  2-leg: L2 = m+1+pi(u) in B \\ S, x1 = x2+L2 in T = [3m+2+b, 5m+2+b].
Searches with CP-SAT and prints the index data.  Usage: shape.py m b"""
import sys
sys.dont_write_bytecode = True
from ortools.sat.python import cp_model
from sat23 import is_block


def solve_shape(m, b, tl=30, sortedU3=False):
    n = 2 * m + 1
    M = cp_model.CpModel()
    is3 = [M.NewBoolVar("") for _ in range(n)]
    M.Add(sum(is3) == b)
    # partner index in B for L3 (3-legs) or L2 (2-legs); value index in M for L2 of 3-legs
    p = [M.NewIntVar(0, n - 1, "") for _ in range(n)]
    v = [M.NewIntVar(0, max(b - 1, 0), "") for _ in range(n)]
    w = [M.NewIntVar(0, n - 1, "") for _ in range(n)]
    M.AddAllDifferent(p)       # S (L3 of 3-legs) and the 2-legs' L2 together are all of B
    M.AddAllDifferent(w)
    # M values: x3 indices u+p-m for 3-legs, and L2 indices v for 3-legs: each a permutation of [0,b-1]
    x3 = [M.NewIntVar(-10 * n, 10 * n, "") for _ in range(n)]
    for u in range(n):
        M.Add(x3[u] == u + p[u] - m).OnlyEnforceIf(is3[u])
        M.Add(x3[u] >= 0).OnlyEnforceIf(is3[u]); M.Add(x3[u] <= b - 1).OnlyEnforceIf(is3[u])
        M.Add(w[u] == u + v[u] - (b - m - 1)).OnlyEnforceIf(is3[u])
        M.Add(w[u] == u + p[u] - m - b).OnlyEnforceIf(is3[u].Not())
        M.Add(x3[u] == -1 - u).OnlyEnforceIf(is3[u].Not())   # dummies, distinct and negative
        M.Add(v[u] == 0).OnlyEnforceIf(is3[u].Not())
    M.AddAllDifferent(x3)
    vv = [M.NewIntVar(-10 * n, 10 * n, "") for _ in range(n)]
    for u in range(n):
        M.Add(vv[u] == v[u]).OnlyEnforceIf(is3[u]); M.Add(vv[u] == -1 - u).OnlyEnforceIf(is3[u].Not())
    M.AddAllDifferent(vv)
    S = cp_model.CpSolver(); S.parameters.max_time_in_seconds = tl; S.parameters.num_workers = 4
    r = S.Solve(M)
    if r not in (cp_model.OPTIMAL, cp_model.FEASIBLE): return S.StatusName(r), None
    legs = []
    for u in range(n):
        x2 = m + 1 + u
        if S.Value(is3[u]):
            L3 = m + 1 + S.Value(p[u]); L2 = 3 * m + 2 + S.Value(v[u])
            legs.append([x2 + L2, x2, x2 + L3])
        else:
            legs.append([x2 + m + 1 + S.Value(p[u]), x2])
    assert is_block(m, legs), legs
    return "SAT", legs


if __name__ == "__main__":
    m, b = map(int, sys.argv[1:3])
    st, legs = solve_shape(m, b)
    print(st)
    if legs:
        for l in legs: print(*l)
