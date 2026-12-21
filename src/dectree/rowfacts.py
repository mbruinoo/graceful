#!/usr/bin/env python3
"""Facts about the pixel rows of rows.py. usage: python3 rowfacts.py MAX"""
import sys
MAX = int(sys.argv[1])
def rows(m):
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
prev = None
for m in range(4, MAX + 1):
    r = rows(m)
    pal = all(s == s[::-1] for s in r)
    same = sum(1 for a, b in zip(prev, r) if a == b) if prev else 0
    last = r[-1]; k = m - 1
    blocks = [last[i:i + k] for i in range(0, len(last), k)]
    live = [b for b in blocks if 'B' not in b]
    gc = sorted(set(b.count('G') for b in live))
    print(f'm={m} palindromes={pal} top rows identical to m-1: {same} first block={blocks[0]} greens per live bottom block: {gc} distinct live blocks: {len(set(live))} of {len(live)}')
    if m <= 6: print('   ', r[-1])
    prev = r
