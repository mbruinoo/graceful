# skrest.py -- Skolem sequence of order J = 8k with prescribed left-end set P (design.Pset) and S1' fixed;
# maximise nesting regularity (p_{d+2} = p_d - 1, or +1).
import sys
from ortools.sat.python import cp_model
from design import Pset, skolem_fixed, hub


def run(k, t, extra=None):
    J = 8 * k
    P = Pset(k)
    SK = skolem_fixed(k)
    H = hub(k)
    m = cp_model.CpModel(); D = range(1, J + 1)
    p = {}
    for d in D:
        if d in SK:
            p[d] = m.NewConstant(SK[d])
        else:
            dom = [x for x in P if x + d <= 2 * J - 1 and x < H[d]]
            p[d] = m.NewIntVarFromDomain(cp_model.Domain.FromValues(dom), "")
    m.AddAllDifferent([p[d] for d in D] + [p[d] + d for d in D])
    reg = []
    free = [d for d in D if d not in SK]
    for d in free:
        if d + 2 in free:
            for c in (-1, 1):
                b = m.NewBoolVar(""); m.Add(p[d + 2] == p[d] + c).OnlyEnforceIf(b); reg.append(b)
    if extra:
        extra(m, p, k)
    m.Maximize(sum(reg))
    s = cp_model.CpSolver(); s.parameters.max_time_in_seconds = t; s.parameters.num_workers = 4
    r = s.Solve(m)
    if r not in (2, 4):
        print(k, s.StatusName(r)); return None
    print(k, s.StatusName(r), s.ObjectiveValue(), s.BestObjectiveBound())
    sol = {d: s.Value(p[d]) for d in D}
    for par in (1, 0):
        print("  ", "odd" if par else "even", [(d, sol[d], sol[d] + d) for d in free if d % 2 == par])
    return sol


if __name__ == "__main__":
    for k in map(int, sys.argv[2:]):
        run(k, float(sys.argv[1]))
