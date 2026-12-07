"""One-place stretch, per labelling. For every tree T on m edges, vertex v, graceful g with g(v)=0,
and gap position p (old labels >= p move up by w = 2k): do k legs of length 2 from 0 fit in the gap?
Report: share of labellings g that work for some p; and for working (g,p) the old lengths that cross p."""
import itertools, sys, collections
import networkx as nx
from own_few import legs, gracefuls
M = int(sys.argv[1])
for m in range(2, M+1):
    data = []
    for T in nx.nonisomorphic_trees(m+1):
        seen = set()
        for v in T.nodes:
            key = (T.degree(v), tuple(sorted(nx.single_source_shortest_path_length(T, v).values())), tuple(sorted(T.degree(u) for u in T[v])))
            if key in seen: continue
            seen.add(key)
            data.append((T, v, gracefuls(T, v, m)))
    for k in (1, 2, 3, 4, 5):
        w = 2*k; n = m + w; ng = good = 0; pat = collections.Counter(); badex = []
        for T, v, G in data:
            for g in G:
                ng += 1; hit = False
                for p in range(1, m+2):
                    st = lambda x: x if x < p else x + w
                    D = {abs(st(g[a])-st(g[b])) for a, b in T.edges}
                    if len(D) < m: continue
                    R = set(range(1, n+1)) - D
                    if legs(set(range(p, p+w)), R) is not None:
                        hit = True
                        cross = tuple(sorted(abs(g[a]-g[b]) for a, b in T.edges if (g[a] < p) != (g[b] < p)))
                        pat[(p, cross)] += 1
                good += hit
                if not hit and len(badex) < 2: badex.append((sorted(T.edges), v, [g[x] for x in sorted(g)]))
        print(f"m={m} k={k}: labellings with 0 at v: {ng}; work at some gap position: {good}")
        if k == 3: print("    most common (p, crossing old lengths):", pat.most_common(6))
        if badex: print("    not working e.g.", badex[:1])
        sys.stdout.flush()
