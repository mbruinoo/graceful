#!/usr/bin/env python3
"""Explicit deal for the spider with K = 2a + 5 legs of length 4 (a >= 0), m = 8a + 20.
  A_u, u = 1..a   : numbers 7a+19+u, 7a+16-u, 6a+13-u, 2u+1    labels 7a+19+u, 2u+3, 6a+16+u, 6a+15-u
  B_v, v = 1..a+1 : numbers 4a+11+v, 4a+9-v, 3a+7-v, 2v        labels 4a+11+v, 2v+2, 3a+9+v, 3a+9-v
  T1 : numbers 7a+17, 7a+16, 6a+14, 6a+13   labels 7a+17, 1, 6a+15, 2
  T2 : numbers 7a+18, 3a+7, 2a+5, 2a+3      labels 7a+18, 4a+11, 2a+6, 3
  T3 : numbers 7a+19, 4a+10, 2a+4, 1        labels 7a+19, 3a+9, 5a+13, 5a+14
  T4 : numbers 8a+20, 6a+15, 4a+11, 4a+9    labels 8a+20, 2a+5, 6a+16, 2a+7
Usage: rule4odd.py AMAX   (checks every a in 0..AMAX from the definition)"""
import sys
from rule4even import check as _unused  # noqa: keep the two files side by side

def legs(a):
    out = []
    for u in range(1, a + 1):
        out.append(([7*a+19+u, 7*a+16-u, 6*a+13-u, 2*u+1], [7*a+19+u, 2*u+3, 6*a+16+u, 6*a+15-u]))
    for v in range(1, a + 2):
        out.append(([4*a+11+v, 4*a+9-v, 3*a+7-v, 2*v], [4*a+11+v, 2*v+2, 3*a+9+v, 3*a+9-v]))
    out += [([7*a+17, 7*a+16, 6*a+14, 6*a+13], [7*a+17, 1, 6*a+15, 2]),
            ([7*a+18, 3*a+7, 2*a+5, 2*a+3], [7*a+18, 4*a+11, 2*a+6, 3]),
            ([7*a+19, 4*a+10, 2*a+4, 1], [7*a+19, 3*a+9, 5*a+13, 5*a+14]),
            ([8*a+20, 6*a+15, 4*a+11, 4*a+9], [8*a+20, 2*a+5, 6*a+16, 2*a+7])]
    return out

def check(a):
    L = legs(a); m = 8*a + 20
    if sorted(x for n, _ in L for x in n) != list(range(1, m+1)): return "numbers"
    if sorted(x for _, l in L for x in l) != list(range(1, m+1)): return "labels"
    for n, l in L:
        if any(n[i] <= n[i+1] for i in range(3)): return "decreasing"
        prev = 0
        for w, y in zip(n, l):
            if abs(y - prev) != w: return "move"
            prev = y
        if l[0] != n[0]: return "first"
    return None

if __name__ == "__main__":
    A = int(sys.argv[1]) if len(sys.argv) > 1 else 2000
    bad = [(a, check(a)) for a in range(A + 1) if check(a)]
    print("K = 2a+5 legs of length 4, a = 0..%d:" % A, "all valid" if not bad else bad[:10])
