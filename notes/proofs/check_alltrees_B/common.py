"""Groups, trees and the two definitions, checked straight from the definitions (standard library)."""
import itertools, random
from collections import Counter

class G:
    """Z_{d1} x ... x Z_{dg}; elements are 0..k-1, mixed radix, 0 is the identity."""
    def __init__(s, ds):
        s.ds = tuple(ds)
        s.el = list(itertools.product(*[range(d) for d in ds]))
        s.k = len(s.el)
        ix = {e: i for i, e in enumerate(s.el)}
        s.neg = [ix[tuple((-a) % d for a, d in zip(e, s.ds))] for e in s.el]
        s.tab = [[ix[tuple((a + b) % d for a, b, d in zip(e, f, s.ds))] for f in s.el] for e in s.el]
    def add(s, a, b): return s.tab[a][b]
    def name(s): return "x".join("Z%d" % d for d in s.ds)

def flat(vals, k):
    c = Counter(vals)
    m = [c[a] for a in range(k)]
    return max(m) - min(m) <= 1

def cordial(g, edges, x):
    return flat(x, g.k) and flat([g.add(x[a], x[b]) for a, b in edges], g.k)

def colours(n, edges):
    adj = [[] for _ in range(n)]
    for a, b in edges:
        adj[a].append(b); adj[b].append(a)
    col = [None] * n
    col[0] = 0
    st = [0]
    while st:
        u = st.pop()
        for v in adj[u]:
            if col[v] is None:
                col[v] = 1 - col[u]; st.append(v)
    return col, adj

def gracious(k, edges, x, col):
    """nodes: residues as often as 0..m; values top-minus-bottom: as often as 1..m (top = colour 0)."""
    m = len(edges)
    if Counter(x) != Counter(i % k for i in range(m + 1)):
        return False
    vals = [(x[a] - x[b]) % k if col[a] == 0 else (x[b] - x[a]) % k for a, b in edges]
    return Counter(vals) == Counter(i % k for i in range(1, m + 1))

def caterpillar(hs):
    s = len(hs)
    edges = [(i, i + 1) for i in range(s - 1)]
    n = s
    for i, h in enumerate(hs):
        for _ in range(h):
            edges.append((i, n)); n += 1
    return n, edges

def wanted(n, k):
    """N: flat, total n, the larger counts at 0, 1, ..., r-1."""
    q, r = divmod(n, k)
    return [q + (a < r) for a in range(k)]
