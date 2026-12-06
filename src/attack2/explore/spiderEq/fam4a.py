#!/usr/bin/env python3
"""Candidate L=4 family from fatk.py: widths k (even) and k+1, three thin legs; K = 2k+4."""
import sys
from fractions import Fraction as F
from apdeal import expand, check
def fam(k):
    h = F(1, 2)
    A = (k, [(5*k - h, 1, 5*k - h, 1), (4*k - 7*h, 1, k + 3, 2), (3*k - 11*h, 1, 4*k - 5*h, 1), (k + 2, 2, 3*k - 9*h, 1)])
    B = (k + 1, [(8*k + 5, 1, 8*k + 5, 1), (7*k + 2, 1, k + 3, 2), (6*k, 1, 7*k + 3, 1), (k + 2, 2, 6*k + 1, 1)])
    T1 = (1, [(4*k+9, 1, 4*k+9, 1), (4*k+7, 1, 2, 1), (3*k+5, 1, 3*k+7, 1), (2*k+3, 1, 5*k+10, 1)])
    T2 = (1, [(7*k+14, 1, 7*k+14, 1), (7*k+13, 1, 1, 1), (6*k+11, 1, 6*k+12, 1), (3*k+6, 1, 3*k+6, 1)])
    T3 = (1, [(8*k+16, 1, 8*k+16, 1), (4*k+8, 1, 4*k+8, 1), (2*k+4, 1, 2*k+4, 1), (1, 1, 2*k+5, 1)])
    return [A, B, T1, T2, T3]
bad = []
for k in range(1, int(sys.argv[1]) + 1):
    try:
        r = check(expand(fam(k)))
    except Exception as e:
        r = "exc " + str(e)
    if r: bad.append((k, r))
print("bad:", bad[:20], "count", len(bad))
