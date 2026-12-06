"""Find top blocks maximising 'smoothness': number of consecutive outer labels
v, v+1 whose inner labels are u, u+2 on the same side (so sigma is a translation
or reflection on runs).  Prints legs, runs of O and the graph."""
import sys
from ortools.sat.python import cp_model
from show import graph

def smooth(m, k, time=60, zig=False):
    n = 2*k
    M = cp_model.CpModel()
    e = {}
    for u in range(1, n+1):
        for v in range(1, n+1):
            if u == v: continue
            d = abs(u-v) - m
            if d < 1 or d > n: continue
            if not (m+v < 2*(m+u)): continue
            if zig and v > u: continue
            e[u, v] = M.NewBoolVar("")
    outer = {x: M.NewBoolVar("") for x in range(1, n+1)}
    for x in range(1, n+1):
        asin = [e[x, v] for v in range(1, n+1) if (x, v) in e]
        asout = [e[u, x] for u in range(1, n+1) if (u, x) in e]
        M.AddExactlyOne(asin + asout)
        M.Add(sum(asout) == outer[x])
        M.Add(sum(var for (u, v), var in e.items() if abs(u-v)-m == x) == outer[x])
    zs = []
    for (u, v), var in e.items():
        if (u+2, v+1) in e and ((u < v) == (u+2 < v+1)):
            z = M.NewBoolVar("")
            M.AddImplication(z, var); M.AddImplication(z, e[u+2, v+1])
            zs.append(z)
    M.Maximize(sum(zs))
    S = cp_model.CpSolver()
    S.parameters.max_time_in_seconds = time
    S.parameters.num_workers = 8
    r = S.Solve(M)
    if r not in (cp_model.OPTIMAL, cp_model.FEASIBLE): return None
    legs = sorted([(m+u, m+v) for (u, v), var in e.items() if S.Value(var)])
    return legs, S.ObjectiveValue(), r == cp_model.OPTIMAL

def runs(S):
    S = sorted(S); out = []; a = S[0]; b = a
    for x in S[1:]:
        if x == b+1: b = x
        else: out.append((a, b)); a = b = x
    out.append((a, b)); return out

if __name__ == "__main__":
    m, k = int(sys.argv[1]), int(sys.argv[2])
    t = int(sys.argv[3]) if len(sys.argv) > 3 else 60
    legs, val, opt = smooth(m, k, t)
    O = [v for u, v in legs]
    print("m", m, "k", k, "smooth", val, "opt" if opt else "", "breaks", k - 1 - val)
    print(" O runs", runs(O), " I runs", runs([u for u, v in legs]))
    out, cyc = graph(legs)
    for v in sorted(out): print("  ", v, "->", out[v][0], out[v][1], out[v][2])
