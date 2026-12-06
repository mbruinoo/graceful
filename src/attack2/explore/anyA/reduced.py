# reduced.py -- the "hub + core leaves" problem left over by full co-length layers.
# Even A = 2a, J odd, path: c_{2i+1} = (i+1)J-1-j (top), c_{2i} = (i-1)J+1+2j (bottom).
# Then (T),(K),(O),(P) hold automatically (delta = (q+1)J - j) when all core leaves are on the hub's
# (bottom) side; left: leaves L = [1,(a+q)J] minus path bottoms, q per hub, lengths exactly [1,qJ].
import sys
from ortools.sat.python import cp_model


def path(J, A):
    out = []
    for j in range(J):
        c = []
        for k in range(1, A + 1):
            if k % 2:
                i = (k - 1) // 2
                c.append((i + 1) * J - 1 - j)
            else:
                i = k // 2
                c.append((i - 1) * J + 1 + 2 * j)
        out.append(c)
    return out


def leafset(J, A, q, paths=None):
    a = A // 2
    paths = paths or path(J, A)
    P = {c[k] for c in paths for k in range(1, A, 2)}
    B = (a + q) * J
    return [x for x in range(1, B + 1) if x not in P]


def solve_pairing(hubs, L, q, s, tmax=60.0, workers=4, extra=None):
    """Assign q leaves of L to each hub with |h-f| exactly [1,s]. Returns list of leaf lists or None/'?'."""
    m = cp_model.CpModel()
    x = {}
    for j, h in enumerate(hubs):
        for f in L:
            if 1 <= abs(h - f) <= s:
                x[j, f] = m.NewBoolVar("")
    for j in range(len(hubs)):
        m.Add(sum(v for (jj, f), v in x.items() if jj == j) == q)
    for f in L:
        m.Add(sum(v for (jj, ff), v in x.items() if ff == f) == 1)
    bylen = {}
    for (j, f), v in x.items():
        bylen.setdefault(abs(hubs[j] - f), []).append(v)
    for l in range(1, s + 1):
        m.Add(sum(bylen.get(l, [])) == 1)
    if extra:
        extra(m, x)
    sv = cp_model.CpSolver()
    sv.parameters.max_time_in_seconds = tmax
    sv.parameters.num_workers = workers
    r = sv.Solve(m)
    if r in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        return [[f for f in L if (j, f) in x and sv.Value(x[j, f])] for j in range(len(hubs))]
    return None if r == cp_model.INFEASIBLE else "?"


if __name__ == "__main__":
    A, q = int(sys.argv[1]), int(sys.argv[2])
    for J in map(int, sys.argv[3:]):
        ps = path(J, A)
        hubs = [c[-1] for c in ps]
        L = leafset(J, A, q, ps)
        r = solve_pairing(hubs, L, q, q * J, tmax=60)
        print(A, q, J, "leaves", len(L), "->", "INFEASIBLE" if r is None else ("timeout" if r == "?" else r), flush=True)
