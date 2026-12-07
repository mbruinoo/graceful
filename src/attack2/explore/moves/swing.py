# Leaf swing: a leaf l hanging from u turns over to hang from w = 2l - u (same bracket length, hinge at the leaf).
# Always gives a tree placement when 0 <= w <= m.  How far do swings alone go?
import sys, itertools, networkx as nx
from collections import defaultdict
from core import tree
from sametree import canon
for n in range(5, int(sys.argv[1]) + 1):
    m = n - 1; pl = {}
    def E(pos): return tuple((pos[d - 1], pos[d - 1] + d) for d in range(1, m + 1))
    for pos in itertools.product(*[range(n - d) for d in range(1, m + 1)]):
        if tree(E(pos), n): pl[pos] = canon(E(pos), n)
    G = nx.Graph(); G.add_nodes_from(pl); Q = nx.Graph(); Q.add_nodes_from(set(pl.values())); bad = 0; sw = 0
    for p, s in pl.items():
        deg = defaultdict(int)
        for a, b in E(p): deg[a] += 1; deg[b] += 1
        for d in range(1, m + 1):
            a = p[d - 1]; b = a + d
            for l, u in ((a, b), (b, a)):
                if deg[l] == 1:
                    w = 2 * l - u
                    if 0 <= w <= m:
                        q = p[:d - 1] + (min(l, w),) + p[d:]; sw += 1
                        if q not in pl: bad += 1
                        else: G.add_edge(p, q); Q.add_edge(s, pl[q])
    star = tuple([0] * m); comp = nx.node_connected_component(G, star); shapes = {pl[p] for p in comp}
    print(f"n={n}: placements {len(pl)}; swings {sw//1} (not a tree: {bad}); pieces under swings {nx.number_connected_components(G)}; placements with no swing {sum(1 for p in G if G.degree(p)==0)}; shapes reached from the star by swings {len(shapes)}/{len(Q)}; shape graph under swings connected {nx.is_connected(Q)}", flush=True)
