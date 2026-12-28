#!/usr/bin/env python3
# anal.py N: from the cache of scan.py, which weaker forms of a pair rule survive.
import sys, collections
exec(open('scan.py').read().split("if __name__")[0])
solve([word(c[4]) for c in cases]); solve([word(W) for W in base])
COLS = ['cases', 'same', 'top', 'two', 'window', 'near4same', 'near4two', 'alpha_any', 'L_alpha']
stat = collections.defaultdict(collections.Counter)
for name, c, W, i, V in cases:
    A, B, one, r = met[word(W)]; A2, B2, o2, r2 = met[word(V)]
    if '1' not in r: continue
    dA, dB = A2 - A, B2 - B
    def ok(p, q, P, Q):
        return any(r2[x * (1 if one else B2) + (0 if one else y)] == '1' for x in P for y in Q)
    bad = collections.Counter()
    for p in range(A):
        for q in range(B):
            if r[p * B + q] != '1': continue
            Q = [q] if not one else [0]
            tests = {'same': ([p], Q), 'top': ([p + dA], [q + dB] if not one else [0]),
                     'two': ([p, p + dA], [q, q + dB] if not one else [0]),
                     'window': (range(p, p + dA + 1), range(q, q + dB + 1) if not one else [0])}
            res = {k: ok(p, q, *v) for k, v in tests.items()}
            for k, v in res.items():
                if not v: bad[k] += 1
            if min(p, q if not one else p) <= 4:
                if not res['same']: bad['near4same'] += 1
                if not res['two']: bad['near4two'] += 1
    s = stat[(name, min(c, 3))]; s['cases'] += 1
    for k in COLS[1:-2]:
        if bad[k]: s[k] += 1
    s['L_alpha'] += 1
    if '1' not in r2: s['alpha_any'] += 1
print('cases = smaller lobster has an alpha-labelling; other columns = cases that lose a request')
print('%-9s %s' % ('rule    c', ' '.join('%9s' % k for k in COLS[:-1])))
for k in sorted(stat):
    print('%-9s%d %s' % (k + (' '.join('%9d' % stat[k][x] for x in COLS[:-1]),)))
