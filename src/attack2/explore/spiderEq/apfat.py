#!/usr/bin/env python3
"""AP fat deals (CP-SAT).

Group g has k_g = 2t+1 legs.  At level j its numbers are the progression
N_j + d_j*[-t, t] and its labels P_j + e_j*[-t, t] (steps d, e in STEPS).
Centres: P_1 = N_1 (d_1 = e_1), P_j = P_{j-1} +- N_j.
Allowed step triples (e_{j-1}, d_j, e_j) for k >= 3: c = a + b, c = |a - b|, or a = b = c
(then the leg-by-leg maps exist; see apdeal.py).  Number progressions of consecutive levels
of a group must be ordered: max(level j) < min(level j-1).
All number progressions tile [1, KL]; all label progressions tile [1, KL].

Usage: apfat.py L k1 k2 ... [--time T] [--steps 1,2]
"""
import sys
from ortools.sat.python import cp_model


def allowed(a, b, c, k=3):
    # (a, a, a) needs the delta map of Theorem 13, which exists only for odd k
    return c == a + b or c == abs(a - b) or (a == b == c and k % 2 == 1)


def apsolve(L, widths, steps=(1, 2), tl=30.0, workers=4, extra=None, show=False, res=0):
    G = len(widths)
    K = sum(widths)
    m = K * L + res
    md = cp_model.CpModel()
    cover_n = [[] for _ in range(m + 1)]
    cover_p = [[] for _ in range(m + 1)]
    Nc, Pc, Dn, Ep = {}, {}, {}, {}
    lo, hi = {}, {}
    for g, k in enumerate(widths):
        t = (k - 1) // 2
        for j in range(1, L + 1):
            for kind, cover in (("n", cover_n), ("p", cover_p)):
                opts = []
                cen = []
                stp = []
                mn = []
                mx = []
                for d in (steps if k > 1 else (1,)):
                    for s in range(res + 1, m - d * (k - 1) + 1):
                        b = md.NewBoolVar("")
                        opts.append(b)
                        cen.append((2 * s + d * (k - 1), b))   # doubled centre
                        stp.append((d, b))
                        mn.append((s, b))
                        mx.append((s + d * (k - 1), b))
                        for i in range(k):
                            cover[s + d * i].append(b)
                md.AddExactlyOne(opts)
                c = sum(v * b for v, b in cen)
                st = {}
                for d in (steps if k > 1 else (1,)):
                    sb = md.NewBoolVar("")
                    md.Add(sb == sum(b for dd, b in stp if dd == d))
                    st[d] = sb
                if kind == "n":
                    Nc[g, j] = c; Dn[g, j] = st
                    lo[g, j] = sum(v * b for v, b in mn); hi[g, j] = sum(v * b for v, b in mx)
                else:
                    Pc[g, j] = c; Ep[g, j] = st
    for x in range(res + 1, m + 1):
        md.AddExactlyOne(cover_n[x])
        md.AddExactlyOne(cover_p[x])
    ups = {}
    for g, k in enumerate(widths):
        S = steps if k > 1 else (1,)
        for j in range(1, L + 1):
            if j == 1:
                md.Add(Pc[g, 1] == Nc[g, 1])
                for d in S:
                    md.Add(Dn[g, 1][d] == Ep[g, 1][d])
                continue
            md.Add(hi[g, j] < lo[g, j - 1])
            b = md.NewBoolVar("")
            ups[g, j] = b
            md.Add(Pc[g, j] == Pc[g, j - 1] + Nc[g, j]).OnlyEnforceIf(b)
            md.Add(Pc[g, j] == Pc[g, j - 1] - Nc[g, j]).OnlyEnforceIf(b.Not())
            if k > 1:
                for a in S:
                    for bb in S:
                        for c in S:
                            if not allowed(a, bb, c, k):
                                md.AddBoolOr([Ep[g, j - 1][a].Not(), Dn[g, j][bb].Not(), Ep[g, j][c].Not()])
    for g in range(G - 1):
        if widths[g] == widths[g + 1]:
            md.Add(Nc[g, 1] < Nc[g + 1, 1])
    if extra:
        extra(md, Nc, Pc, Dn, Ep, ups)
    sv = cp_model.CpSolver()
    sv.parameters.max_time_in_seconds = tl
    sv.parameters.num_workers = workers
    r = sv.Solve(md)
    if r in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        sol = []
        for g, k in enumerate(widths):
            S = steps if k > 1 else (1,)
            leg = []
            for j in range(1, L + 1):
                d = [x for x in S if sv.Value(Dn[g, j][x])][0]
                e = [x for x in S if sv.Value(Ep[g, j][x])][0]
                leg.append((sv.Value(Nc[g, j]) / 2, d, sv.Value(Pc[g, j]) / 2, e))
            sol.append(leg)
        return "SAT", sol
    return ("UNSAT" if r == cp_model.INFEASIBLE else "UNKNOWN"), None


def fmt(widths, sol):
    out = []
    for k, leg in zip(widths, sol):
        out.append("  k=%-3d N " % k + " ".join("%g/%d" % (a, d) for a, d, _, _ in leg)
                   + "   P " + " ".join("%g/%d" % (p, e) for _, _, p, e in leg))
    return "\n".join(out)


if __name__ == "__main__":
    argv = sys.argv[1:]
    tl = 30.0
    steps = (1, 2)
    if "--time" in argv:
        i = argv.index("--time"); tl = float(argv[i + 1]); del argv[i:i + 2]
    force = None
    res = 0
    if "--res" in argv:
        i = argv.index("--res"); res = int(argv[i + 1]); del argv[i:i + 2]
    if "--force" in argv:
        i = argv.index("--force"); force = argv[i + 1]; del argv[i:i + 2]
    if "--steps" in argv:
        i = argv.index("--steps"); steps = tuple(int(x) for x in argv[i + 1].split(",")); del argv[i:i + 2]
    L = int(argv[0]); widths = [int(a) for a in argv[1:]]
    ex = None
    if force == "n2":   # numbers step 2 from level 2 on, labels step 1
        def ex(md, Nc, Pc, Dn, Ep, ups):
            for g, k in enumerate(widths):
                if k == 1: continue
                for j in range(1, L + 1):
                    md.Add(Ep[g, j][1] == 1)
                    md.Add(Dn[g, j][2 if j > 1 else 1] == 1)
    st, sol = apsolve(L, widths, steps, tl, extra=ex, res=res)
    print("L", L, "widths", widths, "K", sum(widths), "res", res, st, flush=True)
    if sol:
        print(fmt(widths, sol), flush=True)
        from fractions import Fraction as Fr
        from apdeal import expand, check
        legs = expand([(k, [(Fr(a).limit_denominator(2), d, Fr(p).limit_denominator(2), e) for a, d, p, e in leg])
                       for k, leg in zip(widths, sol)])
        if res:
            print("  (reserved block not filled; checking the fat part only)")
            # fill the reserved block with a dummy: check numbers/labels outside it
            nums = sorted(w for l in legs for w, _ in l); labs = sorted(x for l in legs for _, x in l)
            ok = nums == list(range(res + 1, res + len(nums) + 1)) == labs
            print("  expanded check:", "ok" if ok else "BAD")
        else:
            print("  expanded check:", check(legs) or "valid deal")
