#!/usr/bin/env python3
"""allgen.py N J: all rooted trees on N dots whose root has exactly J leaf children (J = -1: any). 'name tree' rows."""
import sys, functools
N, J = int(sys.argv[1]), int(sys.argv[2])
@functools.lru_cache(None)
def trees(n): return ["()"] if n == 1 else sorted("(" + "".join(f) + ")" for f in forest(n-1, n-1))
@functools.lru_cache(None)
def forest(n, mx):
    if n == 0: return [()]
    r = []
    for k in range(min(n, mx), 0, -1):
        for t in trees(k):
            for f in forest(n-k, k):
                if f and len(f[0]) == len(t) and f[0] > t: continue
                r.append((t,) + f)
    return r
i = 0
for f in forest(N-1, N-1):
    s = sum(t == "()" for t in f)
    if len(f) > s and (J < 0 or s == J): print("r%d.%d" % (N, i), "(" + "".join(f) + ")"); i += 1
