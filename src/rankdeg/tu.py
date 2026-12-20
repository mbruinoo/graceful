#!/usr/bin/env python3
"""Is the constraint matrix of P_M (prefix-minus-suffix rows and chamber walls) totally unimodular?
python3 tu.py M   -- checks every square submatrix (small M only)."""
import sys, itertools
import numpy as np
M = int(sys.argv[1])
rows = []
for a in range(M + 1):
    for c in range(M - a + 1):
        if a == 0 and c == 0: continue
        r = [0] * M
        for i in range(a): r[i] += 1
        for i in range(M - c, M): r[i] -= 1
        if any(r): rows.append(tuple(r))
for i in range(M - 1):
    r = [0] * M; r[i] = -1; r[i + 1] = 1; rows.append(tuple(r))
rows = sorted(set(rows))
A = np.array(rows)
bad = None
for k in range(2, M + 1):
    for R in itertools.combinations(range(len(rows)), k):
        for C in itertools.combinations(range(M), k):
            d = round(np.linalg.det(A[np.ix_(R, C)]))
            if abs(d) > 1: bad = (k, [rows[i] for i in R], C, d); break
        if bad: break
    if bad: break
print(f'M={M}: {len(rows)} rows;', 'TU' if not bad else f'NOT TU: {bad}')
