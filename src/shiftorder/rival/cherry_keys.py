"""attach(X, isD): the number on the node where the 3-node end piece is joined to the rest (one value for D, two for the path)."""
def attach(X, isD):
    g = {}
    for a, b in X: g.setdefault(a, []).append(b); g.setdefault(b, []).append(a)
    if isD:
        c = [v for v in g if len(g[v]) == 3][0]; yield [x for x in g[c] if len(g[x]) > 1][0]; return
    for e in [v for v in g if len(g[v]) == 1]:
        p, v = e, g[e][0]
        for _ in range(2): p, v = v, [x for x in g[v] if x != p][0]
        yield v
