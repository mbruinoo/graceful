# plan2.py -- J = 8k: fix part of the leaf pairing by hand (reflections), let CP-SAT find the rest + Skolem.
import sys
MODE = 'all'
from ortools.sat.python import cp_model
from explore7 import hubs


def fixed_leaves(k):
    J = 8 * k
    L = {}
    for j in range(2 * k):                       # H1 <-> U1 reflection: odds 1..4k-1
        L[22 * k - 1 - j] = 22 * k + j
    if MODE == 'L1':
        return L
    for j in range(2 * k):                       # H3 down, g = 4k: odds 4k+1..8k-1
        L[10 * k + j] = 6 * k - 1 - j
    if MODE == 'L13':
        return L
    # H2 top, odd class (actual odd cells): halved hubs [8k-1, 9k-1] <-> [9k, 10k]
    for j in range(k + 1):
        yh, yf = 9 * k - 1 - j, 9 * k + j
        L[2 * yh - 1] = 2 * yf - 1
    # even class: halved hubs [8k-1, 9k-2] <-> [9k, 10k-1], gap 1
    for j in range(k):
        yh, yf = 9 * k - 2 - j, 9 * k + j
        L[2 * yh] = 2 * yf
    return L


def run(k, t, fix=True):
    J = 8 * k
    H = hubs(J, 2 * k)
    hubset = set(H.values())
    FL = fixed_leaves(k) if fix else {}
    assert all(h in hubset for h in FL), [h for h in FL if h not in hubset]
    m = cp_model.CpModel()
    D = range(1, J + 1)
    p = {d: m.NewIntVar(0, 2 * J - 1 - d, "") for d in D}
    f = {}
    for d in D:
        h = H[d]
        f[d] = m.NewConstant(FL[h]) if h in FL else m.NewIntVar(0, 3 * J - 1, "")
    m.AddAllDifferent([p[d] for d in D] + [m.NewConstant(H[d]) for d in D] + [f[d] for d in D])
    m.AddAllDifferent([p[d] for d in D] + [p[d] + d for d in D])
    lam = []
    for d in D:
        m.Add(p[d] < H[d])
        x = m.NewIntVar(1, J, ""); m.AddAbsEquality(x, f[d] - H[d]); lam.append(x)
    m.AddAllDifferent(lam)
    s = cp_model.CpSolver(); s.parameters.max_time_in_seconds = t; s.parameters.num_workers = 4
    r = s.Solve(m)
    out = None
    if r in (2, 4):
        out = {d: (s.Value(p[d]), H[d], s.Value(f[d])) for d in D}
    return s.StatusName(r), out


if __name__ == "__main__":
    if sys.argv[1] == "L13":
        MODE = "L13"; sys.argv.pop(1)
    for k in map(int, sys.argv[2:]):
        st, out = run(k, float(sys.argv[1]))
        print(k, st, flush=True)
        if out:
            J = 8 * k
            print("  free leaves:", sorted((h, f) for d, (p, h, f) in out.items() if h not in fixed_leaves(k)))
            print("  P:", sorted(v[0] for v in out.values()))
