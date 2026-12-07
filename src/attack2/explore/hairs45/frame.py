#!/usr/bin/env python3
"""Band frame for k = 2m+1+s legs of length 4: 2m+1+s-D 'k-step' legs (x1 in band 4, x2 in band 1,
x3 = x1-k, x4 = x2+k) plus D free defect legs.  Prints legs in (band, residue) form.
Usage: frame.py m s D [time]"""
import sys
sys.dont_write_bytecode = True
from ortools.sat.python import cp_model
from cpsat import check

def solve(m, s, D, tl=60, L=4, workers=4):
    k = 2 * m + 1 + s; N = L * k; lo, hi = m + 1, m + N
    M = cp_model.CpModel(); legs = []
    for i in range(k - D):
        r1 = M.NewIntVar(1, k, ""); r2 = M.NewIntVar(1, k, "")
        x1 = m + 3 * k + r1; x2 = m + r2
        legs.append([x1, x2, x1 - k, x2 + k])
    for g in range(D):
        legs.append([M.NewIntVar(lo, hi, "") for j in range(L)])
    labs, lens = [], []
    for row in legs:
        prev, pl = 0, None
        for j in range(L):
            x = row[j]
            if not isinstance(x, cp_model.IntVar):
                v = M.NewIntVar(lo, hi, ""); M.Add(v == x); x = v; row[j] = v
            l = M.NewIntVar(lo, hi, ""); M.AddAbsEquality(l, x - prev)
            if pl is not None: M.Add(pl > l)
            labs.append(x); lens.append(l); prev, pl = x, l
    M.AddAllDifferent(labs); M.AddAllDifferent(lens)
    for i in range(k - D - 1): M.Add(legs[i][0] > legs[i + 1][0])
    S = cp_model.CpSolver(); S.parameters.max_time_in_seconds = tl; S.parameters.num_workers = workers
    r = S.Solve(M)
    if r in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        out = [[S.Value(v) for v in row] for row in legs]; assert check(L, m, out)
        return "SAT", out
    return S.StatusName(r), None

def show(m, s, legs, D):
    k = 2 * m + 1 + s
    def br(x):
        q, r = divmod(x - m - 1, k); return f"B{q+1}.{r+1:<3d}"
    for idx, row in enumerate(legs):
        p = [0] + row; ls = [abs(p[j + 1] - p[j]) for j in range(4)]
        tag = "K" if idx < k - D else "*"
        print(tag, " ".join(f"{x:4d}" for x in row), "|", " ".join(br(x) for x in row), "| lens", " ".join(br(l) for l in ls))

if __name__ == "__main__":
    m, s, D = map(int, sys.argv[1:4]); tl = float(sys.argv[4]) if len(sys.argv) > 4 else 60
    st, legs = solve(m, s, D, tl)
    print(f"m={m} s={s} k={2*m+1+s} D={D}", st)
    if legs: show(m, s, legs, D)
