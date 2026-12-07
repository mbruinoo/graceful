"""Referee BJ: own tree generator and graceful search, written from the definitions.

A tree on n vertices 0..n-1 is an adjacency list; m = n-1 edges.
A graceful labelling is a bijection f: V -> {0..m} with edge lengths |f(u)-f(v)| all distinct.
carry(adj, v, c) returns a graceful labelling with f(v) = c, or None (exhaustive).
"""
import sys
sys.setrecursionlimit(10000)


def canon(adj):
    """Canonical string of an unrooted tree (AHU from the centre(s))."""
    n = len(adj)
    if n == 1:
        return "()"
    deg = [len(a) for a in adj]
    leaves = [i for i in range(n) if deg[i] == 1]
    rem = n
    removed = [False] * n
    while rem > 2:
        nl = []
        for x in leaves:
            removed[x] = True
            rem -= 1
            for y in adj[x]:
                if not removed[y]:
                    deg[y] -= 1
                    if deg[y] == 1:
                        nl.append(y)
        leaves = nl
    centres = [i for i in range(n) if not removed[i]]

    def enc(x, p):
        return "(" + "".join(sorted(enc(y, x) for y in adj[x] if y != p)) + ")"
    return min(enc(c, -1) for c in centres)


def all_trees(n):
    """All non-isomorphic trees on n vertices (adjacency lists)."""
    level = {"()": [[]]}
    for k in range(2, n + 1):
        new = {}
        for adj in level.values():
            for x in range(len(adj)):
                b = [list(a) for a in adj] + [[x]]
                b[x].append(k - 1)
                c = canon(b)
                if c not in new:
                    new[c] = b
        level = new
    return list(level.values())


def carry(adj, v, c=0):
    n = len(adj)
    m = n - 1
    if c > m:
        return None
    # BFS order from v
    order = [v]
    par = {v: -1}
    for x in order:
        for y in adj[x]:
            if y not in par:
                par[y] = x
                order.append(y)
    f = [-1] * n
    usedL = [False] * (m + 1)
    usedV = [False] * (m + 1)
    f[v] = c
    usedV[c] = True

    def rec(i):
        if i == n:
            return True
        x = order[i]
        fp = f[par[x]]
        for lab in range(m + 1):
            if usedV[lab]:
                continue
            L = abs(lab - fp)
            if usedL[L]:
                continue
            usedV[lab] = usedL[L] = True
            f[x] = lab
            if rec(i + 1):
                return True
            usedV[lab] = usedL[L] = False
        f[x] = -1
        return False
    if n == 1:
        return [c] if c == 0 else None
    return list(f) if rec(1) else None


def is_graceful(adj, f):
    n = len(adj)
    m = n - 1
    if sorted(f) != list(range(m + 1)):
        return False
    Ls = set()
    for x in range(n):
        for y in adj[x]:
            if x < y:
                Ls.add(abs(f[x] - f[y]))
    return Ls == set(range(1, m + 1))


def remove_vertices(adj, S):
    """Return (adj', newindex) for the tree with vertices S removed."""
    keep = [x for x in range(len(adj)) if x not in S]
    idx = {x: i for i, x in enumerate(keep)}
    return [[idx[y] for y in adj[x] if y in idx] for x in keep], idx


def add_path(adj, v, length):
    """Hang a new path of `length` edges at v; returns (adj', list of new vertices)."""
    b = [list(a) for a in adj]
    prev = v
    new = []
    for _ in range(length):
        k = len(b)
        b.append([prev])
        b[prev].append(k)
        new.append(k)
        prev = k
    return b, new
