#!/usr/bin/env python3
"""Exact enumeration of continuum fat deals with G equal groups (weight 1), steps 1 and 2, unit grid.
Numbers line filled from the top down: the highest empty cell is covered by the next level of some
group (unit cell, or a domino shared by exactly two items).  Labels follow from the walk
P_j = P_{j-1} +- N_j with the step triple rule.  Output: JSON lines in the cont.py format.
Usage: contdfs.py L G [max] [--nosame]   (--nosame forbids (x,x,x) triples)"""
import sys, json

L = int(sys.argv[1]); G = int(sys.argv[2])
MAXS = int(sys.argv[3]) if len(sys.argv) > 3 and not sys.argv[3].startswith("--") else 10 ** 9
NOSAME = "--nosame" in sys.argv
import random
SEED = None
for x in sys.argv:
    if x.startswith("--seed="):
        SEED = int(x[7:])
RNG = random.Random(SEED)
M = L * G
# occupancy in halves: 2 = full
occN = [0] * M
occP = [0] * M
domP = {}   # P domino lo -> count of items on it
lev = [[] for _ in range(G)]  # per group list of (nlo, d, plo, e) with doubled centres implied
pend = [None]  # pending N domino lo awaiting its partner
nsol = [0]


def ok_triple(a, b, c):
    return c == a + b or c == abs(a - b) or (a == b == c and not NOSAME)


def place_P(g, nlo, d):
    """yield (plo, e) for group g's next level given number item (nlo, d)"""
    j = len(lev[g])
    if j == 0:
        yield nlo, d
        return
    _, _, plo0, e0 = lev[g][-1]
    pc2 = 2 * plo0 + 2 * e0 * 1 // 1 if False else None
    cP = 2 * plo0 + (2 if e0 == 2 else 1)      # doubled centre of previous label item
    cN = 2 * nlo + (2 if d == 2 else 1)
    for s in (1, -1):
        c2 = cP + s * cN
        for e in (1, 2):
            if not ok_triple(e0, d, e):
                continue
            ln = 2 if e == 2 else 1
            if (c2 - ln) % 2:
                continue
            plo = (c2 - ln) // 2
            if plo < 0 or plo + ln > M:
                continue
            yield plo, e


def canP(plo, e):
    if e == 1:
        return occP[plo] == 0
    if domP.get(plo, 0) == 1:
        return True
    return occP[plo] == 0 and occP[plo + 1] == 0


def doP(plo, e, sgn):
    if e == 1:
        occP[plo] += 2 * sgn
    else:
        occP[plo] += sgn; occP[plo + 1] += sgn
        domP[plo] = domP.get(plo, 0) + sgn


def rec(top):
    while top >= 0 and occN[top] == 2:
        top -= 1
    if top < 0:
        if all(len(l) == L for l in lev) and all(x == 2 for x in occP) and all(v in (0, 2) for v in domP.values()):
            print(json.dumps([[(l[0], l[0] + (2 if l[1] == 2 else 1), l[1], l[2], l[2] + (2 if l[3] == 2 else 1), l[3]) for l in lv] for lv in lev]), flush=True)
            nsol[0] += 1
            if nsol[0] >= MAXS:
                sys.exit(0)
        return
    # candidates
    if occN[top] == 1:
        opts = [(top - 1, 2)]       # must complete the domino [top-1, top+1)
    else:
        opts = [(top, 1)]
        if top >= 1 and occN[top - 1] == 0:
            opts.append((top - 1, 2))
    fresh_done = False
    order = list(range(G))
    if SEED is not None:
        RNG.shuffle(order); RNG.shuffle(opts)
    for g in order:
        if len(lev[g]) == L:
            continue
        if len(lev[g]) == 0:
            if fresh_done:
                continue
            fresh_done = True
        if lev[g] and lev[g][-1][0] < top + 1 - 0 and lev[g][-1][0] <= top:
            # decrease: new item must lie below previous number item (prev lo >= new hi)
            pass
        for nlo, d in opts:
            hi = nlo + (2 if d == 2 else 1)
            if lev[g] and hi > lev[g][-1][0]:
                continue
            # an N domino shared by two levels of the same group is impossible (decrease)
            pl = list(place_P(g, nlo, d))
            if SEED is not None:
                RNG.shuffle(pl)
            for plo, e in pl:
                if not canP(plo, e):
                    continue
                # remaining-levels feasibility: need nlo >= (L - len - 1) roughly
                if nlo < (L - len(lev[g]) - 1) * 0:
                    continue
                if d == 1:
                    occN[nlo] += 2
                else:
                    occN[nlo] += 1; occN[nlo + 1] += 1
                doP(plo, e, 1)
                lev[g].append((nlo, d, plo, e))
                rec(top)
                lev[g].pop()
                doP(plo, e, -1)
                if d == 1:
                    occN[nlo] -= 2
                else:
                    occN[nlo] -= 1; occN[nlo + 1] -= 1


sys.setrecursionlimit(10000)
rec(M - 1)
print("# total", nsol[0], file=sys.stderr)
