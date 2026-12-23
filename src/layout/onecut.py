"""onecut.py N : every tree with c(T) = 1 to N nodes. A cut works iff a depth of one end (outer piece) is a slot of the other (inner piece), or by a leaf halfway. Lists the trees where none does, and compares with the list of src/jump0/stair.cpp (tables/stair*.txt)."""
import sys, re, networkx as nx
def spine(G):
    I = [x for x in G if G.degree(x) > 1]; H = G.subgraph(I)
    if any(H.degree(x) > 2 for x in I): return None
    if not I: return [min(G)]
    st = [x for x in I if H.degree(x) <= 1][0]; S = [st]
    while True:
        nx_ = [y for y in H[S[-1]] if y not in S]
        if not nx_: return S
        S.append(nx_[0])
def depths(G):
    """node -> set of depths (same-side nodes laid before it) over all zigzags of the caterpillar G; None if G is none"""
    S = spine(G)
    if S is None: return None
    D = {x: set() for x in G}
    for T in (S, S[::-1]):
        c = [0, 0]; on = set(T)
        for i, x in enumerate(T):
            D[x].add(c[i % 2]); c[i % 2] += 1; L = [y for y in G[x] if y not in on]; o = 1 - i % 2
            for y in L: D[y] |= set(range(c[o], c[o] + len(L)))
            c[o] += len(L)
    return D
def places(G):
    """yields for both directions: node -> (lowest, highest) slot in the zigzag of G that starts low"""
    S = spine(G); n = len(G)
    for T in (S, S[::-1]):
        c = [0, 0]; on = set(T); P = {}
        for i, x in enumerate(T):
            s = i % 2; d = c[s]; c[s] += 1; P[x] = (d, d) if s == 0 else (n - 1 - d,) * 2; L = [y for y in G[x] if y not in on]; o = 1 - s; a, b = c[o], c[o] + len(L) - 1
            for y in L: P[y] = (a, b) if o == 0 else (n - 1 - b, n - 1 - a)
            c[o] += len(L)
        yield P
def slots(G, x):
    """all slots x can take in a zigzag of G: both directions, started low or high"""
    n = len(G); r = set()
    for P in places(G):
        for a in range(P[x][0], P[x][1] + 1): r |= {a, n - 1 - a}
    return r
def halfway(G):
    """leaves w (true neighbour u) for which some zigzag has w as a leaf of another node z, exactly halfway between z and u"""
    out = []
    for w in [x for x in G if G.degree(x) == 1]:
        u = next(iter(G[w])); H = G.copy(); H.remove_edge(u, w)
        for z in G:
            if z in (u, w): continue
            H.add_edge(z, w)
            if spine(H) and z in spine(H):
                for P in places(H):
                    for a in range(P[w][0], P[w][1] + 1):
                        if P[z][0] <= 2 * a - P[u][0] <= P[z][1] or P[u][0] <= 2 * a - P[z][0] <= P[u][1]: out.append((w, u, z, a))
            H.remove_edge(z, w)
    return out
def key(G): return nx.weisfeiler_lehman_graph_hash(G, iterations=8)
def onecut(G):
    """None if no single cut leaves caterpillars; else list of (edge, meets)"""
    out = []
    for u, w in list(G.edges):
        G.remove_edge(u, w); A, B = [G.subgraph(c).copy() for c in nx.connected_components(G)]; G.add_edge(u, w)
        if u not in A: A, B = B, A
        a, b = depths(A), depths(B)
        if a and b: out.append(((u, w), (a[u] & slots(B, w)) | (b[w] & slots(A, u)), a[u], b[w]))
    return out
if __name__ == "__main__":
    for n in range(7, int(sys.argv[1]) + 1):
        bad = []; one = 0; kind = [0, 0]
        for G in nx.nonisomorphic_trees(n):
            if depths(G): continue
            o = onecut(G)
            if not o: continue
            one += 1
            nest = any(x[1] for x in o); kind[nest] += 1
            if not nest and not halfway(G): bad.append(G)
        try: T = [l for l in open(f"src/layout/tables/stair{n}.txt") if "extra: needed 1," in l]
        except FileNotFoundError: T = None
        s = ""
        if T is not None:
            K = {key(nx.Graph([tuple(map(int, e.split("-"))) for e in l.split(":")[-1].split()])) for l in T}; s = "; in the exhaustive list: %d, the same trees: %s" % (len(T), K == {key(G) for G in bad})
        print("n=%d: trees with c = 1: %d; by nested pieces %d, only by a leaf halfway %d, neither %d%s" % (n, one, kind[1], kind[0] - len(bad), len(bad), s), flush=True)
