# tmplQ.py -- template search for problem Q (all-top q = 1, layered, b2 = d, delta = J + d) with the
# three-block hub family a = 2k (J = 8k + r).  Unknown: p_d (Skolem left ends) and the leaf f of every hub,
# each affine in k and in the position inside a block; one template must work for several k at once.
#   p-blocks: d = 2ck + e + 2j (c = 0..3, e = 1, 2, j = 0..k-1)  -> p = A + B k + C j
#   f-blocks: consecutive hubs in runs of length k (sorted hub order) -> f = A + B k + C i
# Optional extra singletons (r > 0) get p = A + B k, f = A + B k.
import sys
from ortools.sat.python import cp_model
from explore7 import hubs


def build(ks, r, CR=(-3, 3), AB=60, extra_hub_split=1):
    m = cp_model.CpModel()
    def coef(name):
        return (m.NewIntVar(-AB * 4, AB * 4, name + "A"), m.NewIntVar(-12, 12, name + "B"), m.NewIntVar(CR[0], CR[1], name + "C"))
    pb = {(c, e): coef(f"p{c}{e}") for c in range(4) for e in (1, 2)}
    ps = {i: coef(f"ps{i}") for i in range(r)}
    nfb = 8 * extra_hub_split
    fb = {i: coef(f"f{i}") for i in range(nfb)}
    fs = {i: coef(f"fs{i}") for i in range(r)}
    for k in ks:
        J = 8 * k + r
        a = 2 * k
        H = hubs(J, a)
        p = {}
        for c in range(4):
            for e in (1, 2):
                A, B, C = pb[(c, e)]
                for j in range(k):
                    d = 2 * c * k + e + 2 * j
                    p[d] = A + B * k + C * j
        for i in range(r):
            A, B, C = ps[i]
            p[8 * k + 1 + i] = A + B * k
        order = sorted(range(1, J + 1), key=lambda d: H[d])
        f = {}
        L = k // extra_hub_split if extra_hub_split > 1 else k
        for bi in range(nfb):
            A, B, C = fb[bi]
            for i in range(L):
                d = order[bi * L + i]
                f[d] = A + B * k + C * i
        rest = order[nfb * L:]
        assert len(rest) == r, (len(rest), r)
        for i, d in enumerate(rest):
            A, B, C = fs[i]
            f[d] = A + B * k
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
    return m, pb, ps, fb, fs


if __name__ == "__main__":
    t = float(sys.argv[1]); r = int(sys.argv[2]); ks = list(map(int, sys.argv[3:]))
    m, pb, ps, fb, fs = build(ks, r)
    s = cp_model.CpSolver(); s.parameters.max_time_in_seconds = t; s.parameters.num_workers = 4
    st = s.Solve(m)
    print(s.StatusName(st))
    if st in (2, 4):
        for name, dct in (("p", pb), ("ps", ps), ("f", fb), ("fs", fs)):
            for key, (A, B, C) in dct.items():
                print(name, key, s.Value(A), s.Value(B), s.Value(C))
