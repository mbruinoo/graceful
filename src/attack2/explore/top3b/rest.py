#!/usr/bin/env python3
"""Fix some legs, solve for the remaining G legs (general directions) by CP-SAT.  Used to grow the
even family: fixed pieces P1, P2 (formulas in t), free rest.  Usage: rest.py m t [time] [seed]"""
import sys
sys.dont_write_bytecode = True
from ortools.sat.python import cp_model
from check import is_block

def solve_rest(m, k, fixed, tl=60, seed=0, lowfirst=False):
    lo, hi = m + 1, m + 3 * k
    usedL = {v for l in fixed for v in l}
    usedN = {v for (a, b, c) in fixed for v in (a, abs(a - b), abs(b - c))}
    assert len(usedL) == 3 * len(fixed) and len(usedN) == 3 * len(fixed)
    freeL = sorted(set(range(lo, hi + 1)) - usedL); freeN = sorted(set(range(lo, hi + 1)) - usedN)
    G = k - len(fixed)
    M = cp_model.CpModel()
    D = lambda vals: M.NewIntVarFromDomain(cp_model.Domain.FromValues(vals), "")
    both = sorted(set(freeL) & set(freeN))
    X = [[D(both), D(freeL), D(freeL)] for g in range(G)]
    N1 = []; N2 = []; N3 = []
    for x1, x2, x3 in X:
        q = D(freeN); p = D(freeN)
        M.AddAbsEquality(q, x1 - x2); M.AddAbsEquality(p, x2 - x3)
        M.Add(x1 > q); M.Add(q > p)
        N2.append(q); N3.append(p)
    M.AddAllDifferent([v for l in X for v in l])
    M.AddAllDifferent([l[0] for l in X] + N2 + N3)
    for g in range(G - 1): M.Add(X[g][0] > X[g + 1][0])
    S = cp_model.CpSolver(); S.parameters.max_time_in_seconds = tl; S.parameters.num_workers = 4
    S.parameters.random_seed = seed
    r = S.Solve(M)
    if r not in (cp_model.OPTIMAL, cp_model.FEASIBLE): return S.StatusName(r), None
    rest = [tuple(S.Value(v) for v in l) for l in X]
    assert is_block(m, k, list(fixed) + rest)
    return "SAT", rest

def evenP(m, t):
    L = []
    for i in range(1, m + 1): L.append((5*m+5*t-1+2*i, m+2+i, 4*m+5+t-i))
    for i in range(1, m + t - 1): L.append((5*m+5*t-2+2*i, 2*m+4+i, 5*m+5*t-2-i))
    return L

if __name__ == "__main__":
    m, t = int(sys.argv[1]), int(sys.argv[2])
    tl = float(sys.argv[3]) if len(sys.argv) > 3 else 60
    st, rest = solve_rest(m, 2 * m + 2 * t, evenP(m, t), tl, int(sys.argv[4]) if len(sys.argv) > 4 else 0)
    print(m, t, st)
    if rest:
        for l in rest: print(l, "lens", l[0], abs(l[0]-l[1]), abs(l[1]-l[2]))
