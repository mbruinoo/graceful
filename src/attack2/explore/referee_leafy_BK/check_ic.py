"""Referee BK: Lemma IC (i)(ii)(iii), ST, GP, END corollary, twin lemma,
receivers, on every tree placement with n = m+1 <= NMAX vertices.
Usage: python3 check_ic.py NMAX
"""
import sys
from collections import Counter
from bk_lib import *

NMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 9

fail = Counter()
cnt = Counter()
first = {}


def bad(key, info):
    fail[key] += 1
    if key not in first:
        first[key] = info


for m in range(1, NMAX):
    P = placements(m)
    cnt[("placements", m + 1)] = len(P)
    chains = []
    for E in P:
        nb = adj(E)
        brute = brute_insertions(E)
        bset = {(g, x) for g, x, _, _ in brute}
        cat = catalogue(E)
        cset = {(g, x) for g, x, _ in cat}
        # IC main: catalogue == brute force, and lengths agree
        if bset != cset:
            bad("IC", (E, sorted(bset ^ cset)))
        lb = {(g, x): s for g, x, _, s in brute}
        for g, x, r in cat:
            if (g, x) in lb and lb[(g, x)] != r:
                bad("IC-length", (E, g, x, r))
        # every inserted leaf is removable afterwards (insertion = inverse removal)
        for g, x, F, s in brute:
            if not removable_brute(F, g):
                bad("inserted-not-removable", (E, g, x))
        # LR agreement (sanity)
        for v in range(m + 1):
            if removable_LR(E, v) != removable_brute(E, v):
                bad("LR", (E, v))
        # (i)
        if (0, m) not in bset or (m + 1, 0) not in bset:
            bad("IC-i", E)
        if {x for g, x in bset if g == 0} != {m} or {x for g, x in bset if g == m + 1} != {0}:
            bad("IC-i-exact", E)
        # (ii)
        r1 = [(g, x) for g, x, r in cat if r == 1]
        if bool(r1) != is_alpha(E):
            bad("IC-ii", E)
        if r1:
            a, b = E[1]
            if sorted(r1) != sorted([(b, a), (b, b)]):
                bad("IC-ii-where", (E, r1))
        # (iii)
        allg = all(gap_usable(E, g)[0] for g in range(m + 2))
        ch = is_chain(E)
        if allg != ch:
            bad("IC-iii", E)
        if ch:
            chains.append(E)
            cnt[("chains", m + 1)] += 1
            # every leaf removable
            for v in range(m + 1):
                if len(nb[v]) == 1 and not removable_brute(E, v):
                    bad("chain-leaf-not-removable", (E, v))
        # connectivity: interior gaps are crossed
        for g in range(1, m + 1):
            if not crossing(E, g):
                bad("interior-gap-uncrossed", (E, g))

        # removable leaves before
        R = [v for v in range(m + 1) if removable_brute(E, v)]
        # usable gaps before
        U = {}
        for h in range(m + 2):
            ok, r = gap_usable(E, h)
            if ok:
                U[h] = r
        for g, x, F, s in brute:
            f = lambda y: y if y < g else y + 1
            # ST
            for v in R:
                r = abs(nb[v][0] - v)
                newb = (min(g, f(x)), max(g, f(x)))
                over = newb[0] < f(v) < newb[1]
                pred = (over == (r < s))
                act = removable_brute(F, f(v))
                cnt["ST cases"] += 1
                if pred != act:
                    key = "ST-receiver" if v == x else "ST"
                    bad(key, (E, (g, x, s), v, pred, act))
            # GP
            newb = (min(g, f(x)), max(g, f(x)))
            for h, r in U.items():
                if h < g:
                    hs = [h]
                elif h > g:
                    hs = [h + 1]
                else:
                    hs = [g, g + 1]
                for hn in hs:
                    cr = newb[0] <= hn - 1 and newb[1] >= hn
                    pred = not ((s < r and cr) or (s > r and not cr))
                    act = gap_usable(F, hn)[0]
                    cnt["GP cases"] += 1
                    if pred != act:
                        bad("GP" if h != g else "GP-split", (E, (g, x, s), h, hn))
            # END corollary
            if g in (0, m + 1):
                for v in R:
                    if v not in (0, m) and not removable_brute(F, f(v)):
                        bad("END-leaf", (E, g, v))
                for h, r in U.items():
                    if 1 <= h <= m:
                        hn = h + 1 if g == 0 else h
                        ok, r2 = gap_usable(F, hn)
                        if not ok or r2 != r:
                            bad("END-gap", (E, g, h))
                            continue
                        oldrec = {xx for gg, xx, _ in cat if gg == h}
                        newrec = {xx for gg, xx, _ in catalogue(F) if gg == hn}
                        if not {f(y) for y in oldrec} <= newrec:
                            bad("END-receiver-lost", (E, g, h))
                        if {f(y) for y in oldrec} != newrec:
                            cnt["END receiver set grew"] += 1
                            if "END-grew-example" not in first:
                                first["END-grew-example"] = (E, g, h, oldrec, newrec)
        # twin lemma
        for l in R:
            u = nb[l][0]
            r = abs(u - l)
            g = l + 1 if u > l else l
            res = insert(E, g, u)
            cnt["twin cases"] += 1
            if res is None or res[1] != r:
                bad("twin-insert", (E, l))
                continue
            F = res[0]
            f = lambda y: y if y < g else y + 1
            if not removable_brute(F, g) or not removable_brute(F, f(l)):
                bad("twin-both", (E, l))
            for v in R:
                if not removable_brute(F, f(v)):
                    bad("twin-others" + ("(v=u)" if v == u else ""), (E, l, v))
        # receivers: 0, m, neighbours of removable leaves
        recv = {x for g, x in bset}
        guar = {0, m} | {nb[l][0] for l in R}
        if not guar <= recv:
            bad("receivers", (E, guar - recv))

    # chain count and generation by end insertions
    if cnt[("chains", m + 1)] != 2 ** (m - 1):
        bad("chain-count", (m, cnt[("chains", m + 1)]))
    # end-insertion closure
    if m == 1:
        endset = {P[0]}
    else:
        endset = {insert(E, 0, m - 1)[0] for E in prev_end} | {insert(E, m, 0)[0] for E in prev_end}
    if endset != set(chains):
        bad("chain-vs-end", m)
    prev_end = endset
    # caterpillars
    cat_trees = {canon(m + 1, edges(E)) for E in chains}
    allcat = {canon(m + 1, T) for T in all_trees(m + 1) if is_caterpillar(m + 1, T)}
    if cat_trees != allcat:
        bad("chain-trees-vs-caterpillars", m)
    cnt[("caterpillar classes", m + 1)] = len(allcat)

for k in sorted(cnt, key=str):
    print(k, cnt[k])
print("FAILURES:", dict(fail) if fail else "none")
for k, v in first.items():
    print("first", k, v)
