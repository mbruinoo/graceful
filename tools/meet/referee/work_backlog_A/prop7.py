"""prop7.py F N: item 5, Prop. 7. (1) all degree data (degrees 1..3, both classes to F nodes, both sums n - 1): values of the balance sum by a subset-sum over which places the degree 1 and degree 3 nodes take.
(2) every tree with at most 3 edges at a node to N nodes: balance solvable against the parity property."""
import sys, networkx as nx
from functools import lru_cache
@lru_cache(None)
def values(c0, c1, c2, c3):
    """twice the sum of (deg - 1) x over a class, all values, as a set"""
    f = c0 + c1 + c2 + c3; st = {(c0, c1, c2): {0}}
    for i in range(f):
        x = 2 * i - f + 1; new = {}
        for (a, b, c), V in st.items():
            d = f - i - a - b - c
            for g, k in ((0, a), (1, b), (2, c), (3, d)):
                if k: new.setdefault((a - (g == 0), b - (g == 1), c - (g == 2)), set()).update(v + (g - 1) * x for v in V)
        st = new
    return frozenset(next(iter(st.values()))) if st else frozenset({0})
def solvable(A, B): W = values(*B); return any(-v in W for v in values(*A))
def parity(A, B):
    n = sum(A) + sum(B)
    for X, Y in ((A, B), (B, A)):
        m = sum(X)
        if X[0] == X[2] == 0 and Y[1] == Y[3] == 0 and (m * (m - 1) // 2 - n * (n - 1) // 2) % 2: return True
    return False
F, N = int(sys.argv[1]), int(sys.argv[2]); tot = bad = none = 0
S = {}
for f in range(1, F + 1):
    for c2 in range(f + 1):
        for c3 in range(f + 1 - c2): S.setdefault((f, f + c2 + 2 * c3), []).append((0, f - c2 - c3, c2, c3))
for a in range(1, F + 1):
    for b in range(a, F + 1):
        for A in S.get((a, a + b - 1), []):
            for B in S.get((b, a + b - 1), []): s = solvable(A, B); tot += 1; none += not s; bad += s == parity(A, B)
print("degree data:", tot, "balance impossible:", none, "disagreements:", bad, flush=True)
for n in range(1, N + 1):
    t = no = bad = 0
    for T in (nx.nonisomorphic_trees(n) if n > 1 else [nx.empty_graph(1)]):
        if max(d for _, d in T.degree) > 3: continue
        t += 1; col = nx.bipartite.color(T); C = [[0] * 4, [0] * 4]
        for v in T: C[col[v]][T.degree(v)] += 1
        s = solvable(tuple(C[0]), tuple(C[1])); no += not s; bad += s == parity(*C)
    print(f"n={n}: trees {t}, balance impossible {no}, disagreements {bad}")
