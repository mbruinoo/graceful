# explore7.py -- problem Q with the three-block hub family (parameter a):
#   d in [1,a]: t = h+d covers the top cells of one parity class; d in [a+1, a+n]: the other class; rest: bottom of first class.
# Generic: build t_d by listing; works for J odd (J = 2n+1) and even (J = 2n).
import sys
from ortools.sat.python import cp_model


def hubs(J, a):
    lo, hi = 2 * J, 3 * J - 1
    clsA = [x for x in range(lo, hi + 1) if (x - hi) % 2 == 0]   # parity class of 3J-1
    clsB = [x for x in range(lo, hi + 1) if (x - hi) % 2 == 1]
    n = len(clsB)
    t = {}
    for d in range(1, a + 1):
        t[d] = clsA[len(clsA) - a + d - 1]
    for j, d in enumerate(range(a + 1, a + n + 1)):
        t[d] = clsB[j]
    for j, d in enumerate(range(a + n + 1, J + 1)):
        t[d] = clsA[j]
    assert sorted(t.values()) == list(range(lo, hi + 1))
    return {d: t[d] - d for d in t}


def run(J, a, t, obj=None):
    H = hubs(J, a)
    m = cp_model.CpModel()
    D = range(1, J + 1)
    if len(set(H.values())) < J or min(H.values()) < 0:
        return "BADH", None
    p = {d: m.NewIntVar(0, min(2 * J - 1 - d, H[d] - 1), f"p{d}") for d in D}
    f = {d: m.NewIntVar(0, 3 * J - 1, f"f{d}") for d in D}
    m.AddAllDifferent([p[d] for d in D] + [m.NewConstant(H[d]) for d in D] + [f[d] for d in D])
    m.AddAllDifferent([p[d] for d in D] + [p[d] + d for d in D])
    lam = {}
    for d in D:
        x = m.NewIntVar(1, J, ""); m.AddAbsEquality(x, f[d] - H[d]); lam[d] = x
    m.AddAllDifferent(list(lam.values()))
    if obj:
        obj(m, p, f, lam, H, J)
    s = cp_model.CpSolver(); s.parameters.max_time_in_seconds = t; s.parameters.num_workers = 4
    r = s.Solve(m)
    if r in (2, 4):
        return s.StatusName(r), [(d, s.Value(p[d]), H[d], s.Value(f[d])) for d in D]
    return s.StatusName(r), None


if __name__ == "__main__":
    t = float(sys.argv[1])
    for arg in sys.argv[2:]:
        J, a = map(int, arg.split(","))
        st, sol = run(J, a, t)
        print(J, a, st, flush=True)
