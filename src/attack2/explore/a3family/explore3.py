# explore3.py -- q=2 core with b2 = d (stem d = 1..J), bf = d + J, delta = J + d, uh = 2J + x_d - d.
# Mode 'rev': x_d = J - d (uh = 3J - 2d). Mode 'free': x free permutation (distinct uh).
# Remaining unknowns: u1 (Skolem layer [0,2J-1] if layered) and uf.
import sys
from ortools.sat.python import cp_model


def run(J, mode, t, lay=True, lamid=False):
    m = cp_model.CpModel()
    p = [m.NewIntVar(0, 3 * J - 1, "") for d in range(J + 1)]
    uf = [m.NewIntVar(0, 3 * J - 1, "") for d in range(J + 1)]
    if mode == "freelam":
        mode = "free"
    if mode == "rev":
        h = [None] + [3 * J - 2 * d for d in range(1, J + 1)]
    else:
        x = [None] + [m.NewIntVar(0, J - 1, "") for d in range(1, J + 1)]
        m.AddAllDifferent(x[1:])
        h = [None] + [m.NewIntVar(J, 3 * J - 2, "") for d in range(1, J + 1)]
        for d in range(1, J + 1):
            m.Add(h[d] == 2 * J + x[d] - d)
    m.AddAllDifferent(p[1:] + uf[1:] + h[1:])
    co = []
    sm = []
    for d in range(1, J + 1):
        m.Add(p[d] < h[d])
        if lay:
            m.Add(p[d] + d <= 2 * J - 1)
        co += [p[d], p[d] + d]
        a = m.NewIntVar(1, J, "")
        m.AddAbsEquality(a, h[d] - uf[d])
        if lamid:
            m.Add(a == d)
        sm.append(a)
    cov = []
    for e in co:
        c = m.NewIntVar(0, 2 * J - 1, "")
        m.Add(c == e)
        cov.append(c)
    m.AddAllDifferent(cov)
    m.AddAllDifferent(sm)
    s = cp_model.CpSolver()
    s.parameters.max_time_in_seconds = t
    s.parameters.num_workers = 4
    r = s.Solve(m)
    if r in (2, 4):
        hv = [None] + [hh if isinstance(hh, int) else s.Value(hh) for hh in h[1:]]
        return s.StatusName(r), [(d, s.Value(p[d]), hv[d], s.Value(uf[d])) for d in range(1, J + 1)]
    return s.StatusName(r), None


if __name__ == "__main__":
    mode = sys.argv[1]
    t = float(sys.argv[2])
    for J in map(int, sys.argv[3:]):
        print(mode, J, *run(J, mode, t, lamid=('lam' in sys.argv[0] or mode=='freelam')), flush=True)
