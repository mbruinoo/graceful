"""Independent tree/growth checker for A=4 cores (Lemma 22.1 as printed in README).

A core is a list of stems; stem = (c1,c2,c3,c4, leaves, delta) where
c1,c3 are TOP coordinates, c2,c4 BOTTOM coordinates, leaves = list of
(same_side:bool, coordinate).  Hub is at the bottom (A=4 even).
"""
from collections import defaultdict


def label(coord, top, m):
    return m - coord if top else coord


def build_edges(J, core, M):
    q = len(core[0][4])
    assert M >= q
    m = J * (4 + M)
    R = M - q
    edges = []
    for (c1, c2, c3, c4, leaves, delta) in core:
        path = [0, label(c1, True, m), label(c2, False, m), label(c3, True, m), label(c4, False, m)]
        for a, b in zip(path, path[1:]):
            edges.append((a, b))
        hub = path[-1]
        for same, c in leaves:
            edges.append((hub, label(c, not same, m)))  # same side as hub (bottom) -> bottom
        for t in range(R):
            edges.append((hub, label(c4 + delta + J * t, False, m)))
    return m, edges


def check_tree(J, M, m, edges):
    """Return None if OK else a string describing the first failure."""
    # labels 0..m once: vertices are labels; need m+1 distinct vertices and m edges
    verts = set()
    for a, b in edges:
        verts.add(a); verts.add(b)
    if len(edges) != m:
        return f"edge count {len(edges)} != m={m}"
    # vertex multiplicity: every non-centre vertex must be introduced once.
    # count how many times each label is a *child* endpoint; build adjacency
    adj = defaultdict(list)
    for a, b in edges:
        adj[a].append(b); adj[b].append(a)
    if any(v < 0 or v > m for v in verts):
        return "label out of range"
    if len(verts) != m + 1 or verts != set(range(m + 1)):
        missing = sorted(set(range(m + 1)) - verts)[:5]
        return f"labels not 0..m (n verts {len(verts)}, missing {missing})"
    # lengths 1..m once
    L = sorted(abs(a - b) for a, b in edges)
    if L != list(range(1, m + 1)):
        return "lengths not 1..m once"
    # tree shape: connected, root 0 of degree J, each branch path of 3 deg-2 vertices then hub with M leaves
    seen = {0}
    stack = [0]
    parent = {0: None}
    depth = {0: 0}
    while stack:
        v = stack.pop()
        for w in adj[v]:
            if w == parent[v]:
                continue
            if w in seen:
                return "cycle"
            seen.add(w); parent[w] = v; depth[w] = depth[v] + 1; stack.append(w)
    if len(seen) != m + 1:
        return "disconnected"
    if len(adj[0]) != J:
        return "centre degree != J"
    for v in range(1, m + 1):
        d = depth[v]
        ch = len(adj[v]) - 1
        if d in (1, 2, 3):
            if ch != 1:
                return f"depth {d} vertex {v} has {ch} children"
        elif d == 4:
            if ch != M:
                return f"hub {v} has {ch} children != M"
        elif d == 5:
            if ch != 0:
                return "leaf has children"
        else:
            return "depth >5"
    # growth placement with centre 0: child edges shorter than the parent edge
    for v in range(1, m + 1):
        pl = abs(v - parent[v])
        for w in adj[v]:
            if w != parent[v] and abs(v - w) >= pl:
                return f"not decreasing at {v}->{w}"
    # literal growth: edges longest first, each attaches one fresh vertex to a placed one
    placed = {0}
    for a, b in sorted(edges, key=lambda e: -abs(e[0] - e[1])):
        if (a in placed) == (b in placed):
            return "growth order violated"
        placed.add(a); placed.add(b)
    return None


def check_core(J, core, Ms=(2, 3)):
    for M in Ms:
        m, edges = build_edges(J, core, M)
        r = check_tree(J, M, m, edges)
        if r:
            return f"M={M}: {r}"
    return None


def make_core(J, u1, b2, u3, b4, delta, leaves_per_hub):
    """arrays indexed by stem; leaves_per_hub: dict hubvalue(b4)->list of bottom coords"""
    core = []
    for j in range(J):
        core.append((u1[j], b2[j], u3[j], b4[j], [(True, x) for x in leaves_per_hub[b4[j]]], delta[j]))
    return core
