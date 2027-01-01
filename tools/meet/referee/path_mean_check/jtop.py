"""C (j=2) formula and claim, and D (all of the j longest lengths): by brute force on permutations."""
import itertools, sys
from math import factorial
from common import *

def L(n, edges):
    out = [0]*n
    for p in itertools.permutations(range(n)):
        s = {abs(p[u]-p[v]) for u, v in edges}
        j = 0
        while j < n-1 and n-1-j in s:
            j += 1; out[j] += 1
    return out

for n in range(4, int(sys.argv[1]) + 1):
    path = tuple((i, i+1) for i in range(n-1))
    P = L(n, path); bad = {}
    for t in trees(n):
        a = adj(n, t); deg = [len(z) for z in a]
        p4 = sum((deg[u]-1)*(deg[v]-1) for u, v in t)
        r = L(n, t)
        assert r[2] == 2*factorial(n-3)*sum(k*(k-1) for k in deg) - 2*factorial(n-4)*p4
        if canon(n, t) != canon(n, path): assert r[2] > P[2]
        for j in range(1, n):
            if r[j] < P[j]: bad[j] = bad.get(j, 0) + 1
    print(n, "formula and C hold; trees below the path by j:", bad, flush=True)
# C's inequality p < (n-3)(1+S) on larger sizes
for n in range(9, 16):
    cnt = 0
    for t in trees(n):
        deg = [len(z) for z in adj(n, t)]
        p4 = sum((deg[u]-1)*(deg[v]-1) for u, v in t)
        S = sum((k-1)*(k-2) for k in deg)
        if max(deg) > 2 and not p4 < (n-3)*(1+S): cnt += 1
    print("n", n, "p<(n-3)(1+S) failures", cnt, flush=True)
    if n >= 14: break
