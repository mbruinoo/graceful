#!/usr/bin/env python3
"""For every multiset of k legs (lengths 2..LMAX), the largest m allowed by the weight bound;
report all multisets where floor(bound) >= ceil(k/2) (i.e. the bound allows k <= 2m).
Usage: boundscan.py KMAX LMAX"""
import sys, itertools, math
sys.dont_write_bytecode = True
from greedy_bound import mbound
KMAX, LMAX = int(sys.argv[1]), int(sys.argv[2])
for k in range(1, KMAX + 1):
    hits = []
    for ls in itertools.combinations_with_replacement(range(2, LMAX + 1), k):
        mb = math.floor(mbound(ls))
        if 2 * mb >= k:
            hits.append((mb, tuple(sorted(ls, reverse=True))))
    hits.sort(key=lambda h: (-h[0], sum(h[1])))
    print(k, len(hits), hits[:8])
