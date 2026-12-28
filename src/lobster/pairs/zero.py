#!/usr/bin/env python3
# zero.py: from the caches of gscan.py / scan.py, only the requests with the first OR last spine node on 0 (alpha: place 0).
import os, collections
here = os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(here, 'scan.py')).read().split("if __name__")[0])
cache = os.environ.get('PAIRS_CACHE', '/tmp/pairs'); G = {}
for l in open(os.path.join(cache, 'gmet.tsv')):
    w, n, one, r = l.split(); G[w] = (int(n), int(one), r)
for kind in ('graceful', 'alpha'):
    T = collections.defaultdict(collections.Counter); ex = {}
    for name, c, W, i, V in cases:
        a_, b_ = word(W), word(V)
        if kind == 'graceful':
            if a_ not in G or b_ not in G: continue
            n, one, r = G[a_]; n2, _, r2 = G[b_]; A = n; B = 1 if one else n; A2 = n2; B2 = 1 if one else n2
        else:
            A, B, one, r = met[a_]; A2, B2, _, r2 = met[b_]
        t = T[(name, min(c, 3))]; t['cases'] += 1; bad = collections.Counter()
        for a in range(A):
            for b in range(B):
                if r[a * B + b] != '1' or not (a == 0 or (not one and b == 0)): continue
                t['req'] += 1
                for k, P, Q in (('same', [a], [b]), ('top0', [0 if a == 0 else a + A2 - A], [0 if (b == 0 and not one) else b + B2 - B]), ('window', range(a, a + A2 - A + 1), range(b, b + B2 - B + 1))):
                    if not any(r2[x * B2 + y] == '1' for x in P for y in Q) and not any(r2[x * B2 + y] == '?' for x in P for y in Q): bad[k] += 1
        for k in bad: t[k] += 1
    print(kind, ': cases, requests with an end on 0, cases losing one: same numbers / 0 kept and the other shifted by the growth / anywhere in the window')
    for k in sorted(T):
        t = T[k]; print('  %-9s%d %6d %7d %6d %6d %6d' % (k + (t['cases'], t['req'], t['same'], t['top0'], t['window'])))
