# gen_all.py N : every tree on N vertices (networkx), one instance per vertex orbit ("tag r edges"),
# tag = a<N>_<tree index>_<vertex kind> with the kind as in gen.py.
import sys, networkx as nx
from gen import kinds
sys.setrecursionlimit(10000)
def rooted(adj, v, p): return '(' + ''.join(sorted(rooted(adj, y, v) for y in adj[v] if y != p)) + ')'
N = int(sys.argv[1])
for t, T in enumerate(nx.nonisomorphic_trees(N)):
    E = list(T.edges()); adj = {i: list(T[i]) for i in T}; K = kinds(N, E); kind = {v: k for k, vs in K.items() for v in vs}
    seen = set()
    for v in range(N):
        c = rooted(adj, v, -1)
        if c in seen: continue
        seen.add(c); print('a%d_%d_%s' % (N, t, kind[v]), v, ' '.join('%d %d' % e for e in E))
