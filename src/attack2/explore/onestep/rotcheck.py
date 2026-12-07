# Independent check of experiment 1 (python + networkx trees, own labelling search).
# For each tree on n vertices and each vertex v: is there a graceful labelling (labels 1..n,
# edge lengths 1..n-1 each once) with v at label 1?  (By reflection, label 1 or n is the same question.)
# Prints the exceptions with a description; also says whether a growth placement exists with v at 1
# (README "anchor") so the two notions can be compared.
import sys, networkx as nx

def labellings_with(T, n, v, growth=False):
    """Is there a graceful labelling with lab[v]=1?  Longest edge first: length k must be placed
    on a tree edge whose labels differ by k.  Search assigns vertex labels; edges get lengths."""
    adj = {u: list(T.neighbors(u)) for u in T}
    lab = {v: 1}
    used = {1}
    # order: assign lengths n-1 down to 1. length n-1 must be {1,n}: a neighbour of v gets n.
    usedlen = set()
    edges = list(T.edges())
    def edge_ok():
        return True
    # generic backtracking over vertices in BFS order from v, checking length distinctness
    order = list(nx.bfs_tree(T, v))
    parent = {}
    for u in order[1:]:
        for w in adj[u]:
            if order.index(w) < order.index(u):
                parent[u] = w; break
    def rec(i):
        if i == len(order):
            return True
        u = order[i]; p = parent[u]
        for x in range(1, n + 1):
            if x in used: continue
            d = abs(x - lab[p])
            if d in usedlen: continue
            if growth:
                # lengths decrease away from root v (Theorem 7): parent's edge must be longer
                if p in parent and abs(lab[p] - lab[parent[p]]) <= d: continue
            lab[u] = x; used.add(x); usedlen.add(d)
            if rec(i + 1): return True
            del lab[u]; used.discard(x); usedlen.discard(d)
        return False
    return rec(1)

def describe(T, v):
    degs = sorted((d for _, d in T.degree()), reverse=True)
    br = [u for u in T if T.degree(u) >= 3]
    s = f"deg(v)={T.degree(v)}, branch vertices={len(br)}, degrees={degs}"
    if len(br) == 1:
        c = br[0]
        legs = sorted(len(nx.node_connected_component(T.subgraph(set(T) - {c}), w)) for w in T.neighbors(c))
        s += f", spider S{tuple(legs)}, dist(v,centre)={nx.shortest_path_length(T, v, c)}"
    return s

N = int(sys.argv[1])
for n in range(3, N + 1):
    bad = []
    for T in nx.nonisomorphic_trees(n):
        # orbits via rooted isomorphism classes
        seen = []
        for v in T:
            if any(nx.is_isomorphic(T, T, ) and False for _ in []): pass
        for v in T:
            if not labellings_with(T, n, v):
                bad.append((T, v, labellings_with(T, n, v, growth=True)))
    print(f"n={n}: vertices never at an end label: {len(bad)}")
    for T, v, g in bad:
        print("   ", sorted(T.edges()), "v=", v, "|", describe(T, v))
    sys.stdout.flush()
