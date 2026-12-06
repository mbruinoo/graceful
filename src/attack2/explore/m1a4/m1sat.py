"""CP-SAT for A=4, q=1 one-sided cores (all core leaves at the bottom), M=1 only (no (P)).
Variables per stem i: u1,b2,u3,b4,f.  Top coords {u1,u3} = [0,2J-1]; bottom {b2,b4,f} = [1,3J];
co-lengths {u1,u1+b2,u3+b2,u3+b4} = [0,4J-1]; |b4-f| = [1,J]; u3>u1, b4>b2.
Options: lay = set of layers k (0..3) forced to be exact ([kJ,(k+1)J-1]) with u1 = i ordering.
Usage: python3 m1sat.py J [opts]
"""
import sys
from ortools.sat.python import cp_model

def solve(J, lay=(), P=False, tl=60, extra=None, seed=0, minviol=False):
    m = cp_model.CpModel()
    u1 = [m.NewIntVar(0, 2*J-1, f"u1{i}") for i in range(J)]
    u3 = [m.NewIntVar(0, 2*J-1, f"u3{i}") for i in range(J)]
    b2 = [m.NewIntVar(1, 3*J, f"b2{i}") for i in range(J)]
    b4 = [m.NewIntVar(1, 3*J, f"b4{i}") for i in range(J)]
    f = [m.NewIntVar(1, 3*J, f"f{i}") for i in range(J)]
    m.AddAllDifferent(u1+u3)
    m.AddAllDifferent(b2+b4+f)
    c1 = u1
    c2 = [m.NewIntVar(0, 4*J-1, "") for i in range(J)]
    c3 = [m.NewIntVar(0, 4*J-1, "") for i in range(J)]
    c4 = [m.NewIntVar(0, 4*J-1, "") for i in range(J)]
    L = [m.NewIntVar(1, J, "") for i in range(J)]
    for i in range(J):
        m.Add(c2[i] == u1[i]+b2[i]); m.Add(c3[i] == u3[i]+b2[i]); m.Add(c4[i] == u3[i]+b4[i])
        m.Add(u3[i] > u1[i]); m.Add(b4[i] > b2[i])
        m.AddAbsEquality(L[i], b4[i]-f[i])
    m.AddAllDifferent(c1+c2+c3+c4)
    m.AddAllDifferent(L)
    if P:
        d = [m.NewIntVar(J+1, 2*J, "") for i in range(J)]
        m.AddAllDifferent(d)
        s = [m.NewIntVar(3*J+1, 4*J, "") for i in range(J)]
        for i in range(J): m.Add(s[i] == b4[i]+d[i])
        m.AddAllDifferent(s)
    cs = [c1, c2, c3, c4]
    viol = []
    for k in lay:
        for i in range(J):
            if minviol:
                b = m.NewBoolVar("")
                m.Add(cs[k][i] >= k*J).OnlyEnforceIf(b); m.Add(cs[k][i] <= (k+1)*J-1).OnlyEnforceIf(b)
                viol.append(b.Not())
            else:
                m.Add(cs[k][i] >= k*J); m.Add(cs[k][i] <= (k+1)*J-1)
    if 0 in lay and not minviol:
        for i in range(J): m.Add(u1[i] == i)
    else:
        for i in range(J-1): m.Add(u1[i] < u1[i+1])
    if minviol: m.Minimize(sum(viol))
    if extra: extra(m, dict(u1=u1,u3=u3,b2=b2,b4=b4,f=f,c2=c2,c3=c3,c4=c4,L=L))
    sv = cp_model.CpSolver(); sv.parameters.max_time_in_seconds = tl
    sv.parameters.num_workers = 4; sv.parameters.random_seed = seed
    st = sv.Solve(m)
    name = sv.StatusName(st)
    if st in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        sol = [tuple(sv.Value(v[i]) for v in (u1, b2, u3, b4, f)) for i in range(J)]
        return name, sol, (sv.ObjectiveValue() if minviol else None)
    return name, None, None

def core_json(J, sol):
    return {"J": J, "A": 4, "q": 1, "tau": 2, "beta": 3,
            "core": [[[a, b, c, d], [[True, e]], 0] for a, b, c, d, e in sol]}

if __name__ == "__main__":
    J = int(sys.argv[1]); lay = tuple(int(x) for x in sys.argv[2]) if len(sys.argv) > 2 and sys.argv[2] != '-' else ()
    tl = float(sys.argv[3]) if len(sys.argv) > 3 else 60
    mv = len(sys.argv) > 4 and sys.argv[4] == 'min'
    print(J, lay, solve(J, lay, tl=tl, minviol=mv))
