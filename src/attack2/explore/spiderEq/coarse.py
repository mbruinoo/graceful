#!/usr/bin/env python3
"""Coarse layouts for fat deals with G groups of equal (large) width.

Coarse unit = one group's window (width k).  At each level every group has a number window
and a label window; s groups may share one window of width s (interleaved progressions of
step s; all sharers have the same coarse centre).  Coarse centres obey N_1 = P_1 and
P_j = P_{j-1} +- N_j; the number windows of a group descend; all number windows tile
[0, G*L], all label windows tile [0, G*L].  Step triples (e_{j-1}, d_j, e_j) must be allowed:
c = a+b, c = |a-b| or a = b = c.  Coordinates are doubled (half units) internally.

Usage: coarse.py G L [maxshare]  -> prints all coarse solutions (up to group relabelling)
"""
import sys, itertools

G = int(sys.argv[1]); L = int(sys.argv[2]); MS = int(sys.argv[3]) if len(sys.argv) > 3 else 2
TOT = 2 * G * L  # doubled length


def allowed(a, b, c):
    return c == a + b or c == abs(a - b) or (a == b == c)


def partitions(groups):
    """set partitions of groups into blocks of size <= MS"""
    if not groups:
        yield []
        return
    first = groups[0]
    rest = groups[1:]
    for r in range(0, min(MS, len(groups)) ):
        for comb in itertools.combinations(rest, r):
            left = [g for g in rest if g not in comb]
            for p in partitions(left):
                yield [(first,) + comb] + p


def free_ok(occ, lo, hi):
    if lo < 0 or hi > TOT:
        return False
    for a, b in occ:
        if lo < b and a < hi:
            return False
    return True


sols = []


def rec(j, Ncen, Pcen, Nshare, Pshare, Nlow, occN, occP, path):
    if j > L:
        if sum(b - a for a, b in occN) == TOT and sum(b - a for a, b in occP) == TOT:
            sols.append(list(path))
        return
    # choose a partition for numbers at level j, then centres, then signs/labels partition
    for part in partitions(list(range(G))):
        rec_blocks_N(j, part, 0, Ncen, Pcen, Nshare, Pshare, Nlow, occN, occP, path, {})


def rec_blocks_N(j, part, bi, Ncen, Pcen, Nshare, Pshare, Nlow, occN, occP, path, newN):
    if bi == len(part):
        # labels
        rec_labels(j, Ncen, Pcen, Nshare, Pshare, Nlow, occN, occP, path, newN)
        return
    blk = part[bi]
    s = len(blk)
    w = 2 * s
    top = min(Nlow[g] for g in blk)  # window must lie below previous windows of all its groups
    for lo in range(0, top - w + 1):
        hi = lo + w
        if not free_ok(occN, lo, hi):
            continue
        # canonical: first-level blocks ordered to kill relabelling? keep simple
        occN.append((lo, hi))
        for g in blk:
            newN[g] = (lo + hi, s)  # doubled centre*2? store 2*centre = lo+hi (in half units*... )
        rec_blocks_N(j, part, bi + 1, Ncen, Pcen, Nshare, Pshare, Nlow, occN, occP, path, newN)
        occN.pop()
        for g in blk:
            del newN[g]


def rec_labels(j, Ncen, Pcen, Nshare, Pshare, Nlow, occN, occP, path, newN):
    # centres in half units: c2 = lo + hi (that is 2*centre in doubled coords)
    cand = {}
    for g in range(G):
        n2, d = newN[g]
        if j == 1:
            cand[g] = [(n2, d)]
        else:
            cand[g] = [(Pcen[g] + n2, None), (Pcen[g] - n2, None)]
    # choose sign per group, then group label windows: groups with same centre may share
    for choice in itertools.product(*[range(len(cand[g])) for g in range(G)]):
        cen = {g: cand[g][choice[g]][0] for g in range(G)}
        # group by centre
        byc = {}
        for g in range(G):
            byc.setdefault(cen[g], []).append(g)
        # each centre class must be partitioned into blocks of equal centre -> they would overlap,
        # so the whole class shares one window
        ok = True
        blocks = []
        for c, gs in byc.items():
            s = len(gs)
            if s > MS:
                ok = False; break
            # window: centre c/2 in doubled coords... c is lo+hi; width 2s
            lo2 = c - 2 * s  # lo+hi - 2s = 2lo  -> lo = (c-2s)/2
            if (c - 2 * s) % 2:
                ok = False; break
            lo = (c - 2 * s) // 2
            hi = lo + 2 * s
            blocks.append((lo, hi, tuple(gs)))
        if not ok:
            continue
        if j == 1:
            # number sharing must equal label sharing
            if any(len(b[2]) != newN[b[2][0]][1] for b in blocks):
                continue
            if any(set(b[2]) != {g for g in range(G) if newN[g][0] == newN[b[2][0]][0]} for b in blocks):
                continue
        good = True
        added = []
        for lo, hi, gs in blocks:
            if not free_ok(occP, lo, hi):
                good = False; break
            occP.append((lo, hi)); added.append((lo, hi))
        if good:
            e = {g: len(b[2]) for b in blocks for g in b[2]}
            if j > 1:
                for g in range(G):
                    if not allowed(Pshare[g], newN[g][1], e[g]):
                        good = False
            if good:
                nNcen = dict(Ncen); nPcen = dict(Pcen); nNs = dict(Nshare); nPs = dict(Pshare); nlow = dict(Nlow)
                for g in range(G):
                    nNcen[g] = newN[g][0]; nPcen[g] = cen[g]; nNs[g] = newN[g][1]; nPs[g] = e[g]
                    nlow[g] = (newN[g][0] - 2 * newN[g][1]) // 2
                path.append(tuple((newN[g][0] / 4, newN[g][1], cen[g] / 4, e[g]) for g in range(G)))
                rec(j + 1, nNcen, nPcen, nNs, nPs, nlow, occN, occP, path)
                path.pop()
        for x in added:
            occP.remove(x)


rec(1, {}, {}, {}, {}, {g: TOT for g in range(G)}, [], [], [])
seen = set()
out = []
for s in sols:
    key = tuple(sorted(tuple(s[j][g] for j in range(L)) for g in range(G)))
    if key in seen:
        continue
    seen.add(key)
    out.append(s)
print("G", G, "L", L, "coarse solutions", len(out))
for s in out[:40]:
    for g in range(G):
        print("  g%d N" % g, " ".join("%g/%d" % (s[j][g][0], s[j][g][1]) for j in range(L)),
              "  P", " ".join("%g/%d" % (s[j][g][2], s[j][g][3]) for j in range(L)))
    print()
