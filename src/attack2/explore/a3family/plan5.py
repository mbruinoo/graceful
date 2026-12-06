# plan5.py -- J = 8k (k even).  Fixed: hubs (a = 2k), up leaves and H3 leaves (plan4), 18k-2 -> 10k-2,
# Skolem pieces S1' = (14k-2-j, 14k+1+j) j < 2k-1 and S2 = (4k-2-j, 4k+j) j < 2k.
# Free: H2-down leaves and the rest of the Skolem sequence.  Prints the free part.
import sys
from ortools.sat.python import cp_model
from explore7 import hubs
from plan4 import fixed


def skfixed(k):
    S = {}
    for j in range(2 * k - 1):
        S[2 * j + 3] = 14 * k - 2 - j
    for j in range(2 * k):
        S[2 * j + 2] = 4 * k - 2 - j
    return S


def run(k, t, useS=True, obj=False):
    J = 8 * k
    H = hubs(J, 2 * k)
    FL = fixed(k)
    SK = skfixed(k) if useS else {}
    m = cp_model.CpModel(); D = range(1, J + 1)
    p = {d: (m.NewConstant(SK[d]) if d in SK else m.NewIntVar(0, 2 * J - 1 - d, "")) for d in D}
    f = {d: (m.NewConstant(FL[H[d]]) if H[d] in FL else m.NewIntVar(0, 3 * J - 1, "")) for d in D}
    m.AddAllDifferent([p[d] for d in D] + [m.NewConstant(H[d]) for d in D] + [f[d] for d in D])
    m.AddAllDifferent([p[d] for d in D] + [p[d] + d for d in D])
    lam = []
    for d in D:
        m.Add(p[d] < H[d])
        x = m.NewIntVar(1, J, ""); m.AddAbsEquality(x, f[d] - H[d]); lam.append(x)
    m.AddAllDifferent(lam)
    if obj:
        obj(m, p, f, H, k)
    s = cp_model.CpSolver(); s.parameters.max_time_in_seconds = t; s.parameters.num_workers = 4
    r = s.Solve(m)
    if r in (2, 4):
        free = sorted((H[d], s.Value(f[d]), H[d] - s.Value(f[d])) for d in D if H[d] not in FL)
        sk = sorted((d, s.Value(p[d]), s.Value(p[d]) + d) for d in D if d not in SK)
        return s.StatusName(r), free, sk
    return s.StatusName(r), None, None


if __name__ == "__main__":
    t = float(sys.argv[1])
    for k in map(int, sys.argv[2:]):
        st, free, sk = run(k, t)
        print(k, st)
        if free:
            print("  H2down (h, f, h-f):", free)
            print("  Skolem rest (d, p, p+d):", sk)
