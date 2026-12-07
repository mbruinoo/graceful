"""Referee BK: independent helpers for checking leafy/REPORT.md.

A placement with m brackets is a tuple E of length m+1, E[0] = None and
E[d] = (a, a+d) for d = 1..m, on labels 0..m, forming a tree.
Nothing here is taken from the helper's code.
"""
import itertools


def placements(m):
    """All graceful labellings of trees with m edges (labels 0..m)."""
    out = []
    E = [None] * (m + 1)
    parent = list(range(m + 1))

    def find(x):
        while parent[x] != x:
            x = parent[x]
        return x

    def rec(d):
        if d == 0:
            out.append(tuple(E))
            return
        for a in range(0, m - d + 1):
            b = a + d
            ra, rb = find(a), find(b)
            if ra == rb:
                continue
            parent[ra] = rb
            E[d] = (a, b)
            rec(d - 1)
            parent[ra] = ra
        E[d] = None

    rec(m)
    return out


def edges(E):
    return [E[d] for d in range(1, len(E))]


def adj(E):
    m = len(E) - 1
    nb = [[] for _ in range(m + 1)]
    for a, b in edges(E):
        nb[a].append(b)
        nb[b].append(a)
    return nb


def is_graceful_tree(edge_list, nverts):
    m = nverts - 1
    if len(edge_list) != m:
        return False
    lens = sorted(abs(a - b) for a, b in edge_list)
    if lens != list(range(1, m + 1)):
        return False
    parent = list(range(nverts))

    def find(x):
        while parent[x] != x:
            x = parent[x]
        return x
    for a, b in edge_list:
        ra, rb = find(a), find(b)
        if ra == rb:
            return False
        parent[ra] = rb
    return True


def to_placement(edge_list):
    m = len(edge_list)
    E = [None] * (m + 1)
    for a, b in edge_list:
        a, b = min(a, b), max(a, b)
        E[b - a] = (a, b)
    return tuple(E)


def insert(E, g, x):
    """Put a new vertex at gap g (between old labels g-1 and g), joined to old
    label x.  Returns (newE, s) if graceful, else None.  Old label y maps to
    y if y < g else y+1; new vertex gets label g."""
    m = len(E) - 1
    f = lambda y: y if y < g else y + 1
    el = [(f(a), f(b)) for a, b in edges(E)] + [(g, f(x))]
    if not is_graceful_tree(el, m + 2):
        return None
    return to_placement(el), abs(g - f(x))


def brute_insertions(E):
    m = len(E) - 1
    res = []
    for g in range(0, m + 2):
        for x in range(0, m + 1):
            r = insert(E, g, x)
            if r is not None:
                res.append((g, x, r[0], r[1]))
    return res


def delete_vertex(E, v):
    """Delete vertex v (must be a leaf) and close up labels. Return edge list."""
    f = lambda y: y if y < v else y - 1
    return [(f(a), f(b)) for a, b in edges(E) if a != v and b != v]


def removable_brute(E, v):
    m = len(E) - 1
    nb = adj(E)
    if len(nb[v]) != 1 or m < 1:
        return False
    if m == 1:
        return True  # single bracket: deleting a leaf leaves one vertex
    return is_graceful_tree(delete_vertex(E, v), m)


def removable_LR(E, v):
    m = len(E) - 1
    nb = adj(E)
    if len(nb[v]) != 1:
        return False
    r = abs(nb[v][0] - v)
    over = {d for d in range(1, m + 1) if E[d][0] < v < E[d][1]}
    return over == set(range(r + 1, m + 1))


def removable_leaves(E):
    m = len(E) - 1
    return [v for v in range(m + 1) if removable_brute(E, v)]


def crossing(E, g):
    """Lengths of brackets crossing gap g: a <= g-1 and b >= g."""
    m = len(E) - 1
    return {d for d in range(1, m + 1) if E[d][0] <= g - 1 and E[d][1] >= g}


def catalogue(E):
    """Prediction of Lemma IC: list of (g, x, r)."""
    m = len(E) - 1
    out = []
    for g in range(0, m + 2):
        C = crossing(E, g)
        r = min(C) if C else m + 1
        if C != set(range(r, m + 1)):
            continue
        if g - r >= 0:
            out.append((g, g - r, r))
        if g + r - 1 <= m:
            out.append((g, g + r - 1, r))
    return out


def gap_usable(E, g):
    m = len(E) - 1
    C = crossing(E, g)
    r = min(C) if C else m + 1
    return C == set(range(r, m + 1)), r


def is_alpha(E):
    m = len(E) - 1
    for k in range(0, m):
        if all(min(e) <= k < max(e) for e in edges(E)):
            return True
    return False


def is_chain(E):
    m = len(E) - 1
    for L in range(1, m):
        a, b = E[L]
        A, B = E[L + 1]
        if not (A <= a and b <= B):
            return False
    return True


# ---------- tree isomorphism (AHU canonical form via centres) ----------
def canon(nverts, edge_list):
    nb = [[] for _ in range(nverts)]
    for a, b in edge_list:
        nb[a].append(b)
        nb[b].append(a)
    if nverts == 1:
        return "()"
    # centres
    deg = [len(x) for x in nb]
    leaves = [v for v in range(nverts) if deg[v] <= 1]
    rem = nverts
    removed = [False] * nverts
    while rem > 2:
        new = []
        for v in leaves:
            removed[v] = True
            rem -= 1
            for w in nb[v]:
                if not removed[w]:
                    deg[w] -= 1
                    if deg[w] == 1:
                        new.append(w)
        leaves = new
    centres = [v for v in range(nverts) if not removed[v]]

    def enc(v, p):
        return "(" + "".join(sorted(enc(w, v) for w in nb[v] if w != p)) + ")"
    return min(enc(c, -1) for c in centres)


def is_caterpillar(nverts, edge_list):
    nb = [set() for _ in range(nverts)]
    for a, b in edge_list:
        nb[a].add(b)
        nb[b].add(a)
    inner = [v for v in range(nverts) if len(nb[v]) >= 2]
    if not inner:
        return True
    S = set(inner)
    # the inner vertices must induce a path
    degs = [len(nb[v] & S) for v in inner]
    if any(d > 2 for d in degs):
        return False
    # connected (inner of a tree is always connected) & a path: count edges
    e = sum(degs) // 2
    return e == len(inner) - 1


def all_trees(nverts):
    """All non-isomorphic trees on nverts vertices via networkx (if present)
    else from placements (graceful trees only)."""
    import networkx as nx
    return [list(T.edges()) for T in nx.nonisomorphic_trees(nverts)] if nverts > 1 else [[]]
