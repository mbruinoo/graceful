#!/usr/bin/env python3
"""For bottom promotion: partitions [-mu, mu] = D3 + D2, both realizable, with -1, -3, ..., -(2j-1) in D2.
Prints, for each mu, j: the b0 = |D3| for which one exists (exhaustive).  Usage: bottom_scan.py MU"""
import sys
from itertools import combinations
sys.dont_write_bytecode = True
from disp import realize
MU = int(sys.argv[1])
for mu in range(1, MU + 1):
    full = list(range(-mu, mu + 1))
    for j in range(1, (mu + 1) // 2 + 1):
        Oj = {-(2 * i - 1) for i in range(1, j + 1)}
        ok = []
        for b0 in range(0, 2 * mu + 2 - j):
            found = False
            for D3 in combinations([d for d in full if d not in Oj], b0):
                if sum(D3) or realize(D3) is None: continue
                if realize([d for d in full if d not in D3]) is not None: found = True; break
            ok.append("+" if found else "-")
        print(mu, j, "".join(ok), flush=True)
