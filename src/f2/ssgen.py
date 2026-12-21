#!/usr/bin/env python3
"""ssgen.py N J [LO HI]: all rooted trees on N dots, root v with exactly J spares, every other leaf-bearing dot carrying LO..HI leaves (default 2 3). 'name tree' rows."""
import sys, functools
N, J = int(sys.argv[1]), int(sys.argv[2]); LO, HI = (int(sys.argv[3]), int(sys.argv[4])) if len(sys.argv) > 4 else (2, 3)
@functools.lru_cache(None)
def node(n):  # inner dots (at least one child) with n dots in all
    r = []
    for l in [0] + list(range(LO, HI+1)):
        if l > n-1: continue
        for f in forest(n-1-l, n-1-l):
            if l + len(f): r.append("(" + "".join(f) + "()"*l + ")")
    return sorted(set(r))
@functools.lru_cache(None)
def forest(n, mx):  # multisets of inner dots with n dots in all, largest part mx
    if n == 0: return [()]
    r = []
    for k in range(min(n, mx), 0, -1):
        for t in node(k):
            for f in forest(n-k, k):
                if f and len(f[0]) == len(t) and f[0] > t: continue
                r.append((t,) + f)
    return r
for i, f in enumerate(forest(N-1-J, N-1-J)):
    if f: print("t%d.%d.%d" % (N, J, i), "(" + "()"*J + "".join(f) + ")")
