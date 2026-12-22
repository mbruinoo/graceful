#!/usr/bin/env python3
"""Checks: a graceful line (tree) has no two crossing arcs exactly when it is a staircase or a mirrored staircase.
Usage: python3 src/figs/noncrossing_check.py [maxN=9]   (exhaustive over all placements with slots 0..N)"""
import sys, itertools
M = int(sys.argv[1]) if len(sys.argv) > 1 else 9
for N in range(2, M + 1):
    tot = nc = st = bad = 0
    for lefts in itertools.product(*[range(N - k + 1) for k in range(N, 0, -1)]):   # arc of length k at lefts[N-k]
        arcs = [(l, l + N - i) for i, l in enumerate(lefts)]
        par = list(range(N + 1)); ok = True
        def f(x):
            while par[x] != x: x = par[x]
            return x
        for a, b in arcs:
            if f(a) == f(b): ok = False; break
            par[f(a)] = f(b)
        if not ok: continue
        tot += 1
        cross = any(a < c < b < d for (a, b) in arcs for (c, d) in arcs)
        s1 = all(lefts[i + 1] - lefts[i] in (0, 1) for i in range(N - 1))
        rights = [N - (l + N - i) for i, l in enumerate(lefts)]
        s2 = all(rights[i + 1] - rights[i] in (0, 1) for i in range(N - 1))
        nc += not cross; st += (s1 or s2); bad += ((not cross) != (s1 or s2))
    print(f"N={N}: graceful lines {tot}, no crossing {nc}, staircases (either direction) {st}, disagreements {bad}")
