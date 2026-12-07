#!/usr/bin/env python3
"""Skeleton: q_s = s-2; E-run s in [m+8,2m+8]: p = 8m+22-2s.  Rest free (+ regularity objective on p, uppers).
usage: skel.py tl reg|noreg m..."""
import sys
sys.dont_write_bytecode = True
sys.path.insert(0, "../top3c")
from ortools.sat.python import cp_model
from ladder import model, legs_of
from check import is_block, splits

def run(m, h, tl, reg, extra=None):
    def ex(M, p, q, a, b, c):
        for j in range(2*h):
            s = m+1+j
            M.Add(q[j] == s - 2)
            if m+8 <= s <= 2*m+8: M.Add(p[j] == 8*m+22-2*s)
        if extra: extra(M, p, q, a, b, c)
    M, V = model(m, h, ex)
    p, q, a, b, c = V
    if reg:
        obj = []
        for seq in (p, a, b, c):
            for j in range(1, len(seq)-1):
                t = M.NewBoolVar(""); M.Add(seq[j-1] - 2*seq[j] + seq[j+1] == 0).OnlyEnforceIf(t.Not()); obj.append(t)
        M.Minimize(sum(obj))
    S = cp_model.CpSolver(); S.parameters.max_time_in_seconds = tl; S.parameters.num_workers = 4
    r = S.Solve(M)
    if r in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        vals = [[S.Value(v) for v in vs] for vs in V]
        legs = legs_of(m, h, *vals); assert is_block(m, 3*h, legs) and m+2*h in splits(m, legs)
        return S.StatusName(r), vals
    return S.StatusName(r), None

if __name__ == "__main__":
    tl = float(sys.argv[1]); reg = sys.argv[2] == "reg"
    for m in map(int, sys.argv[3:]):
        h = m+2
        st, v = run(m, h, tl, reg)
        print(m, h, st, flush=True)
        if v:
            p, q, a, b, c = v
            print("  lo:", [(m+1+j, p[j], 2*(m+1+j)+p[j]-(m+1+j)) for j in range(7)])
            print("  hi:", [(m+1+j, p[j], p[j]+m+1+j) for j in range(m+8, 2*h)])
            print("  uppers:", sorted(zip(a, b, c)))
