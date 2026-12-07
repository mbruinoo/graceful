#!/usr/bin/env python3
"""Zigzag top block, E legs (a>b), O legs (a>b<c), F = top k labels imposed, free roles below.
Rank form: r = label - m. Smoothness objective.  usage: zig.py m E O [--t T]"""
import sys
sys.dont_write_bytecode = True
from ortools.sat.python import cp_model
sys.path.insert(0, '.')
from sat import check_block

def solve(m, E, O, T=120, w=4, steps=(1, 2), extra=None, topF=True):
    k = E + O; N = 2*E + 3*O; R = E + 2*O
    md = cp_model.CpModel()
    lo = 1; hiR = R if topF else N
    b = [md.NewIntVar(1, hiR, f"b{i}") for i in range(O)]
    c = [md.NewIntVar(1, hiR, f"c{i}") for i in range(O)]
    a = [md.NewIntVar(R+1 if topF else 1, N, f"a{i}") for i in range(O)]
    bb = [md.NewIntVar(1, hiR, f"bb{j}") for j in range(E)]
    aa = [md.NewIntVar(R+1 if topF else 1, N, f"aa{j}") for j in range(E)]
    md.AddAllDifferent(b + c + a + bb + aa)
    D = []
    for i in range(O):
        md.Add(c[i] > b[i]); md.Add(a[i] > c[i])
        for x in (a[i], c[i]):
            d = md.NewIntVar(m+1, m+R, ""); md.Add(d == x - b[i]); D.append(d)
    for j in range(E):
        md.Add(aa[j] > bb[j])
        d = md.NewIntVar(m+1, m+R, ""); md.Add(d == aa[j] - bb[j]); D.append(d)
    md.AddAllDifferent(D)
    for i in range(O-1): md.Add(b[i] < b[i+1])
    for j in range(E-1): md.Add(bb[j] < bb[j+1])
    if extra: extra(md, b, c, a, bb, aa)
    sm = []
    allowed = sorted(set(list(steps) + [-s for s in steps]))
    for seq in (a, c, aa, b, bb):
        for x, y in zip(seq, seq[1:]):
            s = md.NewBoolVar(""); dl = md.NewIntVar(-N, N, ""); md.Add(dl == y - x)
            md.AddAllowedAssignments([dl], [(v,) for v in allowed]).OnlyEnforceIf(s); sm.append(s)
    md.Maximize(sum(sm))
    s = cp_model.CpSolver(); s.parameters.max_time_in_seconds = T; s.parameters.num_workers = w
    st = s.Solve(md)
    if st in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        B = [s.Value(x) for x in b]; C = [s.Value(x) for x in c]; A = [s.Value(x) for x in a]
        BB = [s.Value(x) for x in bb]; AA = [s.Value(x) for x in aa]
        legs = [(A[i]+m, B[i]+m, C[i]+m) for i in range(O)] + [(AA[j]+m, BB[j]+m) for j in range(E)]
        err = check_block(m, legs)
        assert err is None, err
        return s.StatusName(st), (B, C, A, BB, AA)
    return s.StatusName(st), None

def show(m, sol):
    B, C, A, BB, AA = sol
    R = len(BB) + 2*len(B)
    role = {}
    for x in B: role[x] = 'V'
    for x in C: role[x] = 't'
    for x in BB: role[x] = 'e'
    print("roles 1..R:", "".join(role[r] for r in range(1, R+1)))
    print("3-legs (b: c a | c-b a-b):")
    for i in range(len(B)): print(f"  {B[i]:3d}: {C[i]:3d} {A[i]:3d} | {C[i]-B[i]:3d} {A[i]-B[i]:3d}")
    print("2-legs (b: a | a-b):")
    for j in range(len(BB)): print(f"  {BB[j]:3d}: {AA[j]:3d} | {AA[j]-BB[j]:3d}")

if __name__ == "__main__":
    a = sys.argv[1:]; T = 120.0
    if "--t" in a:
        q = a.index("--t"); T = float(a[q+1]); del a[q:q+2]
    m, E, O = map(int, a[:3])
    st, sol = solve(m, E, O, T)
    print(st)
    if sol: show(m, sol)
