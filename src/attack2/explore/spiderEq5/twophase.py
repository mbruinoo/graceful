#!/usr/bin/env python3
"""Two-phase exact search for a large-width realisation of a continuum fat deal.

Phase 1 (CP-SAT, linear): choose width offsets c_g, shared-slot residues and a multiset of p
continuum walks for the thin legs (walks over slot boundaries, alpha level only) so that the beta
equations of all fat groups hold.  Phase 2 (DFS): order the thin cells inside each gap so that every
thin leg also satisfies its beta walk and decreases.  Phase-1 solutions are cut off one by one.
Output: a solution dict usable by beta2.realise (checked from the definition for many a).
Usage: twophase.py CONTFILE p [cmax] [time] [maxsols]
"""
import sys, json, itertools
from fractions import Fraction as F
from ortools.sat.python import cp_model
from disc import slots_of, expand, check
from beta2 import realise, report


def walks(cont, L, M):
    gN = sorted(set([s[0] for s in slots_of(cont, 'N')] + [M]))
    gP = set([s[0] for s in slots_of(cont, 'P')] + [M])
    W = []

    def rec(xs, ys, sg):
        if len(xs) == L:
            W.append((tuple(xs), tuple(ys), tuple(sg)))
            return
        for x in gN:
            if xs and x > xs[-1]:
                continue
            if not xs:
                if x in gP and x > 0:
                    rec([x], [x], [1])
                continue
            for s in (1, -1):
                y = ys[-1] + s * x
                if y in gP and (s == 1 or x > 0):
                    rec(xs + [x], ys + [y], sg + [s])
    rec([], [], [])
    return W


def phase1(cont, ws, L, p, cmax, tl, cuts, workers=2, force=None, csum=None):
    G = len(cont)
    M = L * sum(ws)
    W = walks(cont, L, M)
    md = cp_model.CpModel()
    c = [md.NewIntVar(0, cmax, "") for g in range(G)]
    md.AddMinEquality(md.NewConstant(0), c)
    if csum is not None:
        md.Add(sum(c) == csum)
    mw = [md.NewIntVar(0, p, "") for w in W]
    md.Add(sum(mw) == p)
    if force:
        for i, k in force.items():
            md.Add(mw[i] == k)
    info = {}
    al, be = {}, {}
    for line, idx in (("N", 0), ("P", 1)):
        sl = slots_of(cont, line)
        gx = [lo for lo, d, its in sl] + [M]
        cnt = {x: sum(m * w[idx].count(x) for m, w in zip(mw, W)) for x in gx}
        Cs, T = 0, 0
        base = {}
        for i, x in enumerate(gx):
            base[x] = (Cs, T)                     # c-sum and thin cells before gap x
            T = T + cnt[x]
            if i < len(sl):
                lo, d, its = sl[i]
                bs = 1 + Cs + T
                if d == 1:
                    (g, j), = its
                    al[line, g, j] = 2 * lo + ws[g]; be[line, g, j] = 2 * bs + c[g] - 1
                else:
                    (g1, j1), (g2, j2) = its
                    f = md.NewBoolVar("")
                    md.Add(c[g1] >= c[g2]).OnlyEnforceIf(f)
                    md.Add(c[g1] <= c[g2]).OnlyEnforceIf(f.Not())
                    md.Add(c[g1] - c[g2] <= 1); md.Add(c[g2] - c[g1] <= 1)
                    for (g, j), r in (((g1, j1), 1 - f), ((g2, j2), f)):
                        al[line, g, j] = 2 * lo + 2 * ws[g]; be[line, g, j] = 2 * bs + 2 * r + 2 * c[g] - 2
                Cs = Cs + sum(c[g] for g, j in its)
        info[line] = (gx, cnt, base)
    for g in range(G):
        for j in range(1, L + 1):
            if j == 1:
                md.Add(be["P", g, 1] == be["N", g, 1]); continue
            A0, A1, A2 = al["P", g, j - 1], al["N", g, j], al["P", g, j]
            s = 1 if A2 == A0 + A1 else -1
            assert A2 == A0 + s * A1
            md.Add(be["P", g, j] == be["P", g, j - 1] + s * be["N", g, j])
    for cut in cuts:
        md.Add(sum(mw[i] for i in cut) <= len(cut) - 1) if False else None
        # forbid this exact multiset
        bs = []
        for i, k in cut.items():
            b = md.NewBoolVar("")
            md.Add(mw[i] == k).OnlyEnforceIf(b)
            md.Add(mw[i] != k).OnlyEnforceIf(b.Not())
            bs.append(b.Not())
        md.AddBoolOr(bs)
    sv = cp_model.CpSolver()
    sv.parameters.max_time_in_seconds = tl
    sv.parameters.num_workers = workers
    r = sv.Solve(md)
    if r not in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        return sv.StatusName(r), None
    chosen = {i: sv.Value(m) for i, m in enumerate(mw) if sv.Value(m)}
    cv = [sv.Value(x) for x in c]
    vals = {}
    for k in al:
        vals[k] = (al[k], sv.Value(be[k]))
    out = dict(c=cv, chosen=chosen, W=[W[i] for i in chosen], vals=vals)
    # beta bases of gaps
    for line in "NP":
        gx, cnt, base = info[line]
        out["base" + line] = {x: 1 + sv.Value(base[x][0]) + sv.Value(base[x][1]) for x in gx}
        out["cnt" + line] = {x: sv.Value(cnt[x]) for x in gx}
    return "SAT", out


def phase2(sol, L):
    """assign ranks inside gaps so that thin legs walk correctly in beta."""
    legs = []
    for i, k in sol["chosen"].items():
        pass
    W = []
    for w, (i, k) in zip(sol["W"], sol["chosen"].items()):
        W += [w] * k
    p = len(W)
    cntN, cntP = sol["cntN"], sol["cntP"]
    baseN, baseP = sol["baseN"], sol["baseP"]
    usedN = {x: set() for x in cntN}
    usedP = {x: set() for x in cntP}
    res = []

    def leg(t):
        if t == p:
            return True
        xs, ys, sg = W[t]
        # choose ranks level by level
        def lev(j, prevP, prevN, acc):
            if j == L:
                res.append(acc)
                if leg(t + 1):
                    return True
                res.pop()
                return False
            x, y = xs[j], ys[j]
            for rn in range(cntN[x]):
                if rn in usedN[x]:
                    continue
                if j > 0 and x == xs[j - 1] and rn >= prevN:
                    continue
                bN = baseN[x] + rn
                if j == 0:
                    bP = bN
                else:
                    bP = prevP + sg[j] * bN if x > 0 else None
                cands = [bP] if bP is not None else [prevP + bN, prevP - bN]
                for bP in cands:
                    rp = bP - baseP[y]
                    if not (0 <= rp < cntP[y]) or rp in usedP[y]:
                        continue
                    usedN[x].add(rn); usedP[y].add(rp)
                    if lev(j + 1, bP, rn, acc + [(x, rn, y, rp)]):
                        return True
                    usedN[x].discard(rn); usedP[y].discard(rp)
            return False
        return lev(0, None, None, [])
    if leg(0):
        return res
    return None


def to_sol(cont, ws, L, s1, ranks):
    G = len(cont)
    vals = {str(k): v for k, v in s1["vals"].items()}
    steps = {}
    for line, idx in (("N", 2), ("P", 5)):
        for g, lev in enumerate(cont):
            for j, x in enumerate(lev, 1):
                steps[str((line, g, j))] = x[idx]
    for t, legr in enumerate(ranks):
        g = G + t
        for j, (x, rn, y, rp) in enumerate(legr, 1):
            vals[str(("N", g, j))] = (2 * x, 2 * (s1["baseN"][x] + rn))
            vals[str(("P", g, j))] = (2 * y, 2 * (s1["baseP"][y] + rp))
            steps[str(("N", g, j))] = 1; steps[str(("P", g, j))] = 1
    return dict(c=s1["c"] + [0] * len(ranks), ws=ws + [0] * len(ranks), L=L, p=len(ranks), G=G,
                vals=vals, steps=steps)


if __name__ == "__main__":
    cont = json.loads(open(sys.argv[1]).readline())
    p = int(sys.argv[2])
    cmax = int(sys.argv[3]) if len(sys.argv) > 3 else 1
    tl = float(sys.argv[4]) if len(sys.argv) > 4 else 60
    maxs = int(sys.argv[5]) if len(sys.argv) > 5 else 200
    L = len(cont[0]); ws = [1] * len(cont)
    cuts = []
    for it in range(maxs):
        st, s1 = phase1(cont, ws, L, p, cmax, tl, cuts)
        if st != "SAT":
            print("phase1", st, "after", it, "candidates", flush=True)
            break
        cuts.append(s1["chosen"])
        ranks = phase2(s1, L)
        print(it, "c", s1["c"], "walks", s1["W"], "phase2", "ok" if ranks else "no", flush=True)
        if ranks:
            sol = to_sol(cont, ws, L, s1, ranks)
            print("valid for a in", report(sol, 2, 40))
            print("SOL", json.dumps(sol), flush=True)
            break
