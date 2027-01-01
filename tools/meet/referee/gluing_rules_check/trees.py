"""Referee A: rooted trees and their labellings (written from the page's statements only)."""
from functools import lru_cache
from math import factorial

@lru_cache(None)
def rooted(n):
    """canonical rooted trees on n nodes: sorted tuple of children trees"""
    if n == 1: return ((),)
    out = set()
    def forests(left, maxkey):
        if left == 0: yield (); return
        for size in range(left, 0, -1):
            for t in rooted(size):
                key = (size, t)
                if key <= maxkey:
                    for rest in forests(left - size, key): yield (t,) + rest
    for f in forests(n - 1, (n, ())): out.add(tuple(sorted(f)))
    return tuple(sorted(out))

def size(t): return 1 + sum(size(c) for c in t)
def glue(a, b): return tuple(sorted(a + b))
def aut(t):
    r = 1
    for c in set(t): r *= factorial(t.count(c)) * aut(c) ** t.count(c)
    return r

def parents(t):
    par = [-1]
    def go(t, i):
        for c in t:
            par.append(i); go(c, len(par) - 1)
    go(t, 0)
    return par

def labellings(par, rootval, pool, lengths):
    """all f with f[root]=rootval, other nodes a bijection onto pool, edge lengths exactly the set lengths"""
    n = len(par); f = [None] * n; f[0] = rootval
    used = set(); L = set()
    want = set(lengths)
    assert len(want) == n - 1 and len(pool) == n - 1
    def go(i):
        if i == n: yield tuple(f); return
        for v in pool:
            if v in used: continue
            d = abs(v - f[par[i]])
            if d not in want or d in L: continue
            f[i] = v; used.add(v); L.add(d)
            yield from go(i + 1)
            used.discard(v); L.discard(d)
    yield from go(1)

@lru_cache(None)
def Zk_list(t, k):
    """root on -k, others on 1..m, lengths 1..m"""
    m = size(t) - 1
    return tuple(labellings(parents(t), -k, range(1, m + 1), range(1, m + 1)))

def Z_list(t): return Zk_list(t, 0)

def is_graceful(edges, nodes):
    m = len(edges)
    return (sorted(nodes.values()) == list(range(m + 1))
            and sorted(abs(nodes[a] - nodes[b]) for a, b in edges) == list(range(1, m + 1)))

def alpha_k(par, f):
    """k if every edge joins <=k to >k and the root (on 0) is low, else None"""
    es = [(f[i], f[par[i]]) for i in range(1, len(par))]
    if not es: return 0
    lo = max(min(e) for e in es); hi = min(max(e) for e in es)
    return lo if lo < hi else None
