# explore4.py -- problem Q (all-top q=1 layered, lambda = id): maximise the number of 3-AP stems (h = p+d, f = p+2d).
import sys
from ortools.sat.python import cp_model


def run(J, t, lamid=True, obj="ap"):
    m = cp_model.CpModel()
    p = [None] + [m.NewIntVar(0, 2 * J - 2, f"p{d}") for d in range(1, J + 1)]
    h = [None] + [m.NewIntVar(J, 3 * J - 2, f"h{d}") for d in range(1, J + 1)]
    f = [None] + [m.NewIntVar(0, 3 * J - 1, f"f{d}") for d in range(1, J + 1)]
    D = range(1, J + 1)
    m.AddAllDifferent([p[d] for d in D] + [h[d] for d in D] + [f[d] for d in D])
    co = []
    for d in D:
        a = m.NewIntVar(0, 2 * J - 1, ""); m.Add(a == p[d] + d); co.append(a)
        b = m.NewIntVar(2 * J, 3 * J - 1, ""); m.Add(b == h[d] + d); co.append(b)
        m.Add(p[d] < h[d])
    m.AddAllDifferent([p[d] for d in D] + co)
    sm = []
    for d in D:
        a = m.NewIntVar(1, J, ""); m.AddAbsEquality(a, h[d] - f[d]); sm.append(a)
        if lamid:
            m.Add(a == d)
    m.AddAllDifferent(sm)
    ap = []
    for d in D:
        b = m.NewBoolVar(""); m.Add(h[d] == p[d] + d).OnlyEnforceIf(b); ap.append(b)
    m.Maximize(sum(ap))
    s = cp_model.CpSolver(); s.parameters.max_time_in_seconds = t; s.parameters.num_workers = 4
    r = s.Solve(m)
    if r not in (2, 4):
        print(J, s.StatusName(r)); return
    print(J, s.StatusName(r), s.ObjectiveValue(), s.BestObjectiveBound())
    for d in D:
        P, H, F = s.Value(p[d]), s.Value(h[d]), s.Value(f[d])
        print(f"  d={d:3d} p={P:3d} r={P+d:3d} h={H:3d} t={H+d:3d} f={F:3d} {'AP' if H==P+d else ''}")


for J in map(int, sys.argv[2:]):
    run(J, float(sys.argv[1]))
