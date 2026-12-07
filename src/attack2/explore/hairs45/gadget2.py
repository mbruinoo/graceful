#!/usr/bin/env python3
"""General s, length 4: defects = s+1 legs on complete residue chains P (labels B_b.p, b=1..4, p in P),
lengths: firsts B4.P and the triples {c, c+k, c+2k}, c in {m+1..m+s} u {k}.  K-legs: 2m k-step legs on
residues [1,k] minus P with jumps +-[1,m].  Lists P (as offsets) admitting a gadget; checks K-part by DFS.
Usage: gadget2.py m s"""
import sys, itertools
sys.setrecursionlimit(10000)
m, s = int(sys.argv[1]), int(sys.argv[2]); k = 2 * m + 1 + s
val = lambda b, r: m + (b - 1) * k + r
lens0 = set()
for c in list(range(m + 1, m + s + 1)) + [k]: lens0 |= {c, c + k, c + 2 * k}

def gadgets(P):
    firsts = sorted((val(4, p) for p in P), reverse=True)
    rest = {val(b, p) for b in (1, 2, 3) for p in P}
    out = []
    def dfs(i, usedl, usedL, legs):
        if i == len(firsts): out.append(list(legs)); return True
        x1 = firsts[i]
        def ext(path, pl, ul, uL):
            if len(path) == 4:
                legs.append(path); r = dfs(i + 1, ul, uL, legs); legs.pop(); return r
            for y in sorted(rest - ul):
                l = abs(y - path[-1])
                if l < pl and l in lens0 and l not in uL:
                    if ext(path + [y], l, ul | {y}, uL | {l}): return True
            return False
        return ext([x1], x1, usedl, usedL)
    dfs(0, frozenset(), frozenset(), [])
    return out

def kpart(R):
    R = sorted(R); used = set(); ud = set()
    D = set(range(-m, m + 1)) - {0}
    def go(i):
        if i == len(R): return True
        r = R[i]
        for y in R:
            if y in used: continue
            d = r - y
            if d in D and d not in ud:
                used.add(y); ud.add(d)
                if go(i + 1): return True
                used.discard(y); ud.discard(d)
        return False
    return go(0)

cnt = 0
for P in itertools.combinations(range(1, k + 1), s + 1):
    g = gadgets(P)
    if g:
        R = [r for r in range(1, k + 1) if r not in P]
        ok = kpart(R)
        print("P =", P, "gadget", [[x - m for x in leg] for leg in g[0]], "K-part", ok, flush=True)
        cnt += 1
        if cnt > 12: break
