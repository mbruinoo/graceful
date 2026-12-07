#!/usr/bin/env python3
"""Exact large-width realisation of a continuum fat deal ("beta system"), by CP-SAT.

Widths k_g = w_g*a + c_g.  On each line the slots keep the continuum order; p thin legs put
their cells into gaps between slots (gap i = just before slot i; gap n = at the end).
Every position is a*alpha + beta; the walk P_j = P_{j-1} +- N_j must hold for the alpha parts
(the continuum) and the beta parts separately, so a solution is a family valid for all large a
(with k_g odd wherever an (x,x,x) step triple is used).
Usage: beta.py L CONT(json line or file) p [cmin cmax] [time]
"""
import sys, json, itertools
from fractions import Fraction as F
from ortools.sat.python import cp_model
from disc import slots_of, expand, check


def solve(L, cont, ws, p, cmin=-2, cmax=2, tl=300, workers=2, extra=None, relax=False):
    G = len(cont)
    md = cp_model.CpModel()
    c = [md.NewIntVar(cmin, cmax, "c%d" % g) for g in range(G)]
    odd = {}
    al, be, step = {}, {}, {}   # doubled centres: alpha (coefficient of a), beta
    lines = {}
    BIG = 10000
    thin = {}
    for line in "NP":
        sl = slots_of(cont, line)
        ns = len(sl)
        # gap counts
        n = [md.NewIntVar(0, p * L, "") for _ in range(ns + 1)]
        # alpha (continuum) position of gap i = lo of slot i (or M at the end)
        M = L * sum(ws)
        gx = [lo for lo, d, its in sl] + [M]
        # beta of slot starts: 1 + sum of c of earlier slots + thin before
        Csum = [0]
        for lo, d, its in sl:
            Csum.append(Csum[-1] + sum(c[g] for g, j in its))
        Tb = [0]
        for i in range(ns + 1):
            Tb.append(Tb[-1] + n[i])
        for i, (lo, d, its) in enumerate(sl):
            bs = 1 + Csum[i] + Tb[i + 1]   # thin cells of gaps 0..i come before slot i
            if d == 1:
                (g, j), = its
                al[line, g, j] = 2 * lo + ws[g]   # 2*(a*lo) + (a*w - 1)... alpha part: 2lo + w
                be[line, g, j] = 2 * bs + c[g] - 1
                step[line, g, j] = 1
            elif d == 2:
                (g1, j1), (g2, j2) = its
                if ws[g1] != ws[g2]:
                    raise ValueError("share of unequal weights")
                f = md.NewBoolVar("")  # item 1 at residue 0
                md.Add(c[g1] >= c[g2]).OnlyEnforceIf(f)
                md.Add(c[g1] <= c[g2]).OnlyEnforceIf(f.Not())
                md.Add(c[g1] - c[g2] <= 1); md.Add(c[g2] - c[g1] <= 1)
                for (g, j), r in (((g1, j1), 1 - f), ((g2, j2), f)):
                    al[line, g, j] = 2 * lo + 2 * ws[g]
                    be[line, g, j] = 2 * bs + 2 * r + 2 * c[g] - 2
                    step[line, g, j] = 2
            else:
                raise ValueError("step 3 not handled")
        # thin cells
        for t in range(p):
            for j in range(1, L + 1):
                gb = [md.NewBoolVar("") for _ in range(ns + 1)]
                md.AddExactlyOne(gb)
                rank = md.NewIntVar(0, p * L, "")
                z = md.NewIntVar(0, BIG * (ns + 2), "")
                md.Add(z == BIG * sum(i * b for i, b in enumerate(gb)) + rank)
                bpos = md.NewIntVar(-1000, 1000, "")
                for i, b in enumerate(gb):
                    md.Add(rank < n[i]).OnlyEnforceIf(b)
                    md.Add(bpos == 1 + Csum[i] + Tb[i] + rank).OnlyEnforceIf(b)
                thin[line, t, j] = dict(gb=gb, z=z, x=sum(gx[i] * b for i, b in enumerate(gb)), b=bpos)
                al[line, G + t, j] = 2 * thin[line, t, j]["x"]
                be[line, G + t, j] = 2 * bpos
                step[line, G + t, j] = 1
        md.AddAllDifferent([thin[line, t, j]["z"] for t in range(p) for j in range(1, L + 1)])
        md.Add(sum(n) == p * L)
        lines[line] = sl
    for g in range(G):
        b = md.NewBoolVar("")
        h = md.NewIntVar(-10, 10, "")
        md.Add(c[g] == 2 * h + b)   # c odd  (a parity handled by caller)
        odd[g] = b
    for g in range(G + p):
        for j in range(1, L + 1):
            if j == 1:
                md.Add(al["P", g, 1] == al["N", g, 1])
                md.Add(be["P", g, 1] == be["N", g, 1])
                continue
            if g < G:
                aa, bb, cc = step["P", g, j - 1], step["N", g, j], step["P", g, j]
                if not (cc == aa + bb or cc == abs(aa - bb) or aa == bb == cc):
                    raise ValueError("bad step triple")
                # alpha signs are fixed by the continuum
                A0, A1, A2 = al["P", g, j - 1], al["N", g, j], al["P", g, j]
                if A2 == A0 + A1:
                    md.Add(be["P", g, j] == be["P", g, j - 1] + be["N", g, j])
                elif A2 == A0 - A1:
                    md.Add(be["P", g, j] == be["P", g, j - 1] - be["N", g, j])
                else:
                    raise ValueError("continuum walk broken")
            else:
                t = g - G
                up = md.NewBoolVar("")
                for X in ((al,) if relax else (al, be)):
                    md.Add(X["P", g, j] == X["P", g, j - 1] + X["N", g, j]).OnlyEnforceIf(up)
                    md.Add(X["P", g, j] == X["P", g, j - 1] - X["N", g, j]).OnlyEnforceIf(up.Not())
                md.Add(thin["N", t, j]["z"] < thin["N", t, j - 1]["z"])
    for t in range(p - 1):
        md.Add(thin["N", t, 1]["z"] < thin["N", t + 1, 1]["z"])
    if extra:
        extra(md, c)
    sv = cp_model.CpSolver()
    sv.parameters.max_time_in_seconds = tl
    sv.parameters.num_workers = workers
    r = sv.Solve(md)
    if r not in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        return sv.StatusName(r), None
    sol = dict(c=[sv.Value(x) for x in c], odd=[sv.Value(odd[g]) for g in range(G)])
    thinlegs = []
    for t in range(p):
        leg = []
        for line in "NP":
            leg.append([(sum(i * sv.Value(b) for i, b in enumerate(thin[line, t, j]["gb"])),
                         sv.Value(thin[line, t, j]["z"]) % BIG) for j in range(1, L + 1)])
        thinlegs.append(leg)
    sol["thin"] = thinlegs
    sol["vals"] = {str(k): (sv.Value(al[k]), sv.Value(be[k])) for k in al}
    return "SAT", sol


def realise(L, cont, ws, sol, a):
    """Build the actual deal at width parameter a from the beta solution (positions recomputed)."""
    G = len(cont)
    vals = sol["vals"]
    groups = []
    for g in range(G):
        k = ws[g] * a + sol["c"][g]
        lev = []
        for j in range(1, L + 1):
            vN = vals[str(("N", g, j))]; vP = vals[str(("P", g, j))]
            # step from slots
            lev.append([F(vN[0] * a + vN[1], 2), None, F(vP[0] * a + vP[1], 2), None])
        groups.append([k, lev])
    for line, idx in (("N", 1), ("P", 3)):
        for lo, d, its in slots_of(cont, line):
            for g, j in its:
                groups[g][1][j - 1][idx] = d
    for t in range(len(sol["thin"])):
        g = G + t
        lev = []
        for j in range(1, L + 1):
            vN = vals[str(("N", g, j))]; vP = vals[str(("P", g, j))]
            lev.append([F(vN[0] * a + vN[1], 2), 1, F(vP[0] * a + vP[1], 2), 1])
        groups.append([1, lev])
    return [(k, [tuple(x) for x in lev]) for k, lev in groups]


if __name__ == "__main__":
    L = int(sys.argv[1])
    src = sys.argv[2]
    cont = json.loads(src) if src.startswith("[") else json.loads(open(src).readline())
    p = int(sys.argv[3])
    cmin, cmax = (int(sys.argv[4]), int(sys.argv[5])) if len(sys.argv) > 5 else (-2, 2)
    tl = float(sys.argv[6]) if len(sys.argv) > 6 else 300
    ws = [1] * len(cont)
    st, sol = solve(L, cont, ws, p, cmin, cmax, tl)
    print(st, flush=True)
    if sol:
        print("c", sol["c"], "thin", sol["thin"])
        for a in range(4, 41):
            try:
                legs = expand(realise(L, cont, ws, sol, a))
                r = check(legs)
            except Exception as e:
                r = "exc %s" % e
            print(a, r or "valid", end="; ")
        print()
