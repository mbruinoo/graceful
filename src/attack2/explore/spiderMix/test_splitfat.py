#!/usr/bin/env python3
"""Exhaustive-in-small-cases test of split fattening (Theorem A).
   For every m <= MMAX, every partition of [-m, m] into symmetric self-similar blocks (found by search),
   every assignment of deals to blocks drawn from ALL deals of ALL spiders with n edges (n <= NMAX)
   -- sampled if too many -- build the glued deal and verify it from the definition.
   Usage: test_splitfat.py MMAX NMAX [samples]"""
import sys, itertools, random
from splitfat import build, verify
from selfsim import selfsim
def parts(n, mx=None):
    if mx is None: mx = n
    if n == 0: yield (); return
    for x in range(min(n, mx), 0, -1):
        for p in parts(n - x, x): yield (x,) + p
def all_deals(legs):
    """all valid deals of the spider with these leg lengths (legs as given; equal legs not identified)."""
    M = sum(legs); k = len(legs); res = []
    cnt = [0] * k; cur = [0] * k; used = [False] * (M + 1); w = [[] for _ in range(k)]
    def rec(t):
        if t == 0: res.append([list(x) for x in w]); return
        for i in range(k):
            if cnt[i] == legs[i]: continue
            if cnt[i] == 0 and i > 0 and legs[i - 1] == legs[i] and cnt[i - 1] == 0: continue
            for x in ([cur[i] + t] if cnt[i] == 0 else [cur[i] - t, cur[i] + t]):
                if 1 <= x <= M and not used[x]:
                    old = cur[i]; cur[i] = x; used[x] = True; cnt[i] += 1; w[i].append(x - old)
                    rec(t - 1)
                    w[i].pop(); cnt[i] -= 1; used[x] = False; cur[i] = old
    rec(M); return res
def sym_ss_blocks(m):
    W = list(range(-m, m + 1)); out = []
    for r in range(1, m + 1):
        for A in itertools.combinations(range(1, m + 1), r):
            for z in (False, True):
                I = sorted([-a for a in A] + list(A) + ([0] if z else []))
                p = selfsim(I)
                if p: out.append((tuple(I), p))
    out.append(((0,), {0: 0}))
    return out
def partitions(m, blocks):
    W = set(range(-m, m + 1))
    res = []
    def rec(rest, chosen):
        if not rest: res.append(list(chosen)); return
        x = min(rest, key=abs)
        for I, p in blocks:
            if x in I and set(I) <= rest:
                chosen.append((I, p)); rec(rest - set(I), chosen); chosen.pop()
    rec(W, []); return res
if __name__ == '__main__':
    MMAX, NMAX = int(sys.argv[1]), int(sys.argv[2]); SAMPLES = int(sys.argv[3]) if len(sys.argv) > 3 else 200
    random.seed(1)
    deals = {n: [d for p in parts(n) for d in all_deals(list(p))] for n in range(1, NMAX + 1)}
    for n in deals: print('n=%d: %d deals' % (n, len(deals[n])))
    tested = 0; bad = 0
    for m in range(1, MMAX + 1):
        blocks = sym_ss_blocks(m); P = partitions(m, blocks)
        print('m=%d: %d partitions of [-m,m] into symmetric self-similar blocks; block sizes: %s' % (m, len(P), sorted(set(tuple(sorted(len(I) for I, _ in q)) for q in P))))
        Sdeals = deals.get(m) or [d for p in parts(m) for d in all_deals(list(p))]
        for n in range(1, NMAX + 1):
            for _ in range(SAMPLES):
                q = random.choice(P); S = random.choice(Sdeals)
                bl = [(I, p, random.choice(deals[n])) for I, p in q]
                D = build(S, m, bl); ok, why = verify(D); tested += 1
                if not ok: bad += 1; print('FAIL', m, n, q, why)
    print('tested %d glued deals, %d failures' % (tested, bad))
