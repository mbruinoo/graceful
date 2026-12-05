"""Independent brute force for the sum game (pure Python, separate from the C++ code).
Plays every game up to n vertices directly from the rules (cells L_a, R_b; move t joins L_a, R_b with
a+b = t, exactly one present) and records, per unlabelled tree on n vertices:
  - reached at all;  - which rooted classes (T, last leaf) occur;  - which (T, v) occur with v = L_0 or R_0;
  - which (T, ordered pair of last two vertices) occur.
Then compares with all trees from networkx.   Usage: python3 brute.py n"""
import sys, warnings, networkx as nx
warnings.filterwarnings("ignore")
n = int(sys.argv[1]); q = n - 1

def rcanon(G, r, p=None):
    return '(' + ''.join(sorted(rcanon(G, u, r) for u in G[r] if u != p)) + ')'
def canon(G):
    c = nx.center(G)
    if len(c) == 1: return rcanon(G, c[0])
    a, b = c; x, y = rcanon(G, a, b), rcanon(G, b, a); return '|'.join(sorted([x, y]))
def rooted(G, r): return rcanon(G, r)                      # rooted class of (G, r)
def rooted2(G, r, s):                                         # class of (G, r, s), r != s: path-labelled
    return (rcanon(G, r), tuple(sorted(rcanon(G, u, None) for u in [])), nx.shortest_path_length(G, r, s), s_class(G, r, s))
def s_class(G, r, s):
    H = G.copy(); nx.set_node_attributes(H, 0, 'm'); H.nodes[r]['m'] = 1; H.nodes[s]['m'] = 2
    return nx.weisfeiler_lehman_graph_hash(H, node_attr='m', iterations=n)

reached = set(); lastleaf = set(); anchor = set(); last2 = {}
def play(t, cells, edges, order):
    if t == q:
        G = nx.Graph(edges); c = canon(G); reached.add(c)
        lastleaf.add((c, rooted(G, order[-1])))
        anchor.add((c, rooted(G, ('L', 0)))); anchor.add((c, rooted(G, ('R', 0))))
        if q >= 2: last2.setdefault(c, set()).add(s_class(G, order[-1], order[-2]))
        return
    for a in range(t + 1):
        L, R = ('L', a), ('R', t - a)
        if (L in cells) == (R in cells): continue
        new = R if L in cells else L
        play(t + 1, cells | {new}, edges + [(L, R)], order + [new])
play(1, frozenset({('L', 0), ('R', 0)}), [(('L', 0), ('R', 0))], [('L', 0), ('R', 0)])

trees = list(nx.nonisomorphic_trees(n))
allc = {canon(T) for T in trees}
print(f"n={n}: trees {len(allc)}, reached {len(reached & allc)}")
leaves = {(canon(T), rooted(T, u)) for T in trees for u in T if T.degree(u) == 1}
print("  (tree, leaf) classes:", len(leaves), " leaf can be last in:", len(leaves & lastleaf))
verts = {(canon(T), rooted(T, u)) for T in trees for u in T}
print("  (tree, vertex) classes:", len(verts), " vertex can be L_0:", len(verts & anchor))
bad2 = 0; badleg = 0
for T in trees:
    c = canon(T); got = last2.get(c, set())
    for u in T:
        if T.degree(u) != 1: continue
        for z in T:
            if z == u: continue
            H = T.copy(); H.remove_node(u)
            if H.degree(z) != 1: continue
            if s_class(T, u, z) not in got:
                if z in T[u]: badleg += 1
                else: bad2 += 1; print("  two-leaf failure", sorted(T.edges()), u, z)
print("  last-two failures: leg type", badleg, "(ordered pairs, not up to symmetry), two leaves of T:", bad2)
