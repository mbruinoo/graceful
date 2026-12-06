"""Solve with a prescribed outer set (labels), maximising smoothness."""
import sys
from ortools.sat.python import cp_model
from show import graph

def solve_fixed(m, k, Olab, time=30, extra=None):
    n = 2*k
    O = set(o - m for o in Olab)
    M = cp_model.CpModel(); e = {}
    for u in range(1, n+1):
        if u in O: continue
        for v in O:
            d = abs(u-v) - m
            if d not in O: continue
            if not (m+v < 2*(m+u)): continue
            e[u, v] = M.NewBoolVar("")
    for x in range(1, n+1):
        if x in O:
            M.AddExactlyOne([e[u, x] for u in range(1, n+1) if (u, x) in e])
            M.AddExactlyOne([var for (u, v), var in e.items() if abs(u-v)-m == x])
        else:
            M.AddExactlyOne([e[x, v] for v in O if (x, v) in e])
    zs = []
    for (u, v), var in e.items():
        if (u+2, v+1) in e and ((u < v) == (u+2 < v+1)):
            z = M.NewBoolVar(""); M.AddImplication(z, var); M.AddImplication(z, e[u+2, v+1]); zs.append(z)
    M.Maximize(sum(zs))
    S = cp_model.CpSolver(); S.parameters.max_time_in_seconds = time; S.parameters.num_workers = 8
    r = S.Solve(M)
    if r not in (cp_model.OPTIMAL, cp_model.FEASIBLE): return None
    return sorted([(m+u, m+v) for (u, v), var in e.items() if S.Value(var)])

def show(m, legs):
    out, cyc = graph(legs)
    s = []
    for v in sorted(out):
        x, t, u = out[v]
        s.append(f"{v}->{x}{t}")
    return " ".join(s)

if __name__ == "__main__":
    pat = sys.argv[1]
    for m in range(int(sys.argv[2]), int(sys.argv[3])+1):
        k = eval(pat.split(";")[0], {"m": m})
        Olab = eval(pat.split(";")[1], {"m": m})
        legs = solve_fixed(m, k, Olab)
        print(m, k, "none" if legs is None else show(m, legs))
