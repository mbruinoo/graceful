"""Item 1 of the referee's list: F forwards. T' = every tree with all degrees 1 or 3 (grown by giving a leaf two leaves),
subdivide each edge once, keep the lobsters, compare with (0P)^i 0 for i odd.   python3 fam.py 24
Also tests the labelling printed in Figure 4.21 (thesis, p. 109, typed from the page image)."""
import sys, networkx as nx
from networkx.algorithms.isomorphism import tree_isomorphism
def lob(g):
    g = g.copy()
    for _ in range(2): g.remove_nodes_from([v for v in g if g.degree(v) <= 1])
    return all(d <= 2 for _, d in g.degree())
def fam(i):
    g = nx.path_graph(2*i+3)
    for j in range(i): nx.add_path(g, [2*j+2, ('p', j), ('q', j)])
    return g
def sub(t):
    g = nx.Graph()
    for u, v in t.edges: nx.add_path(g, [u, (u, v), v])
    return g
cur = [nx.star_graph(3)]
for m in range(4, int(sys.argv[1])+1, 2):
    if m % 4 == 0:
        L = [g for g in map(sub, cur) if lob(g)]; i = (m-2)//2
        ok = len(L) == 1 and i % 2 == 1 and bool(tree_isomorphism(L[0], fam(i)))
        print(f"T' {m} nodes: {len(cur)} trees, F on {2*m-1} nodes, lobsters {len(L)}, is (0P)^{i} 0: {ok}")
        assert ok
    nxt = {}
    for t in cur:
        for v in [v for v in t if t.degree(v) == 1]:
            s = t.copy(); a = len(s); s.add_edges_from([(v, a), (v, a+1)])
            h = nx.weisfeiler_lehman_graph_hash(s, iterations=m)
            if not any(nx.is_isomorphic(s, r) for r in nxt.get(h, [])): nxt.setdefault(h, []).append(s)
    cur = [r for l in nxt.values() for r in l]
g = nx.Graph(); nx.add_path(g, [0,17,1,16,2,15,5,9,8,11])
for p in ([1,10,4],[2,14,3],[5,13,6],[9,7,12]): nx.add_path(g, p)
assert sorted(g) == list(range(18)) and sorted(abs(a-b) for a, b in g.edges) == list(range(1, 18))
print("Figure 4.21: graceful; largest low end", max(min(e) for e in g.edges), "< smallest high end", min(max(e) for e in g.edges))
