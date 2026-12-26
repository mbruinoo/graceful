"""Lapierre-McGuinness, claim 'no tree in common': every caterpillar word with n nodes (no 000), every x (one more edge there), every connected S of at most 4 nodes (or empty).
Necessary condition: all leaves of A outside S (x is no leaf any more) are equally far from S (from x if S is empty). Their edge counts are used only through |S| <= 4."""
import sys
from own import *
for n in map(int, sys.argv[1:]):
    left = left1 = 0; ex = None
    for w in words(n):
        if w > w[::-1]: continue
        _, par, sp = tree(w); adj = [[] for _ in range(n)]
        for p, q in edges(par): adj[p].append(q); adj[q].append(p)
        L = [v for v in range(n) if len(adj[v]) == 1]; Ss = {frozenset([v]) for v in range(n)}; lay = set(Ss)
        for _ in range(3): lay = {S | {u} for S in lay for v in S for u in adj[v] if u not in S}; Ss |= lay
        def dist(S):
            D = {v: 0 for v in S}; st = list(S)
            for v in st:
                for u in adj[v]:
                    if u not in D: D[u] = D[v] + 1; st.append(u)
            return D
        for S in Ss:
            D = dist(S); O = [v for v in L if v not in S]; V = {D[v] for v in O}
            if len(V) <= 1: X = range(n)
            else: X = [v for v in O if len({D[u] for u in O if u != v}) <= 1]     # x a leaf on the way
            for x in X:
                left += 1
                # the paper's edge counts: total edges (A's, one more at x) >= h+2 for h >= 2 edges in H (h+1 at one node v0); y may be in H
                need = [(v, len(adj[v]) + (v == x) - sum(u in S for u in adj[v])) for v in S if sum(u in S for u in adj[v]) >= 2]
                if sum(o < 2 for v, o in need) <= 1 and all(o >= 1 for v, o in need): left1 += 1; ex = (w, x, sorted(S))
        for x in range(n):
            D = dist([x])
            if len({D[v] for v in L if v != x}) == 1: left += 1; left1 += 1; ex = (w, x, [])
    print(f"n={n}: cases left by equal distance alone {left}, with the edge counts {left1}", ex)
