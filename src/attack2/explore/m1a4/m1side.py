"""CP-SAT, A=4, q=1, M=1 (no (P)), with n opposite (top) leaves.
Stems 0..J-n-1 have a bottom leaf, stems J-n..J-1 a top leaf.
Top coords {u1,u3,uf} = [0,2J+n-1]; bottom {b2,b4,bottom f} = [1,3J-n];
co-lengths {u1,u1+b2,u3+b2,u3+b4, uf+b4} = [0,4J+n-1]; same-side lengths [1,J-n];
(O) u3>u1, b4>b2, uf>u3.  lay: path layers forced exact; u1 = i then.
"""
import sys
from ortools.sat.python import cp_model

def solve(J, n, lay=(0, 1, 2, 3), tl=60, extra=None, seed=0):
    m = cp_model.CpModel()
    T = 2*J+n; B = 3*J-n; K = 4*J+n
    u1 = [m.NewIntVar(0, T-1, "") for i in range(J)]
    u3 = [m.NewIntVar(0, T-1, "") for i in range(J)]
    b2 = [m.NewIntVar(1, B, "") for i in range(J)]
    b4 = [m.NewIntVar(1, B, "") for i in range(J)]
    nb = J-n
    fb = [m.NewIntVar(1, B, "") for i in range(nb)]
    ft = [m.NewIntVar(0, T-1, "") for i in range(n)]
    m.AddAllDifferent(u1+u3+ft); m.AddAllDifferent(b2+b4+fb)
    co = []
    cs = [[], [], [], []]
    for i in range(J):
        c2 = m.NewIntVar(0, K, ""); c3 = m.NewIntVar(0, K, ""); c4 = m.NewIntVar(0, K, "")
        m.Add(c2 == u1[i]+b2[i]); m.Add(c3 == u3[i]+b2[i]); m.Add(c4 == u3[i]+b4[i])
        m.Add(u3[i] > u1[i]); m.Add(b4[i] > b2[i])
        cs[0].append(u1[i]); cs[1].append(c2); cs[2].append(c3); cs[3].append(c4)
    L = []
    for i in range(nb):
        l = m.NewIntVar(1, J, ""); m.AddAbsEquality(l, b4[i]-fb[i]); L.append(l)
    if L: m.AddAllDifferent(L)
    for t in range(n):
        i = nb+t
        c5 = m.NewIntVar(0, K, ""); m.Add(c5 == ft[t]+b4[i]); m.Add(ft[t] > u3[i]); co.append(c5)
        if lay: m.Add(c5 >= 4*J)
    m.AddAllDifferent(cs[0]+cs[1]+cs[2]+cs[3]+co)
    for k in lay:
        for i in range(J):
            m.Add(cs[k][i] >= k*J); m.Add(cs[k][i] <= (k+1)*J-1)
    if 0 in lay:
        for i in range(nb-1): m.Add(u1[i] < u1[i+1])
        for i in range(nb, J-1): m.Add(u1[i] < u1[i+1])
    if extra: extra(m, dict(u1=u1, u3=u3, b2=b2, b4=b4, fb=fb, ft=ft))
    sv = cp_model.CpSolver(); sv.parameters.max_time_in_seconds = tl
    sv.parameters.num_workers = 4; sv.parameters.random_seed = seed
    st = sv.Solve(m)
    if st in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        sol = []
        for i in range(J):
            if i < nb: leaf = (True, sv.Value(fb[i]))
            else: leaf = (False, sv.Value(ft[i-nb]))
            sol.append((sv.Value(u1[i]), sv.Value(b2[i]), sv.Value(u3[i]), sv.Value(b4[i]), leaf))
        return sv.StatusName(st), sol
    return sv.StatusName(st), None

if __name__ == "__main__":
    J = int(sys.argv[1]); ns = [int(x) for x in sys.argv[2].split(',')]
    lay = tuple(int(c) for c in sys.argv[3]) if sys.argv[3] != '-' else ()
    tl = float(sys.argv[4])
    for n in ns:
        st, sol = solve(J, n, lay, tl)
        print(J, n, lay, st, sol, flush=True)
