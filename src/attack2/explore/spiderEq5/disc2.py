#!/usr/bin/env python3
"""Like disc.py, but the width offsets c_g (k_g = a + c_g) and thin-leg count are solver choices.

disc2.py L CONTJSON a pmax [cmin cmax] [time]
Shared step-2 slot of items with k, k': |k - k'| <= 1, the item with more cells takes residue 0.
Step-3 slots are not handled (steps 1, 2 only).  Thin legs: up to pmax, unused ones switched off.
"""
import sys, json
from fractions import Fraction as F
from ortools.sat.python import cp_model
from disc import slots_of, expand, check


def solve(L, cont, a, pmax, cmin=-1, cmax=2, tl=300, workers=2, wfix=None, pfix=None, extra=None):
    G = len(cont)
    md = cp_model.CpModel()
    c = [md.NewIntVar(cmin, cmax, "") for g in range(G)]
    if wfix:
        for g in range(G):
            md.Add(c[g] == wfix[g])
    k = [a + c[g] for g in range(G)]
    use = [md.NewBoolVar("") for t in range(pmax)]
    for t in range(pmax - 1):
        md.AddImplication(use[t + 1], use[t])
    if pfix is not None:
        md.Add(sum(use) == pfix)
    m = L * (G * a + sum(c) + sum(use))
    MX = L * (G * (a + cmax) + pmax)
    kpar = []
    for g in range(G):
        b = md.NewBoolVar("")  # k odd
        h = md.NewIntVar(-10, a + 10, "")
        md.Add(a + c[g] == 2 * h + b)
        kpar.append(b)
    cen, step, cells = {}, {}, {}
    for line in "NP":
        ivs = []
        starts = []
        for lo, d, its in slots_of(cont, line):
            if d > 2:
                raise ValueError("step 3 not handled")
            size = md.NewIntVar(0, MX, "")
            md.Add(size == sum(k[g] for g, j in its))
            s = md.NewIntVar(1, MX, "")
            e = md.NewIntVar(1, MX + 1, "")
            md.Add(e == s + size)
            md.Add(e <= m + 1)
            ivs.append(md.NewIntervalVar(s, size, e, ""))
            starts.append(s)
            if d == 1:
                (g, j), = its
                cen[line, g, j] = 2 * s + k[g] - 1; step[line, g, j] = 1
                cells[line, g, j] = (s, s + k[g] - 1)
            else:
                (g1, j1), (g2, j2) = its
                f = md.NewBoolVar("")  # f: item 1 at residue 0
                md.Add(c[g1] >= c[g2]).OnlyEnforceIf(f)
                md.Add(c[g1] <= c[g2]).OnlyEnforceIf(f.Not())
                md.Add(c[g1] - c[g2] <= 1); md.Add(c[g2] - c[g1] <= 1)
                for (g, j), r in (((g1, j1), 1 - f), ((g2, j2), f)):
                    cen[line, g, j] = 2 * s + 2 * r + 2 * (k[g] - 1); step[line, g, j] = 2
                    cells[line, g, j] = (s + r, s + r + 2 * (k[g] - 1))
        for x, y in zip(starts, starts[1:]):
            md.Add(x < y)
        for t in range(pmax):
            for j in range(1, L + 1):
                x = md.NewIntVar(1, MX, "")
                md.Add(x <= m).OnlyEnforceIf(use[t])
                ivs.append(md.NewOptionalFixedSizeIntervalVar(x, 1, use[t], ""))
                cen[line, G + t, j] = 2 * x; step[line, G + t, j] = 1
                cells[line, G + t, j] = (x, x)
        md.AddNoOverlap(ivs)
    for g in range(G + pmax):
        en = [] if g < G else [use[g - G]]
        for j in range(1, L + 1):
            if j == 1:
                md.Add(cen["P", g, 1] == cen["N", g, 1]).OnlyEnforceIf(en)
                continue
            md.Add(cells["N", g, j][1] < cells["N", g, j - 1][0]).OnlyEnforceIf(en)
            if g < G:
                aa, b, cc = step["P", g, j - 1], step["N", g, j], step["P", g, j]
                if not (cc == aa + b or cc == abs(aa - b) or aa == b == cc):
                    return "BADSTEP", None
                if aa == b == cc:
                    md.Add(kpar[g] == 1)
            up = md.NewBoolVar("")
            md.Add(cen["P", g, j] == cen["P", g, j - 1] + cen["N", g, j]).OnlyEnforceIf(en + [up])
            md.Add(cen["P", g, j] == cen["P", g, j - 1] - cen["N", g, j]).OnlyEnforceIf(en + [up.Not()])
    for t in range(pmax - 1):
        md.Add(cells["N", G + t, 1][0] < cells["N", G + t + 1, 1][0]).OnlyEnforceIf(use[t + 1])
    if pfix is None:
        md.Minimize(sum(use))
    if extra:
        extra(md, c, use)
    sv = cp_model.CpSolver()
    sv.parameters.max_time_in_seconds = tl
    sv.parameters.num_workers = workers
    r = sv.Solve(md)
    if r not in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        return sv.StatusName(r), None
    groups = []
    for g in range(G + pmax):
        if g >= G and not sv.Value(use[g - G]):
            continue
        kk = sv.Value(k[g]) if g < G else 1
        lev = [(F(sv.Value(cen["N", g, j]), 2), step["N", g, j], F(sv.Value(cen["P", g, j]), 2), step["P", g, j]) for j in range(1, L + 1)]
        groups.append((kk, lev))
    return sv.StatusName(r), groups


if __name__ == "__main__":
    L = int(sys.argv[1]); cont = json.loads(sys.argv[2]) if sys.argv[2].startswith("[") else json.loads(open(sys.argv[2]).readline())
    a = int(sys.argv[3]); pmax = int(sys.argv[4])
    cmin, cmax = (int(sys.argv[5]), int(sys.argv[6])) if len(sys.argv) > 6 else (-1, 2)
    tl = float(sys.argv[7]) if len(sys.argv) > 7 else 300
    pf = int(sys.argv[8]) if len(sys.argv) > 8 else None
    st, groups = solve(L, cont, a, pmax, cmin, cmax, tl, pfix=pf)
    print(st)
    if groups:
        print("widths", [g[0] for g in groups], "K", sum(g[0] for g in groups))
        print(check(expand(groups)) or "valid deal")
        for g in groups:
            print(g[0], [(str(x[0]), x[1], str(x[2]), x[3]) for x in g[1]])
