#!/usr/bin/env python3
"""Stable top rows: for m >= 2k-1 row k of the decision tree no longer depends on m.

usage: python3 stable.py KMAX            stable green/red counts for rows 1..KMAX (runs m = 2k-1)
       python3 stable.py --check MMAX    checks that the full colour string of row k agrees
                                         for m = 2k-1 .. MMAX (brute force, all rows)
"""
import sys
from collections import defaultdict
from states import canon

def top(m, K):
    start = list(range(m)); start[m - 1] = 0
    cur = {canon(start): 1}; out = [(1, 0, 1)]
    for d in range(m - 2, m - 1 - K, -1):
        new = defaultdict(int); red = 0
        for P, c in cur.items():
            for a in range(m - d):
                if P[a] == P[a + d]: red += c; continue
                x, y = P[a], P[a + d]
                new[canon([x if v == y else v for v in P])] += c
        cur = new; out.append((sum(new.values()), red, len(new)))
    return out

def strings(m):
    row = [('G', [0 if i == m - 1 else i for i in range(m)])]; res = ['G']
    for d in range(m - 2, 0, -1):
        new = []
        for col, comp in row:
            for a in range(m - d):
                if col != 'G': new.append(('B', None)); continue
                ca, cb = comp[a], comp[a + d]
                new.append(('R', None) if ca == cb else ('G', [ca if c == cb else c for c in comp]))
        row = new; res.append(''.join(c for c, _ in row))
    return res

if sys.argv[1] == '--check':
    M = int(sys.argv[2]); S = {m: strings(m) for m in range(3, M + 1)}
    for m in range(4, M + 1):
        same = [k for k in range(1, m) if k <= m - 2 and S[m][k - 1] == S[m - 1][k - 1]]
        print(f'm={m}: rows equal to m-1: {same}  (claim: k <= m/2, i.e. {list(range(1, m // 2 + 1))})')
else:
    K = int(sys.argv[1])
    for k in range(1, K + 1):
        g, r, s = top(2 * k - 1, k)[-1] if k > 1 else (1, 0, 1)
        g2, r2, _ = top(2 * k, k)[-1] if k > 1 else (1, 0, 1)
        print(f'row {k}: green={g} red={r} (m=2k-1)  green={g2} red={r2} (m=2k)  states at m=2k-1: {s}', flush=True)
