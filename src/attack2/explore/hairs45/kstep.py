#!/usr/bin/env python3
"""Top block search maximizing the number of k-step legs (x_{j+2} = x_j - k on odd j, + k on even j,
zigzag), i.e. lengths a, d, d-k, d-2k, ...  Usage: kstep.py L m k [time] [minsteps]"""
import sys
sys.dont_write_bytecode = True
from ortools.sat.python import cp_model
from cpsat import check

def solve(L, m, k, tl=60, need=None, workers=4):
    N = L * k; lo, hi = m + 1, m + N
    M = cp_model.CpModel()
    x = [[M.NewIntVar(lo, hi, "") for j in range(L)] for i in range(k)]
    ln = [[x[i][0]] + [M.NewIntVar(lo, hi, "") for j in range(1, L)] for i in range(k)]
    ks = [M.NewBoolVar("") for i in range(k)]
    for i in range(k):
        for j in range(1, L):
            M.AddAbsEquality(ln[i][j], x[i][j] - x[i][j - 1])
        for j in range(L - 1):
            M.Add(ln[i][j] > ln[i][j + 1])
        for j in range(2, L):
            M.Add(x[i][j] == x[i][j - 2] + (k if j % 2 == 1 else -k)).OnlyEnforceIf(ks[i])
        M.Add(x[i][1] < x[i][0]).OnlyEnforceIf(ks[i])
    M.AddAllDifferent([v for r in x for v in r]); M.AddAllDifferent([v for r in ln for v in r])
    for i in range(k - 1):
        M.Add(ks[i] >= ks[i + 1])
    if need is None: M.Maximize(sum(ks))
    else: M.Add(sum(ks) >= need)
    S = cp_model.CpSolver(); S.parameters.max_time_in_seconds = tl; S.parameters.num_workers = workers
    r = S.Solve(M)
    if r in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        legs = [[S.Value(v) for v in row] for row in x]; assert check(L, m, legs)
        return S.StatusName(r), legs, [S.Value(b) for b in ks]
    return S.StatusName(r), None, None

if __name__ == "__main__":
    L, m, k = map(int, sys.argv[1:4]); tl = float(sys.argv[4]) if len(sys.argv) > 4 else 60
    need = int(sys.argv[5]) if len(sys.argv) > 5 else None
    st, legs, ks = solve(L, m, k, tl, need)
    print(st)
    if legs:
        print("k-step legs:", sum(ks))
        for leg, b in sorted(zip(legs, ks), key=lambda z: (-z[1], -z[0][0])):
            print(("K " if b else "* ") + " ".join(f"{v - m:4d}" for v in leg))
