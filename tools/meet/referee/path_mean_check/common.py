"""Referee A's own helpers: free trees, tree shifts, exact miss counts. Standard library only."""
from functools import lru_cache
from math import factorial

def adj(n, edges):
    a = [[] for _ in range(n)]
    for u, v in edges:
        a[u].append(v); a[v].append(u)
    return a

def canon(n, edges):
    a = adj(n, edges)
    def enc(v, p):
        return "(" + "".join(sorted(enc(w, v) for w in a[v] if w != p)) + ")"
    return min(enc(r, -1) for r in range(n))

@lru_cache(None)
def trees(n):
    if n == 1: return ((),)
    seen = {}
    for t in trees(n - 1):
        for v in range(n - 1):
            e = t + ((v, n - 1),)
            seen.setdefault(canon(n, e), e)
    return tuple(seen.values())

def shifts(n, edges):
    """(x, y, Q, U, V, edges of T'), each unordered {x,y} once."""
    a = adj(n, edges)
    for x in range(n):
        stack = [[x, w] for w in a[x]]
        while stack:
            Q = stack.pop(); y = Q[-1]
            if len(a[y]) == 2:
                stack += [Q + [w] for w in a[y] if w != Q[-2]]
            if y <= x: continue
            U = [w for w in a[x] if w != Q[1]]
            V = [w for w in a[y] if w != Q[-2]]
            if U and V:
                new = [e for e in edges if not ((e[0] == y and e[1] in V) or (e[1] == y and e[0] in V))]
                yield x, y, Q, U, V, tuple(new + [(x, v) for v in V])

@lru_cache(None)
def place(parts, strands):
    """injective placements of disjoint paths (node counts `parts`) as runs of consecutive places."""
    if not parts: return 1
    k, rest = parts[0], parts[1:]
    tot = 0
    for i, L in enumerate(strands):
        for s in range(L - k + 1):
            new = strands[:i] + strands[i+1:] + (s, L - k - s)
            tot += place(rest, tuple(sorted(x for x in new if x)))
    return 2 * tot

def strands(n, d):
    return tuple(sorted(len(range(s, n, d)) for s in range(d)))

def linear_forests(n, edges):
    """{sorted component node counts: signed number of linear subforests}"""
    out = {}
    m = len(edges)
    deg = [0]*n; chosen = []
    def rec(i):
        if i == m:
            par = list(range(n))
            def f(v):
                while par[v] != v:
                    par[v] = par[par[v]]; v = par[v]
                return v
            for u, v in chosen: par[f(u)] = f(v)
            size = {}
            for v in range(n):
                if deg[v]:
                    r = f(v); size[r] = size.get(r, 0) + 1
            key = tuple(sorted(size.values(), reverse=True))
            out[key] = out.get(key, 0) + (-1)**len(chosen)
            return
        rec(i + 1)
        u, v = edges[i]
        if deg[u] < 2 and deg[v] < 2:
            deg[u] += 1; deg[v] += 1; chosen.append((u, v))
            rec(i + 1)
            deg[u] -= 1; deg[v] -= 1; chosen.pop()
    rec(0)
    return out

def miss_counts(n, edges, nplaces=None):
    """[numberings with no edge of length d, for d = 1..n-1]"""
    lf = linear_forests(n, edges)
    return [sum(c * place(k, strands(n, d)) * factorial(n - sum(k)) for k, c in lf.items() if c)
            for d in range(1, n)]
