import sys, itertools, networkx as nx, random
import check as C
lim, limU = int(sys.argv[1]), int(sys.argv[2]); cases = 0; worst = 0
for n in range(2, lim+1):                                   # every tree of diameter <= 6, U = a centre
    for T in nx.nonisomorphic_trees(n):
        if n > 2 and nx.diameter(T) > 6: continue
        adj = [sorted(T[v]) for v in range(n)]
        for v in range(n):
            h = C.split(adj, [v])
            if h is None: continue
            for s in range(3): worst = max(worst, C.number(adj, [v], h, 10**6, 1., seed=s, random=s == 2)['err']); cases += 1
print(f"every tree of diameter <= 6, n <= {lim}, every single node that can serve as U, 3 roundings: {cases} numberings, largest error {worst}")
cases = 0; worst = 0
for n in range(2, limU+1):
    for T in nx.nonisomorphic_trees(n):
        adj = [sorted(T[v]) for v in range(n)]
        for r in range(1, n+1):
            for U in itertools.combinations(range(n), r):
                h = C.split(adj, U)
                if h is None: continue
                worst = max(worst, C.number(adj, list(U), h, 10**6, 1., seed=1)['err']); cases += 1
print(f"every tree n <= {limU}, every set U allowed: {cases} numberings, largest error {worst}")
print(dict(C.ST)); print({k: round(v, 3) for k, v in C.MX.items()})
