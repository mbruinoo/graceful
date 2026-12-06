# split.py -- problem Q (all-top q=1 layered, b2 = d, delta = J+d) with the leaf pairing split:
#   T = [2J, 3J-1] paired internally by reflection (odd differences 1..J-1), the right ends R paired internally with
#   even differences 2..J.  Each pair has exactly one hub; hub labels d with h_d + d = T bijectively; p_d < h_d.
import sys
from ortools.sat.python import cp_model


def run(J, t, lowT=False):
    m = cp_model.CpModel()
    D = range(1, J + 1)
    p = {d: m.NewIntVar(0, 2 * J - 1 - d, "") for d in D}
    m.AddAllDifferent([p[d] for d in D] + [p[d] + d for d in D])
    h = {d: m.NewIntVar(0, 3 * J - 1, "") for d in D}
    f = {d: m.NewIntVar(0, 3 * J - 1, "") for d in D}
    m.AddAllDifferent([p[d] for d in D] + [h[d] for d in D] + [f[d] for d in D])
    for d in D:
        m.Add(h[d] + d >= 2 * J); m.Add(h[d] + d <= 3 * J - 1)
        m.Add(p[d] < h[d])
    m.AddAllDifferent([h[d] + d for d in D])
    # leaf pairs
    lam = []
    inT = {}
    for d in D:
        b = m.NewBoolVar(""); inT[d] = b
        m.Add(h[d] >= 2 * J).OnlyEnforceIf(b); m.Add(h[d] < 2 * J).OnlyEnforceIf(b.Not())
        # in T: leaf = reflection partner  (2J + J/2 - 1 - j  <->  2J + J/2 + j): f = 5J - 1 - h
        m.Add(f[d] == 5 * J - 1 - h[d]).OnlyEnforceIf(b)
        if lowT:
            m.Add(h[d] <= 2 * J + J // 2 - 1).OnlyEnforceIf(b)
        m.Add(f[d] < 2 * J).OnlyEnforceIf(b.Not())
        x = m.NewIntVar(1, J, ""); m.AddAbsEquality(x, f[d] - h[d]); lam.append(x)
        e = m.NewIntVar(0, J, ""); m.Add(x == 2 * e).OnlyEnforceIf(b.Not())
    m.AddAllDifferent(lam)
    s = cp_model.CpSolver(); s.parameters.max_time_in_seconds = t; s.parameters.num_workers = 4
    r = s.Solve(m)
    if r in (2, 4):
        return s.StatusName(r), sorted((d, s.Value(p[d]), s.Value(h[d]), s.Value(f[d])) for d in D)
    return s.StatusName(r), None


if __name__ == '__main__':
    low = sys.argv[1] == 'low'
    if low: sys.argv.pop(1)
    for J in map(int, sys.argv[2:]):
        print(J, *run(J, float(sys.argv[1]), low), flush=True)
