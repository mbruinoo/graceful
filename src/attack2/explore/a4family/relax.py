# fully layered A=4 (u1=i, L2 in [J,2J-1], L3 in [2J,3J-1], L4 in [3J,4J-1]) with constraints dropped
import sys
from ortools.sat.python import cp_model
def run(J, dropS=False, dropP=False, dropB=False, secs=30):
    md = cp_model.CpModel(); V=[]
    for i in range(J):
        v = dict(u1=i, u3=md.NewIntVar(J, 2*J-1, ""), b2=md.NewIntVar(1, 3*J, ""), b4=md.NewIntVar(1, 3*J, ""),
                 bf=md.NewIntVar(1, 3*J, ""), d=md.NewIntVar(J+1, 2*J, "")); V.append(v)
    md.AddAllDifferent([v["u3"] for v in V])
    if dropB: md.AddAllDifferent([v[k] for v in V for k in ("b2", "b4")])
    else: md.AddAllDifferent([v[k] for v in V for k in ("b2", "b4", "bf")])
    def perm(ex, lo, hi):
        ys=[]
        for e in ex:
            y=md.NewIntVar(lo,hi,""); md.Add(y==e); ys.append(y)
        md.AddAllDifferent(ys)
    perm([v["u1"]+v["b2"] for v in V], J, 2*J-1)
    perm([v["u3"]+v["b2"] for v in V], 2*J, 3*J-1)
    perm([v["u3"]+v["b4"] for v in V], 3*J, 4*J-1)
    if not dropP:
        md.AddAllDifferent([v["d"] for v in V]); perm([v["b4"]+v["d"] for v in V], 3*J+1, 4*J)
    L=[]
    for v in V:
        md.Add(v["b4"] > v["b2"])
        if not dropS and not dropB:
            l=md.NewIntVar(1,J,""); md.AddAbsEquality(l, v["b4"]-v["bf"]); L.append(l)
    if L: md.AddAllDifferent(L)
    s=cp_model.CpSolver(); s.parameters.max_time_in_seconds=secs; s.parameters.num_workers=4
    return s.StatusName(s.Solve(md))
for J in range(6, 14):
    print(J, 'full', run(J), 'noS', run(J, dropS=True), 'noP', run(J, dropP=True), 'noBottomLeaves(noS)', run(J, dropB=True), flush=True)
