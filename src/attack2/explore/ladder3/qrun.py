#!/usr/bin/env python3
"""q-run ladders: q_s = s-m+kappa (index j=1..2h: q_j=j+kappa); p free; uppers free.
Regularity objective: nonzero second differences of p (by s) and of uppers sorted by a.
usage: qrun.py tl kappa_minus_m(int, kappa=m+this) reg|noreg m..."""
import sys
sys.dont_write_bytecode = True
sys.path.insert(0, "../top3c")
from ortools.sat.python import cp_model
from ladder import model, legs_of
from check import is_block, splits

def run(m, h, kap, tl, reg, extra2=None):
    def ex(M, p, q, a, b, c):
        for j in range(2*h): M.Add(q[j] == j + 1 + kap)
        if extra2: extra2(M, p, q, a, b, c)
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
        return S.StatusName(r), vals, (S.ObjectiveValue() if reg else None)
    return S.StatusName(r), None, None

if __name__ == "__main__":
    tl = float(sys.argv[1]); dk = int(sys.argv[2]); reg = sys.argv[3] == "reg"
    for m in map(int, sys.argv[4:]):
        h = m+2 if m % 2 else m+3
        st, v, ob = run(m, h, m+dk, tl, reg)
        print(m, h, "kappa", m+dk, st, ob, flush=True)
        if v:
            p, q, a, b, c = v
            print("  p by s:", [(m+1+j, p[j]) for j in range(2*h)])
            print("  uppers:", list(zip(a, b, c)))
