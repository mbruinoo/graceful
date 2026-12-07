# The map "placement -> tree shape" and what jumps do to it.
# Abstract side: trees T, T' are EXCHANGE NEIGHBOURS if T' = T - e + e' for some edges e, e'.
# Placement side: a jump is exactly such an exchange in which e and e' have the same length.
# Count, for each n: exchange-neighbour pairs of distinct tree shapes, and how many are realised by a jump between
# two graceful placements; is the graph of shapes under realised jumps connected; largest shape distance.
import sys, itertools, networkx as nx
from collections import defaultdict
from core import tree
from sametree import canon
for n in range(5, int(sys.argv[1]) + 1):
    m = n - 1; pl = {}
    def E(pos): return tuple((pos[d - 1], pos[d - 1] + d) for d in range(1, m + 1))
    for pos in itertools.product(*[range(n - d) for d in range(1, m + 1)]):
        if tree(E(pos), n): pl[pos] = canon(E(pos), n)
    rep = {}
    for p, s in pl.items(): rep.setdefault(s, p)
    abstract = set()
    for s, p in rep.items():
        G = nx.Graph(E(p))
        for e in list(G.edges()):
            G.remove_edge(*e); A = nx.node_connected_component(G, e[0])
            for x in A:
                for y in set(G) - A:
                    t = canon(tuple(G.edges()) + ((x, y),), n)
                    if t != s: abstract.add(frozenset((s, t)))
            G.add_edge(*e)
    real = set()
    for p, s in pl.items():
        for d in range(m):
            for q in range(n - d - 1):
                if q != p[d]:
                    r = p[:d] + (q,) + p[d + 1:]
                    if r in pl and pl[r] != s: real.add(frozenset((s, pl[r])))
    Q = nx.Graph(); Q.add_nodes_from(rep); Q.add_edges_from(tuple(x) for x in real)
    print(f"n={n}: shapes {len(rep)}; exchange-neighbour pairs {len(abstract)}; realised by a jump {len(real)} ({100*len(real)/len(abstract):.0f}%); shape graph connected {nx.is_connected(Q)}; diameter {nx.diameter(Q) if nx.is_connected(Q) else '-'}", flush=True)
