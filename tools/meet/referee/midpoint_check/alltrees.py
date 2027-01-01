#!/usr/bin/env python3
"""Referee A, own program. Every graceful arc set on 0..n-1 (one position per length);
keep the trees. Checks: midpoint rule (A), the convex-f inequality, the tree bound of
section B, the minimum tree, and the wording of D (average and largest spread)."""
import sys, math, itertools
from fractions import Fraction

def canon(adj, n):
    # AHU code rooted at the centre(s); returns (code, |Aut|)
    deg = [len(a) for a in adj]
    layer = [v for v in range(n) if deg[v] <= 1]
    left = n
    while left > 2:
        left -= len(layer)
        nxt = []
        for v in layer:
            for u in adj[v]:
                deg[u] -= 1
                if deg[u] == 1:
                    nxt.append(u)
        layer = nxt
    def rec(v, p):
        kids = sorted(rec(u, v) for u in adj[v] if u != p)
        aut = 1
        for _, a in kids:
            aut *= a
        for _, g in itertools.groupby(k[0] for k in kids):
            aut *= math.factorial(len(list(g)))
        return "(" + "".join(k[0] for k in kids) + ")", aut
    if len(layer) == 1:
        c, a = rec(layer[0], -1)
        return c, a
    x, y = layer
    p, q = rec(x, y), rec(y, x)
    return "|".join(sorted([p[0], q[0]])), p[1] * q[1] * (2 if p[0] == q[0] else 1)

def run(n):
    c2 = n - 1  # twice the centre
    trees = {}
    bad_id = bad_f = 0
    pos = [range(n - l) for l in range(1, n)]
    for xs in itertools.product(*pos):
        par = list(range(n))
        def find(a):
            while par[a] != a:
                par[a] = par[par[a]]
                a = par[a]
            return a
        ok = True
        for i, x in enumerate(xs):
            a, b = find(x), find(x + i + 1)
            if a == b:
                ok = False
                break
            par[a] = b
        if not ok:
            continue
        adj = [[] for _ in range(n)]
        s4 = 0  # 4 * spread
        for i, x in enumerate(xs):
            y = x + i + 1
            adj[x].append(y)
            adj[y].append(x)
            s4 += (x + y - c2) ** 2
        # 4*spread = n(n-1)/2 + 2*sum (deg-2) x'^2, x' = (2v-c2)/2
        r2 = sum((len(adj[v]) - 2) * (2 * v - c2) ** 2 for v in range(n))
        if 2 * s4 != n * (n - 1) + r2:
            bad_id += 1
        # convex f: f(x)=max(|x|-t,0), in doubled units
        for t in range(0, n, 1):
            lhs = sum(len(adj[v]) * max(abs(2 * v - c2) - t, 0) for v in range(n))
            rhs = sum(2 * max(l - t, 0) for l in range(1, n))
            if lhs < rhs:
                bad_f += 1
        code, aut = canon(adj, n)
        rec = trees.get(code)
        if rec is None:
            dg = sorted(len(a) for a in adj)
            rec = trees[code] = [0, 0, 0, aut, sum(1 for d in dg if d == 1), dg[-1]]
        rec[0] += 1
        rec[1] += s4
        rec[2] = max(rec[2], s4)
    path = [k for k, r in trees.items() if r[5] <= 2]
    assert len(path) == 1
    P = trees[path[0]]
    N = {k: r[0] * r[3] for k, r in trees.items()}
    others = [k for k in trees if k != path[0]]
    bound_bad = 0
    for k, r in trees.items():
        L = r[4]
        if r[0] > (math.sqrt(math.e) * (1 + 0.5 * math.sqrt(math.pi * (L - 1) * n))) ** (n - 1):
            bound_bad += 1
        # excess bound (L-2) n(n-1)/8, in 4*spread units
        if r[2] > (L - 1) * n * (n - 1) / 2:
            bound_bad += 1
    avg = {k: Fraction(r[1], r[0]) for k, r in trees.items()}
    nextavg = min((avg[k] for k in others), default=None)
    nextmax = min((trees[k][2] for k in others), default=None)
    nextN = min((N[k] for k in others), default=None)
    def rank(v):
        s = sorted(v)
        return [s.index(x) + (s.count(x) - 1) / 2 for x in v]
    ks = list(trees)
    ra, rb = rank([avg[k] for k in ks]), rank([N[k] for k in ks])
    ma, mb = sum(ra) / len(ra), sum(rb) / len(rb)
    rho = sum((a - ma) * (b - mb) for a, b in zip(ra, rb)) / math.sqrt(
        sum((a - ma) ** 2 for a in ra) * sum((b - mb) ** 2 for b in rb))
    print(f"n={n} trees={len(trees)} identity_fail={bad_id} convex_fail={bad_f} bound_fail={bound_bad}")
    print(f"   N(path)={N[path[0]]} next N={nextN}  avg spread path={float(avg[path[0]])/4:.4f} next={float(nextavg)/4:.4f}"
          f"  max spread path={P[2]/4} next={nextmax/4}  rank corr={rho:.3f}", flush=True)

for n in range(int(sys.argv[1]), int(sys.argv[2]) + 1):
    run(n)
