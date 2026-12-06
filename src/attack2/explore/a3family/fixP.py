# fixP.py -- problem Q with the left-end set P prescribed; test feasibility.
import sys
from ortools.sat.python import cp_model


def Pset(J, kind):
    if kind == "A":   # [0, J/2-1] u [J-1, 3J/2-1] minus {5J/4-1}
        return set(range(0, J // 2)) | (set(range(J - 1, 3 * J // 2)) - {5 * J // 4 - 1})
    raise ValueError


def run(J, P, t, extra=None):
    m = cp_model.CpModel(); D = range(1, J + 1)
    Pl = sorted(P)
    assert len(Pl) == J
    p = {d: m.NewIntVarFromDomain(cp_model.Domain.FromValues([x for x in Pl if x + d <= 2 * J - 1]), "") for d in D}
    h = {d: m.NewIntVar(2 * J - d, 3 * J - 1 - d, "") for d in D}
    f = {d: m.NewIntVar(0, 3 * J - 1, "") for d in D}
    m.AddAllDifferent([p[d] for d in D] + [p[d] + d for d in D])
    m.AddAllDifferent([h[d] + d for d in D])
    m.AddAllDifferent([p[d] for d in D] + [h[d] for d in D] + [f[d] for d in D])
    lam = []
    for d in D:
        m.Add(p[d] < h[d])
        x = m.NewIntVar(1, J, ""); m.AddAbsEquality(x, f[d] - h[d]); lam.append(x)
    m.AddAllDifferent(lam)
    if extra:
        extra(m, p, h, f, J)
    s = cp_model.CpSolver(); s.parameters.max_time_in_seconds = t; s.parameters.num_workers = 4
    r = s.Solve(m)
    if r in (2, 4):
        return s.StatusName(r), [(d, s.Value(p[d]), s.Value(h[d]), s.Value(f[d])) for d in D]
    return s.StatusName(r), None


if __name__ == "__main__":
    kind = sys.argv[1]
    for J in map(int, sys.argv[3:]):
        st, sol = run(J, Pset(J, kind), float(sys.argv[2]))
        print(kind, J, st, sol, flush=True)
