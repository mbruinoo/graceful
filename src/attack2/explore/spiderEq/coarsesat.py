#!/usr/bin/env python3
"""Coarse fat deals by CP-SAT (doubled coordinates: a group window has length 2).

Each (group, level) has a number window and a label window, each an interval of length 2
with a type: plain (centre = start+1, step 1), left half (centre = start+2, step 2) or right
half (centre = start, step 2).  A left half must be immediately followed by a right half
(the two halves form one shared window of two interleaved progressions).  Windows of each
line tile [0, 2GL].  Centre walk: P_1 = N_1 (same type), P_j = P_{j-1} +- N_j.  Numbers of a
group descend.  Step triples allowed: c = a+b, c = |a-b|, or a = b = c (odd widths only;
set ODD=0 to forbid).

Usage: coarsesat.py G L [time] [--all]
"""
import sys
from ortools.sat.python import cp_model

G = int(sys.argv[1]); L = int(sys.argv[2]); tl = float(sys.argv[3]) if len(sys.argv) > 3 else 60
ALL = "--all" in sys.argv
T = 2 * G * L


def build():
    md = cp_model.CpModel()
    W = {}
    for line in "NP":
        for g in range(G):
            for j in range(1, L + 1):
                st = md.NewIntVar(0, T - 2, "")
                ty = [md.NewBoolVar("") for _ in range(3)]  # plain, left, right
                md.AddExactlyOne(ty)
                c = md.NewIntVar(0, T, "")
                md.Add(c == st + 1).OnlyEnforceIf(ty[0])
                md.Add(c == st + 2).OnlyEnforceIf(ty[1])
                md.Add(c == st).OnlyEnforceIf(ty[2])
                iv = md.NewFixedSizeIntervalVar(st, 2, "")
                lo = md.NewIntVar(-2, T, ""); hi = md.NewIntVar(0, T + 2, "")
                md.Add(lo == c - 1).OnlyEnforceIf(ty[0]); md.Add(hi == c + 1).OnlyEnforceIf(ty[0])
                md.Add(lo == c - 2).OnlyEnforceIf(ty[0].Not()); md.Add(hi == c + 2).OnlyEnforceIf(ty[0].Not())
                W[line, g, j] = (st, ty, c, iv, lo, hi)
        keys = [k for k in W if k[0] == line]
        md.AddNoOverlap([W[k][3] for k in keys])
        # pairing of halves
        for a in keys:
            partners = []
            for b in keys:
                if a == b:
                    continue
                p = md.NewBoolVar("")
                md.Add(W[b][0] == W[a][0] + 2).OnlyEnforceIf(p)
                md.AddImplication(p, W[b][1][2])
                md.AddImplication(p, W[a][1][1])
                partners.append(p)
            md.Add(sum(partners) == 1).OnlyEnforceIf(W[a][1][1])
            md.Add(sum(partners) == 0).OnlyEnforceIf(W[a][1][1].Not())
    for g in range(G):
        for j in range(1, L + 1):
            sN, tN, cN, _, loN, hiN = W["N", g, j]
            sP, tP, cP, _, _, _ = W["P", g, j]
            if j == 1:
                md.Add(cP == cN)
                md.Add(tN[0] == tP[0])
                continue
            md.Add(hiN <= W["N", g, j - 1][4])
            up = md.NewBoolVar("")
            cPp = W["P", g, j - 1][2]
            md.Add(cP == cPp + cN).OnlyEnforceIf(up)
            md.Add(cP == cPp - cN).OnlyEnforceIf(up.Not())
            # steps: plain -> 1, half -> 2
            a2 = W["P", g, j - 1][1][0].Not()
            b2 = tN[0].Not()
            c2 = tP[0].Not()
            # forbidden triples: (1,2,2), (2,1,2); (a,a,a) allowed (odd widths)
            md.AddBoolOr([a2, b2.Not(), c2.Not()])      # not (a=1, b=2, c=2)
            md.AddBoolOr([a2.Not(), b2, c2.Not()])      # not (a=2, b=1, c=2)
    for g in range(G - 1):
        md.Add(W["N", g, 1][2] < W["N", g + 1, 1][2])
    return md, W


md, W = build()
sv = cp_model.CpSolver()
sv.parameters.max_time_in_seconds = tl
sv.parameters.num_workers = 4


def show():
    for g in range(G):
        n = " ".join("%g/%d" % (sv.Value(W["N", g, j][2]) / 4, 1 if sv.Value(W["N", g, j][1][0]) else 2) for j in range(1, L + 1))
        p = " ".join("%g/%d" % (sv.Value(W["P", g, j][2]) / 4, 1 if sv.Value(W["P", g, j][1][0]) else 2) for j in range(1, L + 1))
        print("  g%d N %s   P %s" % (g, n, p))


r = sv.Solve(md)
print("G", G, "L", L, sv.StatusName(r), flush=True)
if r in (cp_model.OPTIMAL, cp_model.FEASIBLE):
    show()
