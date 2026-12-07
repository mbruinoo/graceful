#!/usr/bin/env python3
"""beta.py with a leaner model: gap index variables, element constraints, prefix-count variables.
Same meaning: widths k_g = w_g a + c_g, slots in continuum order, p thin legs in gaps; alpha and beta
parts of the walk separately, so a solution is valid for all large a.
Usage: beta2.py L CONT p [cmin cmax] [time] [rmax]
"""
import sys, json
from fractions import Fraction as F
from ortools.sat.python import cp_model
from disc import slots_of, expand, check


def solve(L, cont, ws, p, cmin=0, cmax=1, tl=300, workers=2, rmax=3, extra=None, hint=None):
    G = len(cont)
    md = cp_model.CpModel()
    c = [md.NewIntVar(cmin, cmax, "c%d" % g) for g in range(G)]
    md.Add(min(c) == cmin) if False else None
    al, be, step = {}, {}, {}
    thin = {}
    M = L * sum(ws)
    R = rmax + 1
    for line in "NP":
        sl = slots_of(cont, line)
        ns = len(sl)
        n = [md.NewIntVar(0, rmax + 1, "") for _ in range(ns + 1)]
        gx = [lo for lo, d, its in sl] + [M]
        # base[i] = beta position of the first thin cell of gap i = 1 + Csum_i + T_{<i}
        base = []
        Cs, T = 0, 0
        for i in range(ns + 1):
            b = md.NewIntVar(-200, 400, "")
            md.Add(b == 1 + Cs + T)
            base.append(b)
            if i < ns:
                Cs = Cs + sum(c[g] for g, j in sl[i][2])
            Tn = md.NewIntVar(0, 5 * p + 5, "")
            md.Add(Tn == T + n[i])
            T = Tn
        md.Add(T == L * p)
        for i, (lo, d, its) in enumerate(sl):
            bs = base[i] + n[i]
            if d == 1:
                (g, j), = its
                al[line, g, j] = 2 * lo + ws[g]
                be[line, g, j] = 2 * bs + c[g] - 1
                step[line, g, j] = 1
            elif d == 2:
                (g1, j1), (g2, j2) = its
                f = md.NewBoolVar("")
                md.Add(c[g1] >= c[g2]).OnlyEnforceIf(f)
                md.Add(c[g1] <= c[g2]).OnlyEnforceIf(f.Not())
                md.Add(c[g1] - c[g2] <= 1); md.Add(c[g2] - c[g1] <= 1)
                for (g, j), r in (((g1, j1), 1 - f), ((g2, j2), f)):
                    al[line, g, j] = 2 * lo + 2 * ws[g]
                    be[line, g, j] = 2 * bs + 2 * r + 2 * c[g] - 2
                    step[line, g, j] = 2
            else:
                raise ValueError("step 3")
        zs = []
        for t in range(p):
            for j in range(1, L + 1):
                gi = md.NewIntVar(0, ns, "")
                rk = md.NewIntVar(0, rmax, "")
                nn = md.NewIntVar(0, rmax + 1, "")
                md.AddElement(gi, n, nn)
                md.Add(rk < nn)
                bb = md.NewIntVar(-200, 400, "")
                md.AddElement(gi, base, bb)
                x = md.NewIntVar(0, M, "")
                md.AddElement(gi, gx, x)
                z = md.NewIntVar(0, (ns + 1) * R, "")
                md.Add(z == R * gi + rk)
                zs.append(z)
                thin[line, t, j] = dict(gi=gi, rk=rk, z=z)
                al[line, G + t, j] = 2 * x
                be[line, G + t, j] = 2 * (bb + rk)
                step[line, G + t, j] = 1
        if zs:
            md.AddAllDifferent(zs)
    for g in range(G):
        for j in range(1, L + 1):
            if j == 1:
                md.Add(al["P", g, 1] == al["N", g, 1]); md.Add(be["P", g, 1] == be["N", g, 1])
                continue
            if g < G:
                pass
            A0, A1, A2 = al["P", g, j - 1], al["N", g, j], al["P", g, j]
            aa, bb, cc = step["P", g, j - 1], step["N", g, j], step["P", g, j]
            if not (cc == aa + bb or cc == abs(aa - bb) or aa == bb == cc):
                raise ValueError("bad step triple")
            if A2 == A0 + A1:
                md.Add(be["P", g, j] == be["P", g, j - 1] + be["N", g, j])
            elif A2 == A0 - A1:
                md.Add(be["P", g, j] == be["P", g, j - 1] - be["N", g, j])
            else:
                raise ValueError("continuum walk broken")
    for t in range(p):
        g = G + t
        for j in range(1, L + 1):
            if j == 1:
                md.Add(al["P", g, 1] == al["N", g, 1]); md.Add(be["P", g, 1] == be["N", g, 1])
                continue
            up = md.NewBoolVar("")
            for X in (al, be):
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
    sol = dict(c=[sv.Value(x) for x in c], ws=ws, L=L)
    sol["vals"] = {str(k): (sv.Value(al[k]), sv.Value(be[k])) for k in al}
    sol["steps"] = {str(k): step[k] for k in step}
    sol["p"] = p
    sol["G"] = G
    return "SAT", sol


def realise(sol, a):
    G, L, p = sol["G"], sol["L"], sol["p"]
    vals, steps = sol["vals"], sol["steps"]
    groups = []
    for g in range(G + p):
        k = sol["ws"][g] * a + sol["c"][g] if g < G else 1
        lev = []
        for j in range(1, L + 1):
            kN, kP = str(("N", g, j)), str(("P", g, j))
            lev.append((F(vals[kN][0] * a + vals[kN][1], 2), steps[kN], F(vals[kP][0] * a + vals[kP][1], 2), steps[kP]))
        groups.append((k, lev))
    return groups


def report(sol, amin=2, amax=60):
    ok = []
    for a in range(amin, amax + 1):
        try:
            r = check(expand(realise(sol, a)))
        except Exception as e:
            r = "exc"
        if r is None:
            ok.append(a)
    return ok


if __name__ == "__main__":
    L = int(sys.argv[1]); src = sys.argv[2]
    cont = json.loads(src) if src.startswith("[") else json.loads(open(src).readline())
    p = int(sys.argv[3])
    cmin, cmax = (int(sys.argv[4]), int(sys.argv[5])) if len(sys.argv) > 5 else (0, 1)
    tl = float(sys.argv[6]) if len(sys.argv) > 6 else 300
    rmax = int(sys.argv[7]) if len(sys.argv) > 7 else 3
    st, sol = solve(L, cont, [1] * len(cont), p, cmin, cmax, tl, rmax=rmax)
    print(st, flush=True)
    if sol:
        print("c", sol["c"], "valid for a in", report(sol))
        print("SOL", json.dumps(sol))
