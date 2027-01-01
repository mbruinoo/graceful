"""Every shift on every tree, every d, exact: A, B, the d>=n/2 identity (1), estimate (2), C, and brute-force cross-check."""
import sys, itertools
from math import factorial
from common import *

def brute(n, edges):
    out = [0]*(n-1)
    for p in itertools.permutations(range(n)):
        s = {abs(p[u]-p[v]) for u, v in edges}
        for d in range(1, n):
            if d not in s: out[d-1] += 1
    return out

for n in range(4, 9):
    for t in trees(n):
        assert miss_counts(n, t) == brute(n, t), (n, t)
print("fast count equals brute force, all trees 4..8", flush=True)

for n in range(4, int(sys.argv[1]) + 1):
    M = {canon(n, t): miss_counts(n, t) for t in trees(n)}
    nsh = badB = badall = badA = bad1 = bad2 = 0
    loss_d = {}
    N = n - 4
    for t in trees(n):
        a = M[canon(n, t)]
        for x, y, Q, U, V, t2 in shifts(n, t):
            nsh += 1
            b = M[canon(n, t2)]
            D = [p - q for p, q in zip(a, b)]
            if sum(D) <= 0: badA += 1
            for d in range(1, n):
                if D[d-1] < 0:
                    badall += 1
                    if d == 1 or 3*d >= n: badB += 1
                if 2 <= d and 3*d < n:
                    # claimed: loss <= |U||V| (n^2-4d^2)/N / (n)_4
                    if -D[d-1]*n*(n-1)*(n-2)*(n-3)*N > len(U)*len(V)*(n*n-4*d*d)*factorial(n): bad2 += 1
                if 2*d >= n:
                    m = n - d
                    tot = 0
                    if m >= 2:
                        for u in U:
                            for v in V:
                                gone = {x, y, u, v}
                                keep = [w for w in range(n) if w not in gone]
                                idx = {w: i for i, w in enumerate(keep)}
                                F = [(idx[p], idx[q]) for p, q in t if p in idx and q in idx]
                                # placements of F on n-4 places missing a matching of m-2 edges
                                k = m - 2
                                st = (2,)*k + (1,)*(n-4-2*k)
                                lf = linear_forests(n-4, F)
                                tot += sum(c*place(key, tuple(sorted(st)))*factorial(n-4-sum(key)) for key, c in lf.items() if c)
                    if D[d-1] != 4*m*(m-1)*tot: bad1 += 1
    # C: j = 2
    print(f"n={n} trees={len(trees(n))} shifts={nsh} A-fail={badA} B-fail={badB} any-d-fail={badall} (1)-fail={bad1} (2)-fail={bad2}", flush=True)
