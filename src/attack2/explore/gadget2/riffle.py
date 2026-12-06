# Realisations of a multiset X minimising the number of descents of rho (rho = riffle of blocks).
import sys
from collections import Counter
from ortools.sat.python import cp_model
def F(p, q):
    return [2*s*v for v in range(1, p+1) for s in (1, -1)] + [s*(2*v-1) for v in range(1, q+1) for s in (1, -1)]
def mindesc(X, time=20, maxdesc=None):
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
    des = []
    for i in range(1, D):
        b = m.NewBoolVar(""); m.Add(r[i+1] > r[i]).OnlyEnforceIf(b.Not()); m.Add(r[i+1] < r[i]).OnlyEnforceIf(b); des.append(b)
    m.Minimize(sum(des))
    s = cp_model.CpSolver(); s.parameters.max_time_in_seconds = time; s.parameters.num_workers = 4
    st = s.Solve(m)
    return [s.Value(r[i]) for i in range(1, D+1)], int(s.ObjectiveValue()), s.StatusName(st)
if __name__ == "__main__":
    P = int(sys.argv[1]); Qm = int(sys.argv[2])
    for p in range(0, P+1):
        for q in range(1, Qm+1):
            rho, k, st = mindesc(F(p, q))
            print(p, q, k, st, rho, flush=True)
