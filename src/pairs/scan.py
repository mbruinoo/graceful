# P(T,v) for all rooted trees up to n nodes; tournament of one-sentence properties
import sys, time, networkx as nx, common as c
nmax = int(sys.argv[1])

def matching(g):
    N = len(g); G = nx.Graph(); L = [("a", i) for i in range(N)]
    G.add_nodes_from(L)
    G.add_edges_from((("a", a), ("b", b)) for a in range(N) for b in range(N) if g[a] >> b & 1)
    return len(nx.bipartite.maximum_matching(G, top_nodes=L)) // 2

def colmask(g):
    m = 0
    for r in g: m |= r
    return m

props = {
 "every a occurs (every row)":          lambda g, N: all(g),
 "every b occurs (every column)":       lambda g, N: colmask(g) == (1 << N) - 1,
 "a full matching of a with b":         lambda g, N: matching(g) == N,
 "some (b,b) (one leaf at v finishes)": lambda g, N: any(g[i] >> i & 1 for i in range(N)),
 "every (b,b)":                         lambda g, N: all(g[i] >> i & 1 for i in range(N)),
 "(N,N): graceful with v on 0":         lambda g, N: g[N-1] >> (N-1) & 1,
 "every pair with a = b mod 2":         lambda g, N: all(g[a] >> b & 1 for a in range(N) for b in range(N) if (a-b) % 2 == 0),
 "some pair with b = N (lengths 1..m)": lambda g, N: any(r >> (N-1) & 1 for r in g),
 "some pair with a = N (numbers 0..m)": lambda g, N: g[N-1] != 0,
 "some pair with a = 1":                lambda g, N: g[0] != 0,
 "some pair with b = 1":                lambda g, N: any(r & 1 for r in g),
 "some pair with a + b = N+1":          lambda g, N: any(g[a] >> (N-1-a) & 1 for a in range(N)),
 "at least half the grid":              lambda g, N: 2 * sum(bin(r).count("1") for r in g) >= N * N,
 "at least N pairs":                    lambda g, N: sum(bin(r).count("1") for r in g) >= N,
}
alive = {k: [] for k in props}           # first failures
fails = {k: 0 for k in props}
for n in range(2, nmax + 1):
    t0 = time.time(); T = c.trees(n); G = c.grids(T); N = n
    inter = [(1 << N) - 1] * N; low = (2.0, None); lowx = (2.0, None); odd_ok = True
    for t, g in zip(T, G):
        cnt = sum(bin(r).count("1") for r in g); share = cnt / N / N
        if share < low[0]: low = (share, t)
        if not c.odd_family(t) and share < lowx[0]: lowx = (share, t)
        if c.odd_family(t): odd_ok &= all((a - b) % 2 == 0 for a, b in c.pairs(g))
        inter = [x & y for x, y in zip(inter, g)]
        for k, f in props.items():
            if not f(g, N):
                fails[k] += 1
                if len(alive[k]) < 2: alive[k].append((n, c.name(t)))
    U = sorted(c.pairs(inter))
    print(f"n={n} trees={len(T)} least share {low[0]:.3f} {c.name(low[1])} (pairs {round(low[0]*N*N)}); "
          f"outside odd family {lowx[0]:.3f} {c.name(lowx[1]) if lowx[1] is not None else '-'}; odd family parity ok {odd_ok}; "
          f"pairs common to all trees: {U}  [{time.time()-t0:.1f}s]", flush=True)
print()
for k in props: print(f"{k:40s} failures {fails[k]:6d}  first {alive[k]}")
