#!/usr/bin/env python3
"""Discrete fat deal following a continuum solution (cont.py), by CP-SAT.

Input: L, continuum solution (list per group of levels (nlo,nhi,d,plo,phi,e)), widths k_g,
number p of thin legs.  The slots of each line (a step-1 item, or a step-2 pair of items that
share an interval, or a step-3 triple) are taken from the continuum solution, kept in the same
order; thin cells may go anywhere.  Each slot is a block of consecutive cells; in a shared slot the
items interleave by residue (item with more cells first).  Centres obey the walk, steps the triple
rule (a=b=c only for odd k), numbers of every group decrease level by level.
"""
import sys, json
from fractions import Fraction as F
from ortools.sat.python import cp_model
sys.path.insert(0, __file__.rsplit("/", 2)[0] + "/spiderEq")
from apdeal import expand, check


def slots_of(cont, line):
    """group items of a line into slots: list of (lo, d, [(g,j),...])"""
    items = {}
    for g, lev in enumerate(cont):
        for j, x in enumerate(lev, 1):
            lo, hi, d = (x[0], x[1], x[2]) if line == "N" else (x[3], x[4], x[5])
            items.setdefault((lo, hi, d), []).append((g, j))
    out = []
    for (lo, hi, d), its in sorted(items.items()):
        if len(its) != d:
            raise ValueError("unaligned share (brick) at %s" % ((lo, hi, d),))
        out.append((lo, d, its))
    return out


def solve(L, cont, ks, p, tl=60, workers=2, fixorder=True, hint=None):
    G = len(ks)
    m = (sum(ks) + p) * L
    md = cp_model.CpModel()
    cen = {}   # (line, g, j) -> doubled centre expr ; step
    step = {}
    cells = {}
    for line in "NP":
        ivs = []
        sl = slots_of(cont, line)
        starts = []
        for lo, d, its in sl:
            size = sum(ks[g] for g, j in its)
            s = md.NewIntVar(1, m - size + 1, "")
            ivs.append(md.NewFixedSizeIntervalVar(s, size, ""))
            starts.append(s)
            if d == 1:
                (g, j), = its
                cen[line, g, j] = 2 * s + ks[g] - 1; step[line, g, j] = 1
                cells[line, g, j] = (s, s + ks[g] - 1)
            else:
                # residue r item: cells s + r, s + r + d, ...; item counts must be nonincreasing in r
                # and cover exactly size cells: counts are ceil((size - r)/d)
                cnt = [(size - r + d - 1) // d for r in range(d)]
                if sorted(ks[g] for g, j in its) != sorted(cnt):
                    return "BADWIDTH", None
                # choose assignment of items to residues (permutation consistent with counts)
                import itertools
                perms = [pm for pm in itertools.permutations(range(d)) if all(ks[its[i][0]] == cnt[pm[i]] for i in range(d))]
                bs = [md.NewBoolVar("") for _ in perms]
                md.AddExactlyOne(bs)
                for i, (g, j) in enumerate(its):
                    r = sum(b * pm[i] for b, pm in zip(bs, perms))
                    k = ks[g]
                    cen[line, g, j] = 2 * s + 2 * r + d * (k - 1); step[line, g, j] = d
                    cells[line, g, j] = (s + r, s + r + d * (k - 1))
        if fixorder:
            for a, b in zip(starts, starts[1:]):
                md.Add(a < b)
        thin = {}
        for t in range(p):
            for j in range(1, L + 1):
                x = md.NewIntVar(1, m, "")
                ivs.append(md.NewFixedSizeIntervalVar(x, 1, ""))
                cen[line, G + t, j] = 2 * x; step[line, G + t, j] = 1
                cells[line, G + t, j] = (x, x)
        md.AddNoOverlap(ivs)
    allk = list(ks) + [1] * p
    for g in range(G + p):
        for j in range(1, L + 1):
            if j == 1:
                md.Add(cen["P", g, 1] == cen["N", g, 1])
                continue
            md.Add(cells["N", g, j][1] < cells["N", g, j - 1][0])
            if g < G:
                a, b, c = step["P", g, j - 1], step["N", g, j], step["P", g, j]
                if not (c == a + b or c == abs(a - b) or (a == b == c and ks[g] % 2 == 1)):
                    return "BADSTEP", None
            up = md.NewBoolVar("")
            md.Add(cen["P", g, j] == cen["P", g, j - 1] + cen["N", g, j]).OnlyEnforceIf(up)
            md.Add(cen["P", g, j] == cen["P", g, j - 1] - cen["N", g, j]).OnlyEnforceIf(up.Not())
    for t in range(p - 1):
        md.Add(cells["N", G + t, 1][0] < cells["N", G + t + 1, 1][0])
    sv = cp_model.CpSolver()
    sv.parameters.max_time_in_seconds = tl
    sv.parameters.num_workers = workers
    r = sv.Solve(md)
    if r not in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        return sv.StatusName(r), None
    groups = []
    for g in range(G + p):
        lev = [(F(sv.Value(cen["N", g, j]), 2), step["N", g, j], F(sv.Value(cen["P", g, j]), 2), step["P", g, j]) for j in range(1, L + 1)]
        groups.append((allk[g], lev))
    return "SAT", groups


if __name__ == "__main__":
    pass
