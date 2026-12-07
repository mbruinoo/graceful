#!/usr/bin/env python3
"""Rank-form model of a ladder top block with E legs of length 2, O legs of length 3.
Ranks r = label - m.  V=[1,O] valleys, T2=[O+1,O+E] even tips, T3=[O+E+1,2O+E] odd tips, F=[2O+E+1, 3O+2E] first labels.
Variables: for valley i: t_i (tip of its 3-leg), f_i (first label of its 3-leg); for even tip j: g_j (first label).
Differences t_i-i, f_i-i, g_j-j must be exactly [m+1, m+E+2O].
Objective (optional): maximise number of 'smooth' steps |x_{i+1}-x_i| in allowed set.
usage: ladrank.py m E O [--t T] [--smooth]
"""
import sys
sys.dont_write_bytecode = True
from ortools.sat.python import cp_model

def solve(m, E, O, T=120, smooth=False, w=4, steps=(1,2), extra=None):
    N = 2*E+3*O
    V = range(1, O+1); T2 = range(O+1, O+E+1); T3lo, T3hi = O+E+1, 2*O+E; Flo, Fhi = 2*O+E+1, N
    md = cp_model.CpModel()
    t = {i: md.NewIntVar(T3lo, T3hi, f"t{i}") for i in V}
    f = {i: md.NewIntVar(Flo, Fhi, f"f{i}") for i in V}
    g = {j: md.NewIntVar(Flo, Fhi, f"g{j}") for j in T2}
    md.AddAllDifferent(list(t.values()))
    md.AddAllDifferent(list(f.values()) + list(g.values()))
    D = []
    for i in V:
        for x in (t[i], f[i]):
            d = md.NewIntVar(m+1, m+E+2*O, "")
            md.Add(d == x - i); D.append(d)
    for j in T2:
        d = md.NewIntVar(m+1, m+E+2*O, "")
        md.Add(d == g[j] - j); D.append(d)
    md.AddAllDifferent(D)
    if extra: extra(md, t, f, g)
    if smooth:
        sm = []
        allowed = sorted(set(list(steps) + [-s for s in steps]))
        for seq in ([t[i] for i in V], [f[i] for i in V], [g[j] for j in T2]):
            for a, b in zip(seq, seq[1:]):
                s = md.NewBoolVar("")
                dl = md.NewIntVar(-N, N, "")
                md.Add(dl == b - a)
                md.AddAllowedAssignments([dl], [(v,) for v in allowed]).OnlyEnforceIf(s)
                sm.append(s)
        md.Maximize(sum(sm))
    s = cp_model.CpSolver(); s.parameters.max_time_in_seconds = T; s.parameters.num_workers = w
    st = s.Solve(md)
    if st in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        return s.StatusName(st), {i: s.Value(t[i]) for i in V}, {i: s.Value(f[i]) for i in V}, {j: s.Value(g[j]) for j in T2}
    return s.StatusName(st), None, None, None

if __name__ == "__main__":
    a = sys.argv[1:]
    T = 120.0
    if "--t" in a:
        k = a.index("--t"); T = float(a[k+1]); del a[k:k+2]
    sm = "--smooth" in a; a = [x for x in a if x != "--smooth"]
    m, E, O = map(int, a[:3])
    st, t, f, g = solve(m, E, O, T, sm)
    print(st)
    if t:
        print("V  i : t f  | d1 d3")
        for i in t: print(f"{i:3d}: {t[i]:3d} {f[i]:3d} | {t[i]-i:3d} {f[i]-i:3d}")
        print("T2 j : g | d2")
        for j in g: print(f"{j:3d}: {g[j]:3d} | {g[j]-j:3d}")
