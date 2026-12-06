# Find a realisation of X maximising piecewise-linearity: count x with rho(x+1)-rho(x) == rho(x+2)-rho(x+1).
import sys
from collections import Counter
from ortools.sat.python import cp_model

def smooth(X, time=30, step=1):
    D = len(X); c = Counter(X)
    m = cp_model.CpModel()
    r = [m.NewIntVar(1, D, "r%d" % i) for i in range(D + 1)]  # r[1..D]
    m.AddAllDifferent(r[1:])
    v = {}
    for i in range(1, D + 1):
        lits = []
        for d in c:
            j = i + d
            if 1 <= j <= D:
                b = m.NewBoolVar(""); v[i, d] = b; lits.append(b)
                m.Add(r[i] == j).OnlyEnforceIf(b)
        m.AddExactlyOne(lits)
    for d in c:
        m.Add(sum(v[i, d] for i in range(1, D + 1) if (i, d) in v) == c[d])
    good = []
    for x in range(1, D + 1 - 2 * step):
        g = m.NewBoolVar("")
        m.Add(r[x + step] - r[x] == r[x + 2 * step] - r[x + step]).OnlyEnforceIf(g)
        good.append(g)
    m.Maximize(sum(good))
    s = cp_model.CpSolver(); s.parameters.max_time_in_seconds = time; s.parameters.num_workers = 4
    st = s.Solve(m)
    rho = [s.Value(r[i]) for i in range(1, D + 1)]
    assert sorted(rho) == list(range(1, D + 1)) and Counter(rho[i] - i - 1 for i in range(D)) == c
    return rho, s.ObjectiveValue(), s.StatusName(st)

def F(p, q):
    return [2*s*v for v in range(1, p+1) for s in (1, -1)] + [s*(2*v-1) for v in range(1, q+1) for s in (1, -1)]

if __name__ == "__main__":
    for p in range(0, 7):
        for q in range(1, 6):
            rho, ob, st = smooth(F(p, q), time=float(sys.argv[1]) if len(sys.argv) > 1 else 10)
            print(p, q, st, int(ob), rho, flush=True)
