"""Try explicit (search-free) rules for the stable-regime sum game.
A sum-game labelling of a tree: root edge r0-r1 (labels 0,0, on sides L and R); every other
vertex w gets a label l(w) >= 0, labels distinct within each side of the bipartition, edge
sums l(u)+l(w) = 0..J each once, and edge sums increase away from the root edge (heap).
Rule: choose an edge order (BFS or DFS from the root edge, children in a fixed order), give the
i-th edge time i, set l(new) = i - l(parent); check distinctness and l(new) >= 0.
Usage: python3 sumrules.py Nmax"""
import sys, itertools
import networkx as nx

def enc(G, v, p):
    return '(' + ''.join(sorted(enc(G, u, v) for u in G[v] if u != p)) + ')'

def order_edges(T, a, b, mode, key):
    # returns list of (parent, child) edges after the root edge
    out = []
    if mode == 'bfs':
        q = [(a, b), (b, a)]
        while q:
            nq = []
            for v, p in q:
                ch = sorted([u for u in T[v] if u != p], key=lambda u: key(u, v))
                for u in ch: out.append((v, u)); nq.append((u, v))
            q = nq
    else:  # dfs, alternating the two roots
        def rec(v, p):
            ch = sorted([u for u in T[v] if u != p], key=lambda u: key(u, v))
            for u in ch: out.append((v, u)); rec(u, v)
        rec(a, b); rec(b, a)
    return out

def check(T, a, b, edges):
    lab = {a: 0, b: 0}; side = {a: 0, b: 1}; used = [{0}, {0}]
    for i, (p, w) in enumerate(edges, start=1):
        l = i - lab[p]
        s = 1 - side[p]
        if l < 0 or l in used[s]: return False
        lab[w] = l; side[w] = s; used[s].add(l)
    # heap: times increase away from root: edge (p,w) time = lab[p]+lab[w]; need each child edge later than parent edge
    return True  # times are assigned in BFS/DFS order, which is heap-consistent automatically

if __name__ == "__main__":
    Nmax = int(sys.argv[1])
    keys = {
        'small-first': lambda u, v, T=None: 0,
    }
    for N in range(4, Nmax + 1):
        trees = list(nx.nonisomorphic_trees(N))
        res = {}
        for mode in ('bfs', 'dfs'):
            for kname in ('size-asc', 'size-desc', 'any-order'):
                ok = 0
                for T in trees:
                    sz = {}
                    def subsize(u, v):
                        if (u, v) not in sz:
                            sz[(u, v)] = 1 + sum(subsize(x, u) for x in T[u] if x != v)
                        return sz[(u, v)]
                    found = False
                    for a, b in T.edges():
                        for (x, y) in ((a, b), (b, a)):
                            if kname == 'any-order':
                                continue
                            key = (lambda u, v: (subsize(u, v), enc(T, u, v))) if kname == 'size-asc' else (lambda u, v: (-subsize(u, v), enc(T, u, v)))
                            if check(T, x, y, order_edges(T, x, y, mode, key)):
                                found = True; break
                        if found: break
                    if kname == 'any-order':
                        found = None
                    ok += bool(found)
                if kname != 'any-order':
                    res[(mode, kname)] = ok
        print(N, len(trees), res)
