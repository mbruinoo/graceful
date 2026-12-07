"""2.6 by plain search: D(a,1) + k legs of length 2 at w is graceful (some labelling), n <= 13."""
from core import carry, is_graceful
cnt = 0
for a in range(1, 10):
    for k in range(1, 5):
        n = a + 4 + 2 * k
        if n > 13: continue
        adj = [[1, 2], [0], [0]]
        def edge(x, y): adj[x].append(y); adj[y].append(x)
        for c, kk in ((1, a), (2, 1)):
            for _ in range(kk): adj.append([]); edge(c, len(adj) - 1)
        for _ in range(k):
            adj.append([]); edge(0, len(adj) - 1); x = len(adj) - 1
            adj.append([]); edge(x, len(adj) - 1)
        f = None
        for v in range(n):
            f = carry(adj, v, 0)
            if f: break
        assert f and is_graceful(adj, f), (a, k)
        cnt += 1
print("2.6 brute force: graceful in all", cnt, "cases with n<=13")
