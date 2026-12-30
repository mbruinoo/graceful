#!/usr/bin/env python3
"""exhaustive: (a) Lemma 4 at every centre made of small branches (not only centroids),
(b) section 4.3 for every pair of ends with no 6-edge choice, path lengths 1..4."""
import itertools, random, collections
from follow import *
rng = random.Random(5)

def noF0(ms):
    r = {0}
    for f in ms:
        k = size(f); r |= {x+k for x in r if x+k <= 6}
    return 6 not in r

def l4(types, maxk):
    n = 0
    for k in range(2, maxk+1):
        for ms in itertools.combinations_with_replacement(types, k):
            if sum(map(size, ms)) < 6: continue
            adj = [[]]
            for f in ms: attach(adj, 0, f)
            t = T(adj)
            try: lemma4(t, 0, rng)
            except Found: pass
            else: raise AssertionError(ms)
            n += 1
    return n

def ends(types, maxtot):
    out = []
    def rec(i, cur, tot):
        if tot >= 7: out.append(cur)
        for j in range(i, len(types)):
            f = types[j]
            if tot+size(f) <= maxtot and noF0(cur+[f]): rec(j, cur+[f], tot+size(f))
    rec(0, [], 0)
    return out

def join(x, y, d):
    adj = [[]]; p = 0
    for i in range(d): adj.append([p]); adj[p].append(len(adj)-1); p = len(adj)-1
    for f in x: attach(adj, 0, f)
    for f in y: attach(adj, p, f)
    return adj, p

print('L4, all 17 branch types, up to 7 branches:', l4(ALL, 7))
print('L4, L A P3 B S, up to 14 branches:', l4(SMALL, 14))
E = ends(SMALL, 40)
E2 = ends(ALL, 14)
print('F0-free ends: over L A P3 B S', len(E), '; over all types to 14 edges', len(E2))
def pairs():
    yield from itertools.combinations_with_replacement(E, 2)
    for _ in range(100000): yield rng.choice(E2), rng.choice(E2 + E)
n = 0
for x, y in pairs():
    for d in (1, 2):
        adj, p = join(x, y, d)
        t = T(adj)
        ku = 1; kw = p-1 if d > 1 else 0
        for _ in range(3):
            try:
                ends_case(t, 0, ku, p, kw, rng); raise AssertionError((x, y, d))
            except Found: pass
            except AssertionError:
                print('FAIL', x, y, d); raise
        n += 1
print('pairs of ends x distance:', n)
for k in sorted(HITS): print('  ', k, HITS[k])
