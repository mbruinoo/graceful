"""CP-SAT, A=4, M=1, all leaves at the bottom, co-lengths in four exact layers,
leaf lengths [1,J], but the top/bottom split of the labels is free within a margin g:
top coords in [0,2J-1+g], bottom coords in [1,3J+g], all labels 1..5J used once.
"""
import sys
from ortools.sat.python import cp_model

def solve(J, g, tl=60, lay=(0, 1, 2, 3), extra=None, seed=0):
    m = cp_model.CpModel(); M5 = 5*J
    u1 = [m.NewIntVar(0, 2*J-1+g, "") for i in range(J)]
    u3 = [m.NewIntVar(0, 2*J-1+g, "") for i in range(J)]
    b2 = [m.NewIntVar(1, 3*J+g, "") for i in range(J)]
    b4 = [m.NewIntVar(1, 3*J+g, "") for i in range(J)]
    f = [m.NewIntVar(1, 3*J+g, "") for i in range(J)]
    labs = []
    for v in u1+u3:
        x = m.NewIntVar(1, M5, ""); m.Add(x == M5-v); labs.append(x)
    m.AddAllDifferent(labs+b2+b4+f)
    cs = [u1, [], [], []]
    for i in range(J):
        for k, e in ((1, u1[i]+b2[i]), (2, u3[i]+b2[i]), (3, u3[i]+b4[i])):
            c = m.NewIntVar(0, 4*J-1, ""); m.Add(c == e); cs[k].append(c)
        m.Add(u3[i] > u1[i]); m.Add(b4[i] > b2[i])
    L = [m.NewIntVar(1, J, "") for i in range(J)]
    for i in range(J): m.AddAbsEquality(L[i], b4[i]-f[i])
    m.AddAllDifferent(L)
    m.AddAllDifferent(cs[0]+cs[1]+cs[2]+cs[3])
    for k in lay:
        for i in range(J): m.Add(cs[k][i] >= k*J); m.Add(cs[k][i] <= (k+1)*J-1)
    if 0 in lay:
        for i in range(J): m.Add(u1[i] == i)
    if extra: extra(m, dict(u1=u1, u3=u3, b2=b2, b4=b4, f=f))
    sv = cp_model.CpSolver(); sv.parameters.max_time_in_seconds = tl
    sv.parameters.num_workers = 4; sv.parameters.random_seed = seed
    st = sv.Solve(m)
    if st in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        return sv.StatusName(st), [tuple(sv.Value(v[i]) for v in (u1, b2, u3, b4, f)) for i in range(J)]
    return sv.StatusName(st), None

if __name__ == "__main__":
    J = int(sys.argv[1]); g = int(sys.argv[2]); tl = float(sys.argv[3])
    st, sol = solve(J, g, tl)
    print(J, g, st)
    if sol:
        tops = sorted([a for a, *_ in sol]+[c for _, _, c, _, _ in sol])
        print("top set", tops)
        for s in sol: print(s, "L", s[3]-s[4])
