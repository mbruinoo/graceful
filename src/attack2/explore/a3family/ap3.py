# ap3.py -- problem Q with leaves f_d = p_d + 2d (same stem) [mode same] or F = {p_d + 2d} as a set [mode set].
import sys
from ortools.sat.python import cp_model


def run(J, t, mode):
    m = cp_model.CpModel(); D = range(1, J + 1)
    p = {d: m.NewIntVar(0, 2 * J - 1 - d, "") for d in D}
    h = {d: m.NewIntVar(2 * J - d, 3 * J - 1 - d, "") for d in D}
    f = {d: m.NewIntVar(0, 3 * J - 1, "") for d in D}
    m.AddAllDifferent([p[d] for d in D] + [p[d] + d for d in D])
    m.AddAllDifferent([h[d] + d for d in D])
    m.AddAllDifferent([p[d] for d in D] + [h[d] for d in D] + [f[d] for d in D])
    lam = []
    for d in D:
        m.Add(p[d] < h[d])
        x = m.NewIntVar(1, J, ""); m.AddAbsEquality(x, f[d] - h[d]); lam.append(x)
        if mode == "same":
            m.Add(f[d] == p[d] + 2 * d)
    m.AddAllDifferent(lam)
    if mode == "set":
        # F equals {p_d + 2d}: each p_d + 2d is some f
        for d in D:
            v = m.NewIntVar(0, 3 * J - 1, ""); m.Add(v == p[d] + 2 * d)
            bs = []
            for e in D:
                b = m.NewBoolVar(""); m.Add(f[e] == v).OnlyEnforceIf(b); bs.append(b)
            m.AddExactlyOne(bs)
    s = cp_model.CpSolver(); s.parameters.max_time_in_seconds = t; s.parameters.num_workers = 4
    r = s.Solve(m)
    if r in (2, 4):
        return s.StatusName(r), [(d, s.Value(p[d]), s.Value(h[d]), s.Value(f[d])) for d in D]
    return s.StatusName(r), None


mode = sys.argv[1]
for J in map(int, sys.argv[3:]):
    print(mode, J, *run(J, float(sys.argv[2]), mode), flush=True)
