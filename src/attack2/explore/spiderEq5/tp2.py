#!/usr/bin/env python3
"""Exact large-width realisation, one CP-SAT model: walks of thin legs chosen from the enumerated
continuum walks (element constraints), counts per gap, beta walks of fat groups and thin legs,
ranks inside gaps all different.  Usage: tp2.py CONTFILE p [cmax] [time] [rmax]"""
import sys, json
from ortools.sat.python import cp_model
from disc import slots_of, expand, check
from twophase import walks, to_sol
from beta2 import report


def solve(cont, ws, L, p, cmax=1, tl=300, workers=2, rmax=4, wfilter=None, extra=None):
    G = len(cont)
    M = L * sum(ws)
    W = walks(cont, L, M)
    if wfilter:
        W = [w for w in W if wfilter(w)]
    md = cp_model.CpModel()
    c = [md.NewIntVar(0, cmax, "") for g in range(G)]
    md.AddMinEquality(md.NewConstant(0), c)
    al, be = {}, {}
    gxs, gidx = {}, {}
    cntv, basev = {}, {}
    for line in "NP":
        sl = slots_of(cont, line)
        gx = [lo for lo, d, its in sl] + [M]
        gxs[line] = gx; gidx[line] = {x: i for i, x in enumerate(gx)}
        cntv[line] = [md.NewIntVar(0, rmax + 1, "") for _ in gx]
        basev[line] = [md.NewIntVar(-100, 400, "") for _ in gx]
        Cs, T = 0, 0
        for i, x in enumerate(gx):
            md.Add(basev[line][i] == 1 + Cs + T)
            T = T + cntv[line][i]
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
        md.Add(T == L * p)
    for g in range(G):
        for j in range(1, L + 1):
            if j == 1:
                md.Add(be["P", g, 1] == be["N", g, 1]); continue
            A0, A1, A2 = al["P", g, j - 1], al["N", g, j], al["P", g, j]
            s = 1 if A2 == A0 + A1 else -1
            assert A2 == A0 + s * A1
            md.Add(be["P", g, j] == be["P", g, j - 1] + s * be["N", g, j])
    # thin legs
    R = rmax + 1
    zs = {"N": [], "P": []}
    occ = {(line, i): [] for line in "NP" for i in range(len(gxs[line]))}
    wv = []
    for t in range(p):
        w = md.NewIntVar(0, len(W) - 1, "")
        wv.append(w)
        bprev = None
        rprev = None
        for j in range(L):
            cell = {}
            for line, idx in (("N", 0), ("P", 1)):
                gi = md.NewIntVar(0, len(gxs[line]) - 1, "")
                md.AddElement(w, [gidx[line][wk[idx][j]] for wk in W], gi)
                rk = md.NewIntVar(0, rmax, "")
                nn = md.NewIntVar(0, rmax + 1, "")
                md.AddElement(gi, cntv[line], nn)
                md.Add(rk < nn)
                b = md.NewIntVar(-100, 400, "")
                md.AddElement(gi, basev[line], b)
                z = md.NewIntVar(0, R * len(gxs[line]), "")
                md.Add(z == R * gi + rk)
                zs[line].append(z)
                for i in range(len(gxs[line])):
                    e = md.NewBoolVar("")
                    md.Add(gi == i).OnlyEnforceIf(e); md.Add(gi != i).OnlyEnforceIf(e.Not())
                    occ[line, i].append(e)
                cell[line] = (b + rk, z)
            sgn = md.NewBoolVar("")
            md.AddElement(w, [1 if wk[2][j] == 1 else 0 for wk in W], sgn)
            if j == 0:
                md.Add(cell["P"][0] == cell["N"][0])
            else:
                md.Add(cell["P"][0] == bprev + cell["N"][0]).OnlyEnforceIf(sgn)
                md.Add(cell["P"][0] == bprev - cell["N"][0]).OnlyEnforceIf(sgn.Not())
                md.Add(cell["N"][1] < rprev)
            bprev = cell["P"][0]; rprev = cell["N"][1]
    for line in "NP":
        md.AddAllDifferent(zs[line])
        for i in range(len(gxs[line])):
            md.Add(cntv[line][i] == sum(occ[line, i]))
    for t in range(p - 1):
        md.Add(wv[t] <= wv[t + 1])
    if extra:
        extra(md, c, wv, W)
    sv = cp_model.CpSolver()
    sv.parameters.max_time_in_seconds = tl
    sv.parameters.num_workers = workers
    r = sv.Solve(md)
    if r not in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        return sv.StatusName(r), None
    # rebuild via twophase structures
    s1 = dict(c=[sv.Value(x) for x in c])
    s1["vals"] = {k: (al[k], sv.Value(be[k])) for k in al}
    for line in "NP":
        s1["base" + line] = {x: sv.Value(basev[line][i]) for i, x in enumerate(gxs[line])}
        s1["cnt" + line] = {x: sv.Value(cntv[line][i]) for i, x in enumerate(gxs[line])}
    ranks = []
    for t in range(p):
        wk = W[sv.Value(wv[t])]
        legr = []
        for j in range(L):
            zN = zs["N"][t * L + j]; zP = zs["P"][t * L + j]
            legr.append((wk[0][j], sv.Value(zN) % R, wk[1][j], sv.Value(zP) % R))
        ranks.append(legr)
    sol = to_sol(cont, ws, L, s1, ranks)
    sol["walks"] = [W[sv.Value(w)] for w in wv]
    return "SAT", sol


if __name__ == "__main__":
    cont = json.loads(open(sys.argv[1]).readline())
    p = int(sys.argv[2])
    cmax = int(sys.argv[3]) if len(sys.argv) > 3 else 1
    tl = float(sys.argv[4]) if len(sys.argv) > 4 else 300
    rmax = int(sys.argv[5]) if len(sys.argv) > 5 else 4
    csum = int(sys.argv[6]) if len(sys.argv) > 6 else None
    L = len(cont[0])
    ex = (lambda md, c, wv, W: md.Add(sum(c) == csum)) if csum is not None else None
    st, sol = solve(cont, [1] * len(cont), L, p, cmax, tl, rmax=rmax, extra=ex)
    print(st, flush=True)
    if sol:
        print("c", sol["c"][:len(cont)], "walks", sol["walks"])
        print("valid for a in", report(sol, 2, 40))
        print("SOL", json.dumps(sol))
