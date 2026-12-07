#!/usr/bin/env python3
"""Zigzag block with prescribed sets A (first labels), B (second), C (third).
solve(m, k, A, B, C) -> legs or None.  Legs (a, b, c): c = b + L3, a = b + L2."""
import sys
sys.dont_write_bytecode = True
from ortools.sat.python import cp_model
from families import is_block

def solve(m, k, A, B, C, tl=60, extra=None):
    A, B, C = sorted(A), sorted(B), sorted(C)
    M = cp_model.CpModel()
    a = [M.NewIntVarFromDomain(cp_model.Domain.FromValues(A), "") for _ in B]
    c = [M.NewIntVarFromDomain(cp_model.Domain.FromValues(C), "") for _ in B]
    M.AddAllDifferent(a); M.AddAllDifferent(c)
    P = sorted(B + C)
    L2 = [M.NewIntVarFromDomain(cp_model.Domain.FromValues(P), "") for _ in B]
    L3 = [M.NewIntVarFromDomain(cp_model.Domain.FromValues(P), "") for _ in B]
    for i, b in enumerate(B):
        M.Add(a[i] - b == L2[i]); M.Add(c[i] - b == L3[i]); M.Add(c[i] < a[i])
    M.AddAllDifferent(L2 + L3)
    if extra: extra(M, B, a, c)
    S = cp_model.CpSolver(); S.parameters.max_time_in_seconds = tl; S.parameters.num_workers = 8
    r = S.Solve(M)
    if r in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        legs = [(S.Value(a[i]), b, S.Value(c[i])) for i, b in enumerate(B)]
        assert is_block(m, k, legs)
        return "SAT", legs
    return S.StatusName(r), None

def show(legs):
    for x1, x2, x3 in sorted(legs, key=lambda l: l[1]):
        print(f"b={x2:4d} c={x3:4d} a={x1:4d}  L3={x3-x2:4d} L2={x1-x2:4d}")

if __name__ == "__main__":
    for m in range(1, 9):
        k = 2*m + 2
        B = list(range(m+1, 3*m+3)); C = list(range(3*m+3, 4*m+4)) + list(range(4*m+6, 5*m+7))
        A = [4*m+4, 4*m+5] + list(range(5*m+7, 7*m+7))
        st, legs = solve(m, k, A, B, C, 60)
        print(m, k, st)
        if legs and m in (5, 6): show(legs)
