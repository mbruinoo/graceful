# explore8.py -- problem Q with three-block hubs, a = floor(J/4); maximise regularity of p (in d, step 2) and of f (along consecutive hubs).
import sys
from ortools.sat.python import cp_model
from explore7 import hubs


def run(J, t, a=None):
    a = a if a is not None else J // 4
    H = hubs(J, a)
    hub_of = {H[d]: d for d in H}
    m = cp_model.CpModel()
    D = range(1, J + 1)
    p = {d: m.NewIntVar(0, min(2 * J - 1 - d, H[d] - 1), f"p{d}") for d in D}
    f = {d: m.NewIntVar(0, 3 * J - 1, f"f{d}") for d in D}
    m.AddAllDifferent([p[d] for d in D] + [m.NewConstant(H[d]) for d in D] + [f[d] for d in D])
    m.AddAllDifferent([p[d] for d in D] + [p[d] + d for d in D])
    lam = {}
    for d in D:
        x = m.NewIntVar(1, J, ""); m.AddAbsEquality(x, f[d] - H[d]); lam[d] = x
    m.AddAllDifferent(list(lam.values()))
    reg = []
    for d in range(1, J - 1):
        for c in (-1, 1):
            b = m.NewBoolVar(""); m.Add(p[d + 2] == p[d] + c).OnlyEnforceIf(b); reg.append(b)
    for h in sorted(hub_of):
        if h + 1 in hub_of:
            d1, d2 = hub_of[h], hub_of[h + 1]
            for c in (-1, 1):
                b = m.NewBoolVar(""); m.Add(f[d2] == f[d1] + c).OnlyEnforceIf(b); reg.append(b)
    m.Maximize(sum(reg))
    s = cp_model.CpSolver(); s.parameters.max_time_in_seconds = t; s.parameters.num_workers = 4
    r = s.Solve(m)
    if r not in (2, 4):
        print(J, s.StatusName(r)); return None
    print(J, a, s.StatusName(r), s.ObjectiveValue(), s.BestObjectiveBound())
    sol = {d: (s.Value(p[d]), H[d], s.Value(f[d])) for d in D}
    print("  p by d:", " ".join(f"{d}:{sol[d][0]}" for d in D))
    print("  f by hub:", " ".join(f"{h}:{sol[hub_of[h]][2]}" for h in sorted(hub_of)))
    return sol


if __name__ == "__main__":
    for J in map(int, sys.argv[2:]):
        run(J, float(sys.argv[1]))
