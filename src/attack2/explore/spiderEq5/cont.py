#!/usr/bin/env python3
"""Continuum ("infinite width") fat deals, by CP-SAT.

Groups g with weights w_g (legs ~ w_g * a for large a).  Item (line, g, j), line N (numbers)
or P (labels): an interval [lo, lo + d*w_g*S) carrying density 1/d, d in STEPS.
Every point of [0, M), M = L*S*sum(w), has total density exactly 1 (cumulative, capacity 6).
Centres (doubled): c = 2 lo + d w S;  P_1 = N_1, e_1 = d_1;  P_j = P_{j-1} +- N_j.
Step triples (e_{j-1}, d_j, e_j): c = a+b, c = |a-b|, or a = b = c.
Decrease: hi(N, g, j) <= lo(N, g, j-1).
Usage: cont.py L w1 w2 ... [--S s] [--steps 1,2,3] [--time T] [--all n]
"""
import sys
from ortools.sat.python import cp_model


def solve(L, ws, S=1, steps=(1, 2, 3), tl=60, workers=2, forbid=(), extra=None, nosame=False):
    G = len(ws)
    M = L * S * sum(ws)
    md = cp_model.CpModel()
    V = {}
    for line in "NP":
        ivs, dem = [], []
        for g in range(G):
            for j in range(1, L + 1):
                ch = {d: md.NewBoolVar("") for d in steps}
                md.AddExactlyOne(ch.values())
                ln = sum(d * ws[g] * S * b for d, b in ch.items())
                lo = md.NewIntVar(0, M, "")
                hi = md.NewIntVar(0, M, "")
                md.Add(hi == lo + ln)
                for d, b in ch.items():
                    iv = md.NewOptionalFixedSizeIntervalVar(lo, d * ws[g] * S, b, "")
                    ivs.append(iv); dem.append(6 // d)
                V[line, g, j] = dict(lo=lo, hi=hi, ch=ch, c2=2 * lo + ln)
        md.AddCumulative(ivs, dem, 6)
    for g in range(G):
        for j in range(1, L + 1):
            n, p = V["N", g, j], V["P", g, j]
            if j == 1:
                md.Add(p["c2"] == n["c2"])
                for d in steps:
                    md.Add(p["ch"][d] == n["ch"][d])
                continue
            md.Add(n["hi"] <= V["N", g, j - 1]["lo"])
            up = md.NewBoolVar("")
            V["up", g, j] = up
            pr = V["P", g, j - 1]
            md.Add(p["c2"] == pr["c2"] + n["c2"]).OnlyEnforceIf(up)
            md.Add(p["c2"] == pr["c2"] - n["c2"]).OnlyEnforceIf(up.Not())
            for a in steps:
                for b in steps:
                    for c in steps:
                        ok = c == a + b or c == abs(a - b) or (a == b == c and not nosame)
                        if not ok:
                            md.AddBoolOr([pr["ch"][a].Not(), n["ch"][b].Not(), p["ch"][c].Not()])
    for g in range(G - 1):
        if ws[g] == ws[g + 1]:
            md.Add(V["N", g, 1]["lo"] <= V["N", g + 1, 1]["lo"])
    if extra:
        extra(md, V)
    sv = cp_model.CpSolver()
    sv.parameters.max_time_in_seconds = tl
    sv.parameters.num_workers = workers
    r = sv.Solve(md)
    if r not in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        return sv.StatusName(r), None
    out = []
    for g in range(G):
        lev = []
        for j in range(1, L + 1):
            n, p = V["N", g, j], V["P", g, j]
            d = [d for d in steps if sv.Value(n["ch"][d])][0]
            e = [d for d in steps if sv.Value(p["ch"][d])][0]
            lev.append((sv.Value(n["lo"]), sv.Value(n["hi"]), d, sv.Value(p["lo"]), sv.Value(p["hi"]), e))
        out.append(lev)
    return "SAT", out


def show(L, ws, out, S=1):
    for g, lev in enumerate(out):
        s = "w=%d " % ws[g]
        s += " | ".join("N[%d,%d]/%d P[%d,%d]/%d" % x for x in lev)
        print("  ", s)


if __name__ == "__main__":
    argv = sys.argv[1:]
    S, tl, steps = 1, 60, (1, 2, 3)
    if "--S" in argv:
        i = argv.index("--S"); S = int(argv[i + 1]); del argv[i:i + 2]
    if "--time" in argv:
        i = argv.index("--time"); tl = float(argv[i + 1]); del argv[i:i + 2]
    if "--steps" in argv:
        i = argv.index("--steps"); steps = tuple(int(x) for x in argv[i + 1].split(",")); del argv[i:i + 2]
    L = int(argv[0]); ws = [int(x) for x in argv[1:]]
    st, out = solve(L, ws, S, steps, tl)
    print("L", L, "w", ws, "S", S, "steps", steps, st)
    if out:
        show(L, ws, out, S)
