#!/usr/bin/env python3
"""Caterpillars with a perfect matching: what the path theorem already gives.

Contract the matching edges of such a caterpillar T (n = 2k nodes): the result is the path on k nodes.
Lift (Broersma and Hoede's doubling, written for one side A of T): f = alpha-labelling of the path with the
even class low, c in {0,1}; the A-node of pair x gets 2f(x)+c (x even) or 2k-1-c-2f(x) (x odd); its partner gets
2k-1 minus that.  Checks, for every such T with inner bare runs of length 2 (words over 1 and 00, ends 1, no
000) and every k <= K: which lifts are alpha-labellings, and whether every node gets every place.
Usage: pm_lift.py [K]      (default 9, a few seconds)"""
import sys
from itertools import product

def path_alphas(k):
    """alpha-labellings of the path 0..k-1 with even nodes on the low labels."""
    a = (k + 1) // 2
    out, lab, used, dif = [], [0]*k, [False]*k, [False]*k
    def go(i):
        if i == k: out.append(tuple(lab)); return
        for v in (range(a) if i % 2 == 0 else range(a, k)):
            if used[v]: continue
            if i:
                d = abs(v - lab[i-1])
                if dif[d]: continue
                dif[d] = True
            used[v] = True; lab[i] = v
            go(i+1)
            used[v] = False
            if i: dif[d] = False
    go(0)
    return out

def trees(k):
    """T as a list of blocks: 1 = spine node with a leaf, 2 = two bare spine nodes."""
    for w in product((1, 2), repeat=k):
        if w[0] == w[-1] == 1 and all(not (x == y == 2) for x, y in zip(w, w[1:])): yield w

def build(w):
    """edges, pairs (one per block), colour of each node."""
    E, pairs, n, last = [], [], 0, None
    for b in w:
        p, q = n, n+1; n += 2
        if last is not None: E.append((last, p))
        E.append((p, q)); pairs.append((p, q))     # so each edge starts at an already coloured node
        last = p if b == 1 else q
    col = [None]*n; col[0] = 0
    for u, v in E: col[v] = 1 - col[u]
    return n, E, pairs, col

def main(K):
    bad = 0
    for k in range(3, K+1):
        P = path_alphas(k)
        miss, nt, nl = {}, 0, 0
        for w in trees(k):
            nt += 1
            n, E, pairs, col = build(w)
            got = [set() for _ in range(n)]
            for side in (0, 1):
                for f in P:
                    for c in (0, 1):
                        g = [0]*n
                        for x, (p, q) in enumerate(pairs):
                            u, v = (p, q) if col[p] == side else (q, p)
                            g[u] = 2*f[x]+c if x % 2 == 0 else 2*k-1-c-2*f[x]
                            g[v] = 2*k-1-g[u]
                        if sorted(abs(g[u]-g[v]) for u, v in E) != list(range(1, n)) or sorted(g) != list(range(n)):
                            bad += 1; continue
                        if max(g[z] for z in range(n) if col[z] == side) < k:
                            nl += 1
                            for z in range(n):
                                got[z].add(g[z] if col[z] == side else n-1-g[z])
            for z in range(n):
                m = set(range(k)) - got[z]
                if m:
                    miss[tuple(sorted(m))] = miss.get(tuple(sorted(m)), 0) + 1
        print(f"k={k} n={2*k}: {nt} trees, {nl} alpha lifts, missing places -> number of nodes: {miss or 'none'}", flush=True)
    print("lifts that are not graceful:", bad)

main(int(sys.argv[1]) if len(sys.argv) > 1 else 9)
