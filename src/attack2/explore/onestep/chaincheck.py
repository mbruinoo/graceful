# Independent brute-force check of `onestep chain` for small m (own placement enumerator, networkx shapes).
import itertools, sys, networkx as nx
from networkx.algorithms.isomorphism import tree_isomorphism
def placements(m):
    out = []
    for pos in itertools.product(*[range(1, m - k + 1) for k in range(1, m)]):
        G = nx.Graph(); G.add_nodes_from(range(1, m + 1))
        G.add_edges_from((pos[k - 1], pos[k - 1] + k) for k in range(1, m))
        if nx.is_tree(G): out.append(pos)
    return out
def tree(pos):
    m = len(pos) + 1; G = nx.Graph(); G.add_nodes_from(range(1, m + 1))
    G.add_edges_from((pos[k - 1], pos[k - 1] + k) for k in range(1, m)); return G
def canon(G):
    return nx.weisfeiler_lehman_graph_hash(G, iterations=len(G))  # fine for these tiny trees; checked by iso below
def R(P, Q):
    n = len(P) + 1
    return min(sum(Q[k] != P[k] + s for k in range(n - 1)) for s in (0, 1))
def E(P, Q):
    n = len(P) + 1; qe = {frozenset((Q[k], Q[k] + k + 1)) for k in range(n)}
    best = 99
    for x in range(1, n + 2):
        f = lambda a: a + 1 if a >= x else a
        best = min(best, sum(frozenset((f(P[k]), f(P[k] + k + 1))) not in qe for k in range(n - 1)))
    return best
def contains_by_leaf(Tbig, Tsmall):
    for u in Tbig:
        if Tbig.degree(u) == 1:
            H = Tbig.copy(); H.remove_node(u)
            if nx.is_isomorphic(H, Tsmall): return True
    return False
N = int(sys.argv[1])
PL = {m: placements(m) for m in range(2, N + 1)}
for D, dist in (("R", R), ("E", E)):
    for c in (0, 1):
        reach = {2: PL[2][:]}
        line = []
        for m in range(3, N + 1):
            new = []
            for Q in PL[m]:
                TQ = tree(Q)
                if any(dist(P, Q) <= c and contains_by_leaf(TQ, tree(P)) for P in reach[m - 1]): new.append(Q)
            reach[m] = new
            shapes = []
            for Q in new:
                T = tree(Q)
                if not any(nx.is_isomorphic(T, S) for S in shapes): shapes.append(T)
            line.append(f"m={m}: {len(new)}/{len(PL[m])} pl, {len(shapes)} trees")
        print(D, c, " | ".join(line)); sys.stdout.flush()
