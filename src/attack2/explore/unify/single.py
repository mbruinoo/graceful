#!/usr/bin/env python3
"""Least number of leaves a*(m; one leg of length L) by exhaustive DFS; compare 2m and the coin price.
Usage: single.py MMAX LMAX"""
import sys, subprocess
sys.dont_write_bytecode = True
from common import leaf_price
MMAX, LMAX = int(sys.argv[1]), int(sys.argv[2])
print('L \\ m', *range(MMAX + 1))
for L in range(2, LMAX + 1):
    row, prow = [], []
    for m in range(MMAX + 1):
        rest = [0] * (L - 1); rest[L - 2] = 1
        a = leaf_price(m, rest); prow.append(a)
        while True:
            n = [a] + rest
            out = subprocess.run(['./dfs', str(m)] + [str(c) for c in n], capture_output=True, text=True).stdout
            if out.startswith('SAT'):
                break
            assert out.startswith('UNSAT'), out
            a += 1
        row.append(a)
    print(f'L={L} a*:', *row, '| coin price:', *prow)
