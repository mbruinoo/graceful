#!/usr/bin/env python3
"""Child words per row: number of distinct words and the histogram of greens per word.

usage: python3 words.py M [ROW]   (ROW = row of the children, 2..M-1; default all rows)
A word belongs to a green node of row k-1 and lists its k children: G or R.
Prints, per row: distinct words, histogram {greens: number of distinct words},
and whether every distinct word is a palindrome-pair (its reverse also occurs).
"""
import sys
from collections import defaultdict, Counter
from states import canon
m = int(sys.argv[1]); only = int(sys.argv[2]) if len(sys.argv) > 2 else None
start = list(range(m)); start[m - 1] = 0; cur = {canon(start)}
for k, d in enumerate(range(m - 2, 0, -1), start=2):
    ws = Counter(); new = set()
    for P in cur:
        w = ''.join('R' if P[a] == P[a + d] else 'G' for a in range(m - d)); ws[w] += 1
        for a in range(m - d):
            if P[a] != P[a + d]:
                x, y = P[a], P[a + d]; new.add(canon([x if v == y else v for v in P]))
    cur = new
    if only and k != only: continue
    h = Counter(w.count('G') for w in ws)
    rev = all(w[::-1] in ws for w in ws)
    print(f'm={m} row {k}: {len(ws)} distinct words; greens per word {dict(sorted(h.items()))}; closed under reversal: {rev}')
    if len(ws) <= 12: print('    ', sorted(ws))
