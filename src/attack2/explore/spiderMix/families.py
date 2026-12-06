#!/usr/bin/env python3
"""Concrete two-length instances of Theorem 13 / split fattening (Theorem A), built and verified from the definition.
   Base deals are found by a small search (find_deal); blocks: interval (Theorem 13's delta), {0}, triples
   {+-a,+-b,+-(a+b)} from a Skolem-type triple partition of [1,m] (searched), punctured window (SAT certificate).
   Usage: families.py"""
import sys, itertools
from splitfat import build, verify, block_interval, block_zero, block_triple
from ss_sat import find
def find_deal(legs, limit=10**6):
    legs = sorted(legs, reverse=True); M = sum(legs); k = len(legs)
    cnt = [0]*k; cur = [0]*k; used = [False]*(M+1); w = [[] for _ in range(k)]; nodes = [0]
    def rec(t):
        if t == 0: return True
        nodes[0] += 1
        if nodes[0] > limit: return False
        for i in range(k):
            if cnt[i] == legs[i]: continue
            if cnt[i] == 0 and i > 0 and legs[i-1] == legs[i] and cnt[i-1] == 0: continue
            for x in ([cur[i]+t] if cnt[i] == 0 else [cur[i]-t, cur[i]+t]):
                if 1 <= x <= M and not used[x]:
                    old = cur[i]; cur[i] = x; used[x] = True; cnt[i] += 1; w[i].append(x-old)
                    if rec(t-1): return True
                    w[i].pop(); cnt[i] -= 1; used[x] = False; cur[i] = old
        return False
    return [list(x) for x in w] if rec(M) else None
def triple_partition(lo, hi):
    """partition [lo,hi] into triples {a,b,a+b}; returns list of (a,b) or None"""
    S = set(range(lo, hi+1)); out = []
    def rec():
        if not S: return True
        c = max(S)
        for a in sorted(S):
            b = c - a
            if a < b and b in S:
                S.difference_update((a, b, c)); out.append((a, b))
                if rec(): return True
                S.update((a, b, c)); out.pop()
        return False
    return out if rec() else None
def legs_of(deal): return tuple(sorted((len(l) for l in deal), reverse=True))
def show(deal):
    from collections import Counter
    c = Counter(legs_of(deal)); return '{' + ', '.join('%d^%d' % (L, c[L]) for L in sorted(c, reverse=True)) + '}'
if __name__ == '__main__':
    out = []
    # C1: {p^a} + (2ap+1) {q^c}
    for (p, a, q, c) in [(2, 3, 3, 1), (3, 1, 2, 3), (2, 3, 5, 1), (3, 3, 2, 1), (2, 1, 3, 3)]:
        S = find_deal([p]*a); T = find_deal([q]*c); m = sum(len(l) for l in S)
        D = build(S, m, [(*block_interval(m), T)])
        out.append(('C1 thm13', show(D), verify(D)))
    # C2a: one free copy: {0} + punctured window (m >= 3): S + T0 + 2m T1
    for (Sl, T0l, T1l) in [([3], [2, 2, 2], [6]), ([2, 2, 2], [4, 2], [6]), ([4], [3, 3, 3], [9]), ([3, 3, 3], [2, 2, 2], [6])]:
        S = find_deal(Sl); T0 = find_deal(T0l); T1 = find_deal(T1l)
        if T1 is None or T0 is None: out.append(('C2a', 'no base deal for', T0l, T1l)); continue
        m = sum(Sl); I = [x for x in range(-m, m+1) if x]; psi = find(I)
        D = build(S, m, [(*block_zero(), T0), (I, psi, T1)])
        out.append(('C2a {0}+P_m', show(D), verify(D)))
    # C2b: Skolem triples, m = 3: blocks {0}, {+-1,+-2,+-3}; types {2^6} and {3^4} (n = 12)
    S = find_deal([3]); A = find_deal([2]*6); B = find_deal([3]*4)
    for alpha in (0, 1, 6, 7):
        bl = [(*block_zero(), A if alpha in (1, 7) else B), (*block_triple(1, 2), A if alpha in (6, 7) else B)]
        D = build(S, 3, bl); out.append(('C2b m=3 alpha=%d' % alpha, show(D), verify(D)))
    # C2c: m = 12 (t = 4): {0} + four triples; S = {2^6}; types {2^6} / {3^4}; alpha in {0,1}+6j
    tp = triple_partition(1, 12); S = find_deal([2]*6)
    for j in range(0, 5):
        for z in (0, 1):
            bl = [(*block_zero(), A if z else B)] + [(*block_triple(a, b), A if i < j else B) for i, (a, b) in enumerate(tp)]
            D = build(S, 12, bl); out.append(('C2c m=12 alpha=%d' % (z + 6*j), show(D), verify(D)))
    for o in out: print(*o)
