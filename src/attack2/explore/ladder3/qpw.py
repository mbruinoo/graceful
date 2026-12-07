#!/usr/bin/env python3
"""q_s = s-2 (kappa=m-2) and p piecewise with given slopes (pieces contiguous in s, free breaks/offsets).
usage: qpw.py tl dq slopes(comma) m..."""
import sys
sys.dont_write_bytecode = True
sys.path.insert(0, "../top3c")
from ortools.sat.python import cp_model
from ladder import model, legs_of
from check import is_block, splits

def pw(M, seq, slopes, lo=-400, hi=400):
    n = len(seq); K = len(slopes)
    br = [M.NewIntVar(0, n, "") for r in range(K-1)]   # piece r covers indices [br[r-1], br[r])
    for r in range(K-2): M.Add(br[r] <= br[r+1])
    off = [M.NewIntVar(lo, hi, "") for r in range(K)]
    for j in range(n):
        le = []
        for r in range(K-1):
            z = M.NewBoolVar(""); M.Add(j < br[r]).OnlyEnforceIf(z); M.Add(j >= br[r]).OnlyEnforceIf(z.Not()); le.append(z)
        for r in range(K):
            cond = []
            if r < K-1: cond.append(le[r])
            if r > 0: cond.append(le[r-1].Not())
            M.Add(seq[j] == slopes[r]*j + off[r]).OnlyEnforceIf(cond)
    return br, off

def run(m, h, dq, slopes, tl, uslopes=None):
    out = {}
    def ex(M, p, q, a, b, c):
        for j in range(2*h): M.Add(q[j] == j + 1 + m + dq)
        out["p"] = pw(M, p, slopes)
        if uslopes:
            out["a"] = pw(M, a, uslopes[0]); out["b"] = pw(M, b, uslopes[1]); out["c"] = pw(M, c, uslopes[2])
    M, V = model(m, h, ex)
    S = cp_model.CpSolver(); S.parameters.max_time_in_seconds = tl; S.parameters.num_workers = 4
    r = S.Solve(M)
    if r in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        vals = [[S.Value(v) for v in vs] for vs in V]
        legs = legs_of(m, h, *vals); assert is_block(m, 3*h, legs) and m+2*h in splits(m, legs)
        return S.StatusName(r), vals, {k: ([S.Value(x) for x in v[0]], [S.Value(x) for x in v[1]]) for k, v in out.items()}
    return S.StatusName(r), None, None

if __name__ == "__main__":
    tl = float(sys.argv[1]); dq = int(sys.argv[2]); slopes = list(map(int, sys.argv[3].split(",")))
    for m in map(int, sys.argv[4:]):
        h = m+2 if m % 2 else m+3
        st, v, info = run(m, h, dq, slopes, tl)
        print(m, h, st, info, flush=True)
        if v:
            p, q, a, b, c = v
            print("  p by s:", [(m+1+j, p[j]) for j in range(2*h)])
            print("  uppers:", sorted(zip(a, b, c)))
