# explore5.py -- J odd: hubs H = [(3J-1)/2, (5J-3)/2] (h_d = J-1+d for d > J/2, 2J-1+d for d < J/2).
# Remaining: Skolem pairs (p_d, p_d+d) on [0,2J-1] and leaves f with {p}u{f} = [0,3J-1] \ H, |h - f| = [1,J] (any bijection H->F).
import sys
from ortools.sat.python import cp_model


def run(J, t):
    a = (3 * J - 1) // 2
    H = list(range(a, a + J))
    m = cp_model.CpModel()
    D = range(1, J + 1)
    p = {d: m.NewIntVar(0, 2 * J - 1 - d, "") for d in D}
    f = {h: m.NewIntVar(0, 3 * J - 1, "") for h in H}
    m.AddAllDifferent([p[d] for d in D] + [p[d] + d for d in D])
    m.AddAllDifferent([p[d] for d in D] + [f[h] for h in H] + [m.NewConstant(h) for h in H])
    lam = []
    for h in H:
        x = m.NewIntVar(1, J, ""); m.AddAbsEquality(x, f[h] - h); lam.append(x)
    m.AddAllDifferent(lam)
    s = cp_model.CpSolver(); s.parameters.max_time_in_seconds = t; s.parameters.num_workers = 4
    r = s.Solve(m)
    if r in (2, 4):
        return s.StatusName(r), [s.Value(p[d]) for d in D], [(h, s.Value(f[h])) for h in H]
    return s.StatusName(r), None, None


for J in map(int, sys.argv[2:]):
    print(J, *run(J, float(sys.argv[1])), flush=True)
