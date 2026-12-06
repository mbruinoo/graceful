# skrest2.py -- Skolem completion with S1', S2 = (4k-2-j, 4k+j) and (10k-1, 10k) fixed; blocks A and B free.
import sys
from ortools.sat.python import cp_model
from design import Pset, skolem_fixed, hub


def fixed2(k):
    S = dict(skolem_fixed(k))
    for j in range(2 * k):
        S[2 * j + 2] = 4 * k - 2 - j
    S[1] = 10 * k - 1
    return S


def run(k, t, reg=False, extra=None):
    J = 8 * k
    P = Pset(k); SK = fixed2(k); H = hub(k)
    m = cp_model.CpModel(); D = range(1, J + 1); p = {}
    for d in D:
        if d in SK:
            p[d] = m.NewConstant(SK[d])
        else:
            p[d] = m.NewIntVarFromDomain(cp_model.Domain.FromValues([x for x in P if x + d <= 2 * J - 1 and x < H[d]]), "")
    m.AddAllDifferent([p[d] for d in D] + [p[d] + d for d in D])
    free = [d for d in D if d not in SK]
    if reg:
        rr = []
        for d in free:
            for e in (1, 2):
                if d + e in free:
                    for c in (-1, 1):
                        b = m.NewBoolVar(""); m.Add(p[d + e] == p[d] + c).OnlyEnforceIf(b); rr.append(b)
        m.Maximize(sum(rr))
    if extra:
        extra(m, p, k)
    s = cp_model.CpSolver(); s.parameters.max_time_in_seconds = t; s.parameters.num_workers = 4
    r = s.Solve(m)
    if r not in (2, 4):
        return s.StatusName(r), None
    return s.StatusName(r), {d: s.Value(p[d]) for d in free}


if __name__ == "__main__":
    reg = sys.argv[1] == "reg"
    for k in map(int, sys.argv[3:]):
        st, sol = run(k, float(sys.argv[2]), reg)
        print(k, st, flush=True)
        if sol:
            A = sorted((d, p, p + d) for d, p in sol.items() if p < 2 * k - 1)
            B = sorted((d, p, p + d) for d, p in sol.items() if p >= 2 * k - 1)
            print("  A:", A)
            print("  B:", B)
