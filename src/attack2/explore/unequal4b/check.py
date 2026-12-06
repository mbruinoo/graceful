# check.py -- own check of a placement against the tree definition, independent of core.py.
def check(J, A, sizes, m, edges):
    """True, or a reason.  sizes: hub sizes wanted (as a multiset)."""
    if len(edges) != m: return "edge count"
    if sorted({v for e in edges for v in e}) != list(range(m + 1)): return "labels"
    if sorted(abs(a - b) for a, b in edges) != list(range(1, m + 1)): return "lengths"
    adj = {}
    for a, b in edges:
        adj.setdefault(a, []).append(b); adj.setdefault(b, []).append(a)
    if len(adj) != m + 1: return "vertex count"
    if len(adj[0]) != J: return "centre degree"
    got = []; seen = {0}
    for w in adj[0]:
        prev, cur = 0, w; seen.add(cur)
        for _ in range(A - 1):
            nx = [x for x in adj[cur] if x != prev]
            if len(nx) != 1: return "stem"
            prev, cur = cur, nx[0]; seen.add(cur)
        lv = [x for x in adj[cur] if x != prev]
        if any(len(adj[x]) != 1 for x in lv): return "hub leaves"
        seen.update(lv); got.append(len(lv))
    if len(seen) != m + 1: return "not this tree"
    if sorted(got) != sorted(sizes): return "sizes"
    order = sorted(edges, key=lambda e: -abs(e[0] - e[1]))
    have = {0}
    for a, b in order:                      # growth from the centre: each edge brings one new vertex
        if (a in have) == (b in have): return "growth"
        have.add(a); have.add(b)
    return True
