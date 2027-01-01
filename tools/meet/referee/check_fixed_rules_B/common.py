"""Helpers (reader B, fixed rules). A labelling of a tree = list of edges on the numbers 0..n-1."""
def is_tree(E, n):
    p = list(range(n))
    def f(x):
        while p[x] != x:
            p[x] = p[p[x]]; x = p[x]
        return x
    for a, b in E:
        a, b = f(a), f(b)
        if a == b: return False
        p[a] = b
    return len(E) == n - 1

def graceful(E, n):
    return (all(0 <= a < n and 0 <= b < n for a, b in E)
            and sorted(abs(a - b) for a, b in E) == list(range(1, n)) and is_tree(E, n))

def all_graceful(m):
    """every graceful tree on 0..m-1, one position chosen for each length, longest first"""
    p = list(range(m)); E = []
    def f(x):
        while p[x] != x: x = p[x]
        return x
    def rec(l):
        if l == 0:
            yield list(E); return
        for a in range(m - l):
            x, y = f(a), f(a + l)
            if x != y:
                p[x] = y; E.append((a, a + l))
                yield from rec(l - 1)
                E.pop(); p[x] = x
    yield from rec(m - 1)

def exceptional(m, P, Q):
    """the exceptional list of Lemma 1 (pairs given as (low, high), different lengths)"""
    L = m - 1
    S = {P, Q}
    for e in range(1, L):
        if S == {(0, e), (e, L)}: return True
    return S == {(0, 1), (1, L - 1)} or S == {(1, L - 1), (L - 1, L)}

def pairs_of(m):
    return [(a, b) for a in range(m) for b in range(a + 1, m)]
