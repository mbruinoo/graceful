# Shared helpers: placements as (m, edges) with edges a list of (a, b) label pairs.
import itertools

def is_tree(m, edges):
    p = list(range(m + 1))
    def f(x):
        while p[x] != x:
            p[x] = p[p[x]]; x = p[x]
        return x
    for a, b in edges:
        ra, rb = f(a), f(b)
        if ra == rb: return False
        p[ra] = rb
    return len(edges) == m

def graceful(m, edges):
    return sorted(abs(a - b) for a, b in edges) == list(range(1, m + 1)) and is_tree(m, edges)

def all_placements(m):
    """Every graceful tree placement on labels 0..m (choose an edge of each length)."""
    out = []
    def rec(k, edges):
        if k == 0:
            if is_tree(m, edges): out.append(list(edges))
            return
        for a in range(0, m - k + 1):
            edges.append((a, a + k)); rec(k - 1, edges); edges.pop()
    rec(m, [])
    return out

def crossing(edges, h):
    return sorted(abs(a - b) for a, b in edges if min(a, b) < h <= max(a, b))

def usable(m, edges, h):
    C = crossing(edges, h)
    r = m + 1 - len(C)
    return r if C == list(range(r, m + 1)) else None

def insert(m, edges, h, recv):
    """Insert a point at gap h joined to the vertex at old label recv; return new edge list."""
    s = lambda z: z + (z >= h)
    return [(s(a), s(b)) for a, b in edges] + [(h, s(recv))]

def remove(m, edges, x):
    s = lambda z: z - (z > x)
    return [(s(a), s(b)) for a, b in edges if x not in (a, b)]

def degree(edges, x): return sum(x in e for e in edges)

def removable(m, edges, x):
    return m >= 1 and degree(edges, x) == 1 and graceful(m - 1, remove(m, edges, x))

def core(m, edges):
    while m >= 2:
        for x in range(m + 1):
            if removable(m, edges, x):
                edges = remove(m, edges, x); m -= 1; break
        else: break
    return m, sorted(tuple(sorted(e)) for e in edges)
