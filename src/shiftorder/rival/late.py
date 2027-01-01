"""python3 late.py <dir> : first j at which D is behind the path for some fixed set of the j longest arcs / for a fixed number of pieces; and classes by the
number w on the attached node (fourth.py) together with the next node's number z of the rest."""
import sys
from collections import Counter
from classes import KEY, pieces
def read(d, n):
    P, D = [], []
    for l in open(f"{d}/{'l' if n < 16 else 'd'}{n}"):
        v = list(map(int, l.split()))
        if v[1] <= 1: (D if v[1] else P).append(tuple((x, x + n - 1 - i) for i, x in enumerate(v[3:])))
    return P, D
def wz(X, isD):
    g = {}
    for a, b in X: g.setdefault(a, []).append(b); g.setdefault(b, []).append(a)
    for e in ([v for v in g if len(g[v]) == 3] if isD else [v for v in g if len(g[v]) == 1]):
        if isD: p, v = e, [x for x in g[e] if len(g[x]) > 1][0]
        else:
            p, v = e, g[e][0]
            for _ in range(2): p, v = v, [x for x in g[v] if x != p][0]
        z = [x for x in g[v] if x != p]; yield (v, z[0] if z else -1)
for n in range(7, 18):
    P, D = read(sys.argv[1], n); f = {}
    for k in ("longest arcs", "number of pieces"):
        for j in range(1, n - 1):
            a, b = Counter(KEY[k](X[:j], n) for X in P), Counter(KEY[k](X[:j], n) for X in D)
            if any(a[x] > b[x] for x in a): f[k] = (j, sum(a[x] > b[x] for x in a), len(a), "%.2f%%" % (100 * sum(max(0, a[x] - b[x]) for x in a) / len(P))); break
    a, b = Counter(x for X in P for x in wz(X, 0)), Counter(x for X in D for x in wz(X, 1))
    bad = [x for x in a if a[x] > 2 * b[x]]; print(n, f, "| (w,z): behind in %d of %d, %.1f%% of P" % (len(bad), len(a), 100 * sum(a[x] - 2 * b[x] for x in bad) / (2 * len(P))), flush=True)
