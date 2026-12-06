# plan4.py -- J = 8k, hubs a = 2k.  Up pairs and H3 fixed by the sum-tight plan; H2-down + Skolem by CP-SAT.
#   H1 <-> U1 reflection (odds 1..4k-1); H2 top: 18k-4-2j <-> 18k+2j (diffs 4j+4), 18k-3-2j <-> 18k-1+2j (4j+2);
#   15k-1 <-> 20k-1 (5k); H3 down g = 4k (odds 4k+1..8k-1); 18k-2 <-> 10k-2 (8k).
import sys
from ortools.sat.python import cp_model
from explore7 import hubs


def fixed(k, with18=True, withH3=True):
    L = {}
    for j in range(2 * k):
        L[22 * k - 1 - j] = 22 * k + j
    for j in range(k):
        L[18 * k - 4 - 2 * j] = 18 * k + 2 * j
        L[18 * k - 3 - 2 * j] = 18 * k - 1 + 2 * j
    L[15 * k - 1] = 20 * k - 1
    if withH3:
        for j in range(2 * k):
            L[10 * k + j] = 6 * k - 1 - j
    if with18:
        L[18 * k - 2] = 10 * k - 2
    return L


def run(k, t, **kw):
    J = 8 * k
    H = hubs(J, 2 * k)
    FL = fixed(k, **kw)
    hubset = set(H.values())
    assert set(FL) <= hubset
    m = cp_model.CpModel(); D = range(1, J + 1)
    p = {d: m.NewIntVar(0, 2 * J - 1 - d, "") for d in D}
    f = {d: (m.NewConstant(FL[H[d]]) if H[d] in FL else m.NewIntVar(0, 3 * J - 1, "")) for d in D}
    m.AddAllDifferent([p[d] for d in D] + [m.NewConstant(H[d]) for d in D] + [f[d] for d in D])
    m.AddAllDifferent([p[d] for d in D] + [p[d] + d for d in D])
    lam = []
    for d in D:
        m.Add(p[d] < H[d])
        x = m.NewIntVar(1, J, ""); m.AddAbsEquality(x, f[d] - H[d]); lam.append(x)
    m.AddAllDifferent(lam)
    s = cp_model.CpSolver(); s.parameters.max_time_in_seconds = t; s.parameters.num_workers = 4
    r = s.Solve(m)
    if r in (2, 4):
        free = sorted((H[d], s.Value(f[d])) for d in D if H[d] not in FL)
        P = sorted(s.Value(p[d]) for d in D)
        return s.StatusName(r), free, P, {d: s.Value(p[d]) for d in D}
    return s.StatusName(r), None, None, None


if __name__ == "__main__":
    t = float(sys.argv[1])
    for k in map(int, sys.argv[2:]):
        st, free, P, pd = run(k, t)
        print(k, st, free, flush=True)
