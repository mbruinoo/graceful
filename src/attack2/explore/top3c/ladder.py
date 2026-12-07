#!/usr/bin/env python3
"""Perfect ladders in shifted coordinates.  Offset m, h, T = m+2h, k = 3h.
Rung j = 1..2h: valley m+j, L2 = T+p_j, L3 = T+q_j, leg (T+p_j+m+j, m+j, T+q_j+m+j).
Upper i = 1..h: leg (T+a_i, T+b_i, T+c_i), lengths |a-b| > |b-c| covering [m+1, m+2h].
Usage: ladder.py m h [time]"""
import sys
sys.dont_write_bytecode = True
from ortools.sat.python import cp_model
from check import is_block, splits


def model(m, h, extra=None):
    T = m + 2 * h; U = 7 * h
    M = cp_model.CpModel()
    p = [M.NewIntVar(1, U, f"p{j}") for j in range(2 * h)]
    q = [M.NewIntVar(1, U, f"q{j}") for j in range(2 * h)]
    a = [M.NewIntVar(1, U, f"a{i}") for i in range(h)]
    b = [M.NewIntVar(1, U, f"b{i}") for i in range(h)]
    c = [M.NewIntVar(1, U, f"c{i}") for i in range(h)]
    f = [p[j] + m + j + 1 for j in range(2 * h)]
    g = [q[j] + m + j + 1 for j in range(2 * h)]
    for j in range(2 * h):
        M.Add(p[j] > q[j]); M.Add(f[j] <= U)
    M.AddAllDifferent(f + g + a + b + c)
    M.AddAllDifferent(f + a + p + q)
    d1 = [M.NewIntVar(m + 1, m + 2 * h, "") for i in range(h)]
    d2 = [M.NewIntVar(m + 1, m + 2 * h, "") for i in range(h)]
    for i in range(h):
        M.AddAbsEquality(d1[i], a[i] - b[i]); M.AddAbsEquality(d2[i], b[i] - c[i])
        M.Add(d1[i] > d2[i])
    M.AddAllDifferent(d1 + d2)
    for i in range(h - 1): M.Add(a[i] > a[i + 1])
    if extra: extra(M, p, q, a, b, c)
    return M, (p, q, a, b, c)


def legs_of(m, h, p, q, a, b, c):
    T = m + 2 * h
    L = [(T + p[j] + m + j + 1, m + j + 1, T + q[j] + m + j + 1) for j in range(2 * h)]
    L += [(T + a[i], T + b[i], T + c[i]) for i in range(h)]
    return L


def solve(m, h, tl=60, extra=None, workers=4, seed=0):
    M, V = model(m, h, extra)
    S = cp_model.CpSolver(); S.parameters.max_time_in_seconds = tl; S.parameters.num_workers = workers
    S.parameters.random_seed = seed
    r = S.Solve(M)
    if r in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        vals = [[S.Value(v) for v in vs] for vs in V]
        legs = legs_of(m, h, *vals)
        assert is_block(m, 3 * h, legs) and (m + 2 * h) in splits(m, legs)
        return "SAT", vals, legs
    return ("UNSAT" if r == cp_model.INFEASIBLE else "UNKNOWN"), None, None


if __name__ == "__main__":
    m, h = int(sys.argv[1]), int(sys.argv[2])
    tl = float(sys.argv[3]) if len(sys.argv) > 3 else 60
    st, vals, legs = solve(m, h, tl)
    print(m, h, st)
    if vals:
        p, q, a, b, c = vals
        print("rungs j:p,q", [(j + 1, p[j], q[j]) for j in range(2 * h)])
        print("uppers a,b,c", sorted(zip(a, b, c)))
