# Own code of the fresh reader. Trees up to isomorphism by adding leaves; counts of one-to-one maps.

def code(adj):
    n = len(adj)
    def enc(v, p):
        return "(" + "".join(sorted(enc(w, v) for w in adj[v] if w != p)) + ")"
    return min(enc(v, -1) for v in range(n))

def trees(nmax):
    """dict n -> list of adjacency lists, all trees on n nodes."""
    out = {1: [[[]]]}
    for n in range(2, nmax + 1):
        seen = {}
        for a in out[n - 1]:
            for v in range(n - 1):
                b = [list(x) for x in a] + [[v]]
                b[v].append(n - 1)
                seen.setdefault(code(b), b)
        out[n] = list(seen.values())
    return out

def from_edges(m, edges):
    a = [[] for _ in range(m)]
    for x, y in edges:
        a[x].append(y); a[y].append(x)
    return a

def count(K, T):
    """one-to-one maps of the tree K into T sending edges to edges"""
    order, par, st = [0], {0: None}, [0]
    while st:
        v = st.pop()
        for w in K[v]:
            if w not in par:
                par[w] = v; order.append(w); st.append(w)
    assert len(order) == len(K)
    img, used = {}, set()
    def rec(i):
        if i == len(order):
            return 1
        v = order[i]
        s = 0
        for t in (range(len(T)) if par[v] is None else T[img[par[v]]]):
            if t not in used:
                img[v] = t; used.add(t)
                s += rec(i + 1)
                used.discard(t)
        return s
    return rec(0)

def path(n):
    return from_edges(n, [(i, i + 1) for i in range(n - 1)])
