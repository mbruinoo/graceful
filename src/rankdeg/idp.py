#!/usr/bin/env python3
"""Integer points of the rod polytope Q_M = sum_d Simplex_d (all orders of b) versus degree sequences of
shift-closed graphs.  Does Q_M have the integer decomposition property off the chamber?
python3 idp.py M"""
import sys, itertools
import numpy as np
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from lp import build, lpfeas
from gsat import degs, eg
M = int(sys.argv[1])
cols, A, B = build(M)
real = set()
for t in itertools.product(*[range(M - d + 1) for d in range(1, M)]):
    real.add(tuple(degs((0,) + t, M)))
lpint = []; miss = []
for b in itertools.product(range(M), repeat=M):
    if sum(b) % 2: continue
    if lpfeas(list(b), M, cols, A, B).status == 0:
        lpint.append(b)
        if b not in real: miss.append(b)
srt = [b for b in miss if list(b) == sorted(b, reverse=True)]
print(f'M={M}: integer points of Q (even sum) {len(lpint)}; realised {len(real)}; '
      f'integer points of Q not realised {len(miss)}, of which nonincreasing {len(srt)}; examples {miss[:4]}')
