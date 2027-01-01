"""python3 cherry.py <dir> : own lead.  Cut both trees into a cherry (path of 3 nodes) and the path R on the other n-3 nodes.  D: R hangs at the middle of the
cherry; P: at one of its two ends.  Is 2*(middle) >= (ends) for every fixed set of three numbers on the cherry? for every middle depth? for the pair of lengths?"""
import sys
from collections import Counter
from classes import load
def adj(X):
    g = {}
    for a, b in X: g.setdefault(a, []).append(b); g.setdefault(b, []).append(a)
    return g
for n in range(7, 16):
    P, D, _ = load(sys.argv[1], n); cp, cd = {}, {}; m = lambda t: min(tuple(t), tuple(n - 1 - x for x in t))
    def keys(c, o, w):   # c middle of the cherry, o its two ends, w the node of R next to the cherry
        t = tuple(sorted((c, *o))); u = tuple(sorted(n - 1 - x for x in t)); q = tuple(sorted(abs(c - x) for x in o)); sp = t[2] - t[0]
        return {"three numbers": min(t, u), "their span": sp, "the two lengths": q, "number w next to it": min(w, n - 1 - w), "the rest R and w": None}
    for X in P:
        g = adj(X)
        for e in (v for v in g if len(g[v]) == 1):
            c = g[e][0]; h = [x for x in g[c] if x != e][0]; w = [x for x in g[h] if x != c][0]
            for k, v in keys(c, (e, h), w).items(): cp.setdefault(k, Counter())[v] += 1
    for X in D:
        g = adj(X); c = [v for v in g if len(g[v]) == 3][0]; o = [x for x in g[c] if len(g[x]) == 1]; w = [x for x in g[c] if len(g[x]) == 2][0]
        for k, v in keys(c, o, w).items(): cd.setdefault(k, Counter())[v] += 2
    print(f"n={n} P {2*len(P)} D {2*len(D)} |", " | ".join("%s: behind in %d of %d, %d%% of P" % (k, sum(cp[k][x] > cd[k][x] for x in cp[k]), len(cp[k]), 100 * sum(max(0, cp[k][x] - cd[k][x]) for x in cp[k]) // (2 * len(P))) for k in cp if k != "the rest R and w"))
