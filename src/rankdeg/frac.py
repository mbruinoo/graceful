#!/usr/bin/env python3
"""Fractional Conjecture G: is every point of (degree polytope) cap (b nonincreasing) the degree vector of a
fractional shift-closed graph (x[d][i] in [0,1], nonincreasing in i)?

Degree polytope D_M (Koren 1973): sum_{A} b - sum_{C} b <= |A|(|A|-1) + |A||B| for disjoint A, C (B the rest).
On nonincreasing b the binding A, C are a prefix and a suffix, so D_M cap chamber is
  { b_0 >= ... >= b_{M-1}, for a + c <= M: sum_{i<a} b_i - sum_{i>=M-c} b_i <= a(a-1) + a(M-a-c) }.
We sample vertices of it (random objectives) and test each with the rod LP of lp.py.

python3 frac.py M samples
"""
import sys, random
import numpy as np
from scipy.optimize import linprog
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from lp import build, lpfeas

M, S = int(sys.argv[1]), int(sys.argv[2])
rows, rhs = [], []
for a in range(M + 1):
    for c in range(M - a + 1):
        if a == 0 and c == 0: continue
        r = np.zeros(M); r[:a] = 1
        if c: r[M - c:] -= 1
        rows.append(r); rhs.append(a * (a - 1) + a * (M - a - c))
for i in range(M - 1):
    r = np.zeros(M); r[i] = -1; r[i + 1] = 1; rows.append(r); rhs.append(0)
G, h = np.array(rows), np.array(rhs, float)
cols, A, B = build(M)
R = random.Random(2)
seen, bad = set(), 0
for s in range(S):
    w = np.array([R.gauss(0, 1) for _ in range(M)])
    r = linprog(-w, A_ub=G, b_ub=h, bounds=(None, None), method='highs-ds')
    b = tuple(np.round(r.x, 6))
    if b in seen: continue
    seen.add(b)
    f = lpfeas(list(b), M, cols, A, B)
    if f.status != 0:
        bad += 1
        print('vertex of D cap chamber NOT fractionally realised:', b)
print(f'M={M}: {len(seen)} distinct vertices of D cap chamber sampled, {bad} not fractionally realised')
print('non-integer vertices among them:', sum(1 for b in seen if any(abs(x - round(x)) > 1e-6 for x in b)))
