#!/usr/bin/env python3
"""Fat deals with large widths, by CP-SAT on intervals (fast for big k).

Fat groups g with widths k_g, plus p thin legs (width 1).  Every (group, level, line) item is
 - plain: the progression of step 1 = an interval of k_g cells, or
 - a half of a shared slot: two items (any groups, any levels, same line) whose progressions
   of step 2 interleave to fill an interval of k_a + k_b cells (|k_a - k_b| <= 1; the
   longer one takes the outer cells).
Centres (doubled) obey P_1 = N_1, P_j = P_{j-1} +- N_j; numbers of a group descend
(cell ranges disjoint and ordered); step triples allowed as in apdeal.py.
Prints the solution in the format of apfat.py and checks the expanded deal.

Usage: fatk.py L k1 k2 ... [--thin p] [--time T]
"""
import sys
from fractions import Fraction as Fr
from ortools.sat.python import cp_model
from apdeal import expand, check


def solve(L, widths, p, tl=60, workers=4, extra=None):
    items = []  # (g, j, line)
    ks = list(widths) + [1] * p
    G = len(ks)
    M = sum(ks) * L
    md = cp_model.CpModel()
    V = {}
    for line in "NP":
        for g in range(G):
            for j in range(1, L + 1):
                k = ks[g]
                s = md.NewIntVar(1, M, "")
                if k == 1:
                    ty = [md.NewConstant(1), md.NewConstant(0), md.NewConstant(0)]
                else:
                    ty = [md.NewBoolVar("") for _ in range(3)]  # plain, left, right
                    md.AddExactlyOne(ty)
                V[line, g, j] = dict(s=s, ty=ty, k=k)
        keys = [x for x in V if x[0] == line]
        ivs = []
        for a in keys:
            va = V[a]
            ka = va["k"]
            # partner choice for left halves
            parts = []
            if ka > 1:
                for b in keys:
                    if b == a or V[b]["k"] == 1:
                        continue
                    kb = V[b]["k"]
                    if not (ka == kb or ka == kb + 1):
                        continue
                    pr = md.NewBoolVar("")
                    md.Add(V[b]["s"] == va["s"]).OnlyEnforceIf(pr)
                    md.AddImplication(pr, va["ty"][1])
                    md.AddImplication(pr, V[b]["ty"][2])
                    parts.append((pr, b, kb))
                md.Add(sum(x for x, _, _ in parts) == 1).OnlyEnforceIf(va["ty"][1])
                md.Add(sum(x for x, _, _ in parts) == 0).OnlyEnforceIf(va["ty"][1].Not())
                va["parts"] = parts
            # size of the occupied slot (0 for right halves)
            size = md.NewIntVar(0, 2 * ka + 1, "")
            if ka == 1:
                md.Add(size == 1)
            else:
                md.Add(size == ka).OnlyEnforceIf(va["ty"][0])
                md.Add(size == 0).OnlyEnforceIf(va["ty"][2])
                md.Add(size == ka + sum(kb * x for x, _, kb in parts)).OnlyEnforceIf(va["ty"][1])
            end = md.NewIntVar(1, M + 1, "")
            pres = md.NewBoolVar("")
            if ka == 1:
                md.Add(pres == 1)
            else:
                md.Add(pres == 1 - va["ty"][2])
            iv = md.NewOptionalIntervalVar(va["s"], size, end, pres, "")
            md.Add(end <= M + 1)
            ivs.append(iv)
            va["size"] = size
        md.AddNoOverlap(ivs)
    # each right half has exactly one left partner
    for line in "NP":
        keys = [x for x in V if x[0] == line]
        for b in keys:
            if V[b]["k"] == 1:
                continue
            inc = [(pr, V[a]["k"]) for a in keys if "parts" in V[a] for pr, bb, _ in V[a]["parts"] if bb == b]
            md.Add(sum(x for x, _ in inc) == 1).OnlyEnforceIf(V[b]["ty"][2])
            md.Add(sum(x for x, _ in inc) == 0).OnlyEnforceIf(V[b]["ty"][2].Not())
            V[b]["pk"] = sum(x * ka for x, ka in inc)
    # doubled centres and cell extents
    for key, v in V.items():
        k = v["k"]
        c2 = md.NewIntVar(0, 2 * M + 2, "")
        lo = md.NewIntVar(1, M, ""); hi = md.NewIntVar(1, M, "")
        if k == 1:
            md.Add(c2 == 2 * v["s"]); md.Add(lo == v["s"]); md.Add(hi == v["s"])
        else:
            md.Add(c2 == 2 * v["s"] + k - 1).OnlyEnforceIf(v["ty"][0])
            md.Add(lo == v["s"]).OnlyEnforceIf(v["ty"][0])
            md.Add(hi == v["s"] + k - 1).OnlyEnforceIf(v["ty"][0])
            # left half: cells s, s+2, ..., s+2(k-1)
            md.Add(c2 == 2 * v["s"] + 2 * (k - 1)).OnlyEnforceIf(v["ty"][1])
            # right half: cells s+1, ..., s+1+2(k-1)
            md.Add(c2 == 2 * v["s"] + 2 + 2 * (k - 1)).OnlyEnforceIf(v["ty"][2])
            md.Add(lo == v["s"]).OnlyEnforceIf(v["ty"][0].Not())
            md.Add(hi == v["s"] + v["size"] - 1).OnlyEnforceIf(v["ty"][1])
            md.Add(hi == v["s"] + k + v["pk"] - 1).OnlyEnforceIf(v["ty"][2])
        v["c2"] = c2; v["lo"] = lo; v["hi"] = hi
    for g in range(G):
        k = ks[g]
        for j in range(1, L + 1):
            n, pp = V["N", g, j], V["P", g, j]
            if j == 1:
                md.Add(pp["c2"] == n["c2"])
                if k > 1:
                    md.Add(pp["ty"][0] == n["ty"][0])
                continue
            md.Add(n["hi"] < V["N", g, j - 1]["lo"])
            up = md.NewBoolVar("")
            prev = V["P", g, j - 1]["c2"]
            md.Add(pp["c2"] == prev + n["c2"]).OnlyEnforceIf(up)
            md.Add(pp["c2"] == prev - n["c2"]).OnlyEnforceIf(up.Not())
            if k > 1:
                a2 = V["P", g, j - 1]["ty"][0].Not()
                b2 = n["ty"][0].Not()
                c2 = pp["ty"][0].Not()
                md.AddBoolOr([a2, b2.Not(), c2.Not()])
                md.AddBoolOr([a2.Not(), b2, c2.Not()])
                if k % 2 == 0:  # (a,a,a) not allowed: forbid (1,1,1) and (2,2,2)
                    md.AddBoolOr([a2, b2, c2])
                    md.AddBoolOr([a2.Not(), b2.Not(), c2.Not()])
    for g in range(G - 1):
        if ks[g] == ks[g + 1]:
            md.Add(V["N", g, 1]["s"] < V["N", g + 1, 1]["s"])
    if extra:
        extra(md, V)
    sv = cp_model.CpSolver()
    sv.parameters.max_time_in_seconds = tl
    sv.parameters.num_workers = workers
    r = sv.Solve(md)
    if r not in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        return sv.StatusName(r), None, None, None
    groups = []
    for g in range(G):
        lev = []
        for j in range(1, L + 1):
            n, pp = V["N", g, j], V["P", g, j]
            d = 1 if ks[g] == 1 or sv.Value(n["ty"][0]) else 2
            e = 1 if ks[g] == 1 or sv.Value(pp["ty"][0]) else 2
            lev.append((Fr(sv.Value(n["c2"]), 2), d, Fr(sv.Value(pp["c2"]), 2), e))
        groups.append((ks[g], lev))
    legs = expand(groups)
    # shape: order of items on each line, types, partners
    shape = {"L": L, "ks": ks, "lines": {}}
    for line in "NP":
        keys = [x for x in V if x[0] == line]
        rows = []
        for key in keys:
            v = V[key]
            t = 0 if v["k"] == 1 or sv.Value(v["ty"][0]) else (1 if sv.Value(v["ty"][1]) else 2)
            partner = None
            if t == 1:
                partner = [list(b[1:]) for pr, b, _ in v["parts"] if sv.Value(pr)][0]
            rows.append((sv.Value(v["s"]), t, key[1], key[2], partner))
        rows.sort(key=lambda r: (r[0], r[1]))
        shape["lines"][line] = [(t, g, j, partner) for _, t, g, j, partner in rows if t != 2]
    return "SAT", groups, legs, shape


if __name__ == "__main__":
    argv = sys.argv[1:]
    p, tl = 0, 60.0
    if "--thin" in argv:
        i = argv.index("--thin"); p = int(argv[i + 1]); del argv[i:i + 2]
    if "--time" in argv:
        i = argv.index("--time"); tl = float(argv[i + 1]); del argv[i:i + 2]
    L = int(argv[0]); widths = [int(a) for a in argv[1:]]
    st, groups, legs, shape = solve(L, widths, p, tl)
    print("L", L, "widths", widths, "thin", p, "K", sum(widths) + p, st, flush=True)
    if groups:
        for k, lev in groups:
            print("  k=%-3d N " % k + " ".join("%s/%d" % (a, d) for a, d, _, _ in lev)
                  + "   P " + " ".join("%s/%d" % (pp, e) for _, _, pp, e in lev))
        print("  expanded:", check(legs) or "valid deal")
        import json
        if "--save" in sys.argv:
            pass
        print("SHAPE", json.dumps(shape))
