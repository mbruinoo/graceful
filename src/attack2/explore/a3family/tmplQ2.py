# tmplQ2.py -- like tmplQ.py, but every block of length k has its first and last member as free singletons
# (value A + B k), the middle members affine (A + B k + C j).  f-blocks: 'run' (k consecutive hubs) or
# 'par' (runs of 2k consecutive hubs split by parity).  J = 8k (r = 0).
import sys
from ortools.sat.python import cp_model
from explore7 import hubs


def build(ks, fmode, AB=400):
    m = cp_model.CpModel()
    def coef(name):
        return dict(A=m.NewIntVar(-AB, AB, name + "A"), B=m.NewIntVar(-24, 24, name + "B"), C=m.NewIntVar(-3, 3, name + "C"),
                    hA=m.NewIntVar(-AB, AB, ""), hB=m.NewIntVar(-24, 24, ""), tA=m.NewIntVar(-AB, AB, ""), tB=m.NewIntVar(-24, 24, ""))
    def val(cf, j, k):
        if j == 0:
            return cf["hA"] + cf["hB"] * k
        if j == k - 1:
            return cf["tA"] + cf["tB"] * k
        return cf["A"] + cf["B"] * k + cf["C"] * j
    pb = {(c, e): coef(f"p{c}{e}") for c in range(4) for e in (1, 2)}
    fb = {i: coef(f"f{i}") for i in range(8)}
    for k in ks:
        J = 8 * k
        H = hubs(J, 2 * k)
        p = {}
        for (c, e), cf in pb.items():
            for j in range(k):
                p[2 * c * k + e + 2 * j] = val(cf, j, k)
        order = sorted(range(1, J + 1), key=lambda d: H[d])
        if fmode == "run":
            groups = [order[i * k:(i + 1) * k] for i in range(8)]
        else:
            groups = []
            for g in range(4):
                run = order[g * 2 * k:(g + 1) * 2 * k]
                groups += [run[0::2], run[1::2]]
        f = {}
        for bi, g in enumerate(groups):
            for i, d in enumerate(g):
                f[d] = val(fb[bi], i, k)
        D = range(1, J + 1)
        def iv(e, lo, hi):
            v = m.NewIntVar(lo, hi, ""); m.Add(v == e); return v
        P = {d: iv(p[d], 0, 2 * J - 1 - d) for d in D}
        F = {d: iv(f[d], 0, 3 * J - 1) for d in D}
        m.AddAllDifferent([P[d] for d in D] + [m.NewConstant(H[d]) for d in D] + [F[d] for d in D])
        m.AddAllDifferent([P[d] for d in D] + [iv(p[d] + d, 0, 2 * J - 1) for d in D])
        lam = []
        for d in D:
            m.Add(P[d] < H[d])
            x = m.NewIntVar(1, J, ""); m.AddAbsEquality(x, F[d] - H[d]); lam.append(x)
        m.AddAllDifferent(lam)
    return m, pb, fb


if __name__ == "__main__":
    t = float(sys.argv[1]); fmode = sys.argv[2]; ks = list(map(int, sys.argv[3:]))
    m, pb, fb = build(ks, fmode)
    s = cp_model.CpSolver(); s.parameters.max_time_in_seconds = t; s.parameters.num_workers = 4
    st = s.Solve(m)
    print(s.StatusName(st), flush=True)
    if st in (2, 4):
        for name, dct in (("p", pb), ("f", fb)):
            for key, cf in dct.items():
                print(name, key, {x: s.Value(v) for x, v in cf.items()})
