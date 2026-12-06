# explore6.py -- problem Q (all-top q=1 layered, b2 = d, delta = J + d), lambda free;
# maximise number of d with h_{d+1} = h_d + 1 (hub blocks of the form h = A + d).
import sys
from ortools.sat.python import cp_model


def run(J, t, step=1):
    m = cp_model.CpModel()
    D = range(1, J + 1)
    p = {d: m.NewIntVar(0, 2 * J - 1 - d, f"p{d}") for d in D}
    h = {d: m.NewIntVar(2 * J - d, 3 * J - 1 - d, f"h{d}") for d in D}
    f = {d: m.NewIntVar(0, 3 * J - 1, f"f{d}") for d in D}
    m.AddAllDifferent([p[d] for d in D] + [h[d] for d in D] + [f[d] for d in D])
    m.AddAllDifferent([p[d] for d in D] + [p[d] + d for d in D] + [h[d] + d for d in D])
    lam = []
    for d in D:
        m.Add(p[d] < h[d])
        x = m.NewIntVar(1, J, ""); m.AddAbsEquality(x, f[d] - h[d]); lam.append(x)
    m.AddAllDifferent(lam)
    reg = []
    for d in range(1, J):
        b = m.NewBoolVar(""); m.Add(h[d + 1] == h[d] + step).OnlyEnforceIf(b); reg.append(b)
    m.Maximize(sum(reg))
    s = cp_model.CpSolver(); s.parameters.max_time_in_seconds = t; s.parameters.num_workers = 4
    r = s.Solve(m)
    if r not in (2, 4):
        print(J, s.StatusName(r)); return
    print(J, s.StatusName(r), s.ObjectiveValue(), s.BestObjectiveBound())
    for d in D:
        P, Hh, F = s.Value(p[d]), s.Value(h[d]), s.Value(f[d])
        print(f"  d={d:3d} p={P:3d} r={P+d:3d} h={Hh:3d} t={Hh+d:3d} f={F:3d} lam={F-Hh:+d}")


for J in map(int, sys.argv[2:]):
    run(J, float(sys.argv[1]))
