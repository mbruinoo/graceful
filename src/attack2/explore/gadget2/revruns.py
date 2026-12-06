# Realisations of X maximising reversal-run structure: count x with rho(x+1) = rho(x) - 1.
import sys
from collections import Counter
from ortools.sat.python import cp_model
def F(p, q): return [2*s*v for v in range(1, p+1) for s in (1, -1)] + [s*(2*v-1) for v in range(1, q+1) for s in (1, -1)]
def best(X, time=20):
    D = len(X); c = Counter(X)
    m = cp_model.CpModel()
    r = [None] + [m.NewIntVar(1, D, "") for _ in range(D)]
    m.AddAllDifferent(r[1:])
    v = {}
    for i in range(1, D+1):
        lits = []
        for d in c:
            if 1 <= i + d <= D:
                b = m.NewBoolVar(""); v[i, d] = b; lits.append(b); m.Add(r[i] == i + d).OnlyEnforceIf(b)
        m.AddExactlyOne(lits)
    for d in c: m.Add(sum(b for (i, dd), b in v.items() if dd == d) == c[d])
    g = []
    for i in range(1, D):
        b = m.NewBoolVar(""); m.Add(r[i+1] == r[i] - 1).OnlyEnforceIf(b); g.append(b)
    m.Maximize(sum(g))
    s = cp_model.CpSolver(); s.parameters.max_time_in_seconds = time; s.parameters.num_workers = 4
    st = s.Solve(m)
    return [s.Value(r[i]) for i in range(1, D+1)], int(s.ObjectiveValue()), s.StatusName(st)
def runs(rho):
    out = []; i = 0; D = len(rho)
    while i < D:
        j = i
        while j + 1 < D and rho[j+1] == rho[j] - 1: j += 1
        out.append("[%d..%d]->%d.." % (i+1, j+1, rho[i]) if j > i else "%d->%d" % (i+1, rho[i]))
        i = j + 1
    return " ".join(out)
if __name__ == "__main__":
    q = int(sys.argv[1]); ps = list(map(int, sys.argv[2].split(","))); T = float(sys.argv[3])
    for p in ps:
        rho, ob, st = best(F(p, q), T)
        print(p, q, st, runs(rho), flush=True)
