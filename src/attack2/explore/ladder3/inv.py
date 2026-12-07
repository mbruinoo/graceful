#!/usr/bin/env python3
"""Chain-length-2 ladders: q-heads are exactly the p's, so {b,c} = {q}.
mode 'set' : only the set equality; mode 'inv': constant-sum involution s <-> S-s, p_s = q_{S-s}+(S-s)."""
import sys
sys.dont_write_bytecode = True
sys.path.insert(0, "../top3c")
from ortools.sat.python import cp_model
from ladder import model, legs_of
from check import is_block, splits

def run(m, h, mode, tl):
    def ex(M, p, q, a, b, c):
        n = 2 * h
        if mode == "inv":
            for j in range(n):       # s = m+j+1 ; partner s' = S-s, index n-1-j
                M.Add(p[j] == q[n - 1 - j] + m + (n - 1 - j) + 1)
        else:
            # set equality: p is a permutation of q+s
            g = [q[j] + m + j + 1 for j in range(n)]
            for j in range(n):
                bs = [M.NewBoolVar("") for _ in range(n)]
                for i in range(n): M.Add(p[j] == g[i]).OnlyEnforceIf(bs[i])
                M.AddExactlyOne(bs)
    M, V = model(m, h, ex)
    S = cp_model.CpSolver(); S.parameters.max_time_in_seconds = tl; S.parameters.num_workers = 4
    r = S.Solve(M)
    if r in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        vals = [[S.Value(v) for v in vs] for vs in V]
        legs = legs_of(m, h, *vals); assert is_block(m, 3*h, legs) and m+2*h in splits(m, legs)
        return S.StatusName(r), vals
    return S.StatusName(r), None

if __name__ == "__main__" and len(sys.argv) > 1:
    mode = sys.argv[1]; tl = float(sys.argv[2])
    for m in map(int, sys.argv[3:]):
        h = m + 2 if m % 2 else m + 3
        st, v = run(m, h, mode, tl)
        print(m, h, st, flush=True)
        if v:
            p, q, a, b, c = v
            print("  q:", q); print("  p:", p); print("  abc:", sorted(zip(a, b, c)))
