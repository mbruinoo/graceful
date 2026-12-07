# For every buildable placement of every tree on n vertices (forward generation with lib.py), the set W of
# vertices that have a removable leaf neighbour. Question: does W always lie on one path of the tree?
import sys
from lib3 import norm, adj, catalogue, insert, removable
import networkx as nx
N = int(sys.argv[1])
layer = {norm([(0, 1)])}
for n in range(3, N + 1):
    nxt = set()
    for E in layer:
        for g, t, r in catalogue(E): nxt.add(insert(E, g, t))
    layer = nxt
    bad = 0; mx = 0; ex = None
    for E in layer:
        nb = adj(E); W = sorted({nb[v][0] for v in removable(E)})
        G = nx.Graph(); G.add_edges_from(E)
        # W on a path: the union of paths between W-vertices is a path
        S = set()
        for a in W:
            for b in W: S |= set(nx.shortest_path(G, a, b))
        onpath = all(sum(1 for w in G[x] if w in S) <= 2 for x in S)
        mx = max(mx, len(W))
        if not onpath:
            bad += 1
            if ex is None: ex = (E, W)
    print(f'n={n}: buildable placements {len(layer)}, W not on a path in {bad}, max |W| {mx}', ex if ex else '')
