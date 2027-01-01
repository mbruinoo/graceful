"""Shared helpers (referee A, fresh eyes). A labelling = list of edges on numbers 0..n-1."""
import itertools, random

def is_graceful(edges, nodes):
    n = len(nodes)
    if sorted(nodes) != list(range(n)) or len(edges) != n - 1: return False
    if sorted(abs(a - b) for a, b in edges) != list(range(1, n)): return False
    p = list(range(n))
    def f(x):
        while p[x] != x:
            p[x] = p[p[x]]; x = p[x]
        return x
    for a, b in edges:
        a, b = f(a), f(b)
        if a == b: return False
        p[a] = b
    return True

def graceful_trees(m):
    """every graceful labelled tree on 0..m-1"""
    L = m - 1
    p = list(range(m)); E = []
    def f(x):
        while p[x] != x: x = p[x]
        return x
    def rec(l):
        if l == 0:
            yield list(E); return
        for a in range(0, m - l):
            x, y = f(a), f(a + l)
            if x != y:
                p[x] = y; E.append((a, a + l))
                yield from rec(l - 1)
                E.pop(); p[x] = x
    yield from rec(L)

def random_graceful(m, rng):
    while True:
        p = list(range(m)); E = []
        def f(x):
            while p[x] != x:
                p[x] = p[p[x]]; x = p[x]
            return x
        for l in range(m - 1, 0, -1):
            c = [a for a in range(0, m - l) if f(a) != f(a + l)]
            if not c: break
            a = rng.choice(c); p[f(a)] = f(a + l); E.append((a, a + l))
        if len(E) == m - 1: return E
