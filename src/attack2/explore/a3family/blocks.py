# blocks.py -- block-level template search for problem Q, J = 8k (+ r), three-block hub family a = 2k.
# Everything is built from "reflection blocks" whose parameters are affine in k:
#   Skolem block (x, g, L): pairs (x-1-j, x+g+j), j = 0..L-1, differences g+1+2j.
#   Leaf block up (x, g, L): hubs [x, x+L-1], leaf of hub x+L-1-j is x+L+g+j: differences g+1+2j.
#   Leaf block down (x, g, L): hubs [x, x+L-1], leaf of hub x+j is x-1-g-j: differences g+1+2j.
# Conditions (J = 8k): Skolem blocks tile [0, 2J-1] and their differences tile [1, J];
# hubs H (fixed) + leaves + Skolem left ends tile [0, 3J-1]; leaf-block hub intervals tile H; leaf differences tile [1, J].
import sys
from ortools.sat.python import cp_model
from explore7 import hubs


def hub_intervals(J, a):
    hs = sorted(hubs(J, a).values())
    iv = []
    for h in hs:
        if iv and iv[-1][1] == h - 1:
            iv[-1][1] = h
        else:
            iv.append([h, h])
    return iv


def build(ks, r, nS, nU, nD, R=8, LB=4):
    m = cp_model.CpModel()
    def aff(nm, lo=-R * 30, hi=R * 30, blo=-R, bhi=R):
        return (m.NewIntVar(lo, hi, nm + "A"), m.NewIntVar(blo, bhi, nm + "B"))
    S = [dict(x=aff(f"Sx{i}"), g=aff(f"Sg{i}"), L=aff(f"SL{i}", -10, 10, 0, LB)) for i in range(nS)]
    U = [dict(x=aff(f"Ux{i}"), g=aff(f"Ug{i}"), L=aff(f"UL{i}", -10, 10, 0, LB)) for i in range(nU)]
    Dn = [dict(x=aff(f"Dx{i}"), g=aff(f"Dg{i}"), L=aff(f"DL{i}", -10, 10, 0, LB)) for i in range(nD)]
    for k in ks:
        J = 8 * k + r
        a = J // 4
        HI = hub_intervals(J, a)
        BIG = 10 * J
        def ev(pr, lo=-BIG, hi=BIG):
            v = m.NewIntVar(lo, hi, ""); m.Add(v == pr[0] + pr[1] * k); return v
        top, hubiv, co, dS, dL = [], [], [], {0: [], 1: []}, {0: [], 1: []}
        # fixed hubs in top; complement of H for hub tiling
        for lo, hi in HI:
            top.append(m.NewFixedSizeIntervalVar(lo, hi - lo + 1, ""))
        prev = 0
        for lo, hi in HI + [[3 * J, 3 * J]]:
            if lo > prev:
                hubiv.append(m.NewFixedSizeIntervalVar(prev, lo - prev, ""))
            prev = hi + 1
        def diffs(g, L, store):
            # differences g+1, g+3, .., g+2L-1 ; class c = (g+1) mod 2 ; half index q = (g+1-c)/2
            c = m.NewBoolVar(""); q = m.NewIntVar(-BIG, BIG, "")
            m.Add(g + 1 == 2 * q + c)
            for cls in (0, 1):
                st = m.NewIntVar(-BIG, BIG, ""); en = m.NewIntVar(-BIG, BIG, "")
                m.Add(st == q).OnlyEnforceIf(c if cls else c.Not())
                m.Add(en == q + L).OnlyEnforceIf(c if cls else c.Not())
                lit = c if cls else c.Not()
                store[cls].append(m.NewOptionalIntervalVar(st, L, en, lit, ""))
            # range: all diffs in [1, J]
            m.Add(g + 1 >= 1)
            m.Add(g + 2 * L - 1 <= J)
        totS = []
        for b in S:
            x, g, L = ev(b["x"]), ev(b["g"]), ev(b["L"], 0, J)
            lo = m.NewIntVar(-BIG, BIG, ""); m.Add(lo == x - L)
            hi = m.NewIntVar(-BIG, BIG, ""); m.Add(hi == x + g)
            m.Add(lo >= 0); m.Add(x + g + L <= 2 * J)
            m.Add(g >= 0)
            co.append(m.NewIntervalVar(lo, L, x, ""))
            co.append(m.NewIntervalVar(hi, L, m.NewIntVar(-BIG, BIG, ""), ""))
            top.append(m.NewIntervalVar(lo, L, x, ""))
            diffs(g, L, dS); totS.append(L)
        totL = []
        for b, up in [(b, True) for b in U] + [(b, False) for b in Dn]:
            x, g, L = ev(b["x"]), ev(b["g"]), ev(b["L"], 0, J)
            m.Add(g >= 0)
            hubiv.append(m.NewIntervalVar(x, L, m.NewIntVar(-BIG, BIG, ""), ""))
            lo = m.NewIntVar(-BIG, BIG, "")
            if up:
                m.Add(lo == x + L + g)
            else:
                m.Add(lo == x - g - L)
            m.Add(lo >= 0); m.Add(lo + L <= 3 * J)
            top.append(m.NewIntervalVar(lo, L, m.NewIntVar(-BIG, BIG, ""), ""))
            diffs(g, L, dL); totL.append(L)
        m.Add(sum(totS) == J); m.Add(sum(totL) == J)
        m.AddNoOverlap(top); m.AddNoOverlap(hubiv); m.AddNoOverlap(co)
        for st in (dS, dL):
            # class 1: odd differences 2q+1, q in [0, ceil(J/2)-1]; class 0: even 2q, q in [1, floor(J/2)]
            for cls in (0, 1):
                m.AddNoOverlap(st[cls])
    return m, S, U, Dn


def show(s, S, U, Dn):
    for nm, L in (("S", S), ("U", U), ("D", Dn)):
        for i, b in enumerate(L):
            print(nm, i, {key: (s.Value(v[0]), s.Value(v[1])) for key, v in b.items()})


if __name__ == "__main__":
    t = float(sys.argv[1]); r = int(sys.argv[2]); nS, nU, nD = map(int, sys.argv[3].split(","))
    ks = list(map(int, sys.argv[4:]))
    m, S, U, Dn = build(ks, r, nS, nU, nD)
    s = cp_model.CpSolver(); s.parameters.max_time_in_seconds = t; s.parameters.num_workers = 4
    st = s.Solve(m)
    print(s.StatusName(st), flush=True)
    if st in (2, 4):
        show(s, S, U, Dn)
