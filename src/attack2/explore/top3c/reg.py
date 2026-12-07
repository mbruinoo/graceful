#!/usr/bin/env python3
"""Perfect ladders with a regularity objective: minimise the number of nonzero second differences
of p_j, q_j (rungs, by valley) and of a_i, b_i, c_i (uppers, by a).  Usage: reg.py m h time"""
import sys
sys.dont_write_bytecode = True
from ortools.sat.python import cp_model
from ladder import model, legs_of
from check import is_block, splits

def nz(M, e, terms):
    z = M.NewBoolVar(""); M.Add(e == 0).OnlyEnforceIf(z.Not()); terms.append(z)

def run(m, h, tl, extra=None, w=4):
    M, (p, q, a, b, c) = model(m, h, extra)
    terms = []
    for seq in (p, q, a, b, c):
        for j in range(1, len(seq) - 1): nz(M, seq[j + 1] - 2 * seq[j] + seq[j - 1], terms)
    M.Minimize(sum(terms))
    S = cp_model.CpSolver(); S.parameters.max_time_in_seconds = tl; S.parameters.num_workers = w
    r = S.Solve(M)
    if r in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        vals = [[S.Value(v) for v in vs] for vs in (p, q, a, b, c)]
        legs = legs_of(m, h, *vals)
        assert is_block(m, 3 * h, legs) and (m + 2 * h) in splits(m, legs)
        return S.ObjectiveValue(), vals
    return None, None

if __name__ == "__main__":
    m, h, tl = int(sys.argv[1]), int(sys.argv[2]), float(sys.argv[3])
    ob, vals = run(m, h, tl)
    print("m", m, "h", h, "obj", ob)
    if vals:
        p, q, a, b, c = vals
        print(" s :", [m + j + 1 for j in range(2 * h)])
        print(" p :", p); print(" q :", q)
        print(" f :", [p[j] + m + j + 1 for j in range(2 * h)])
        print(" g :", [q[j] + m + j + 1 for j in range(2 * h)])
        print(" a :", a); print(" b :", b); print(" c :", c)
