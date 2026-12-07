# List buildable placements whose removable-leaf parents W do not lie on a path (from wpath logic), n given.
import sys, networkx as nx
from corona2 import removable_leaves, buildable
from corona import placements
n = int(sys.argv[1])
for a in placements(n):
    if not buildable(a): continue
    E = [(a[d-1], a[d-1]+d) for d in range(1, n)]; G = nx.Graph(E)
    R = removable_leaves(a); W = sorted({next(iter(G[v])) for v in R})
    S = set(W)
    H = G.copy(); ch = True
    while ch:
        ch = False
        for v in list(H):
            if v not in S and H.degree(v) <= 1: H.remove_node(v); ch = True
    if max(dict(H.degree()).values(), default=0) > 2:
        print('edges', E, 'removable leaves', R, 'W', W, 'degs', sorted((d for _, d in G.degree()), reverse=True))
