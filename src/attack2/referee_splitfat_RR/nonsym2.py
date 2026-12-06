#!/usr/bin/env python3
"""Count non-symmetric self-similar subsets of [-m,m] (sum must be 0)."""
import itertools, sys
from blocks import selfsim
for m in range(1, int(sys.argv[1]) + 1):
    W = list(range(-m, m + 1)); cnt = 0; ex = None
    for r in range(1, len(W) + 1):
        for c in itertools.combinations(W, r):
            if sum(c) != 0: continue
            if set(-x for x in c) == set(c): continue
            if selfsim(c) is not None:
                cnt += 1; ex = ex or c
    print(m, cnt, ex)
