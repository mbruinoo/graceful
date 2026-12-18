# Shared tools for the reuse checks (statements taken from three preprints, re-verified here).
# Labels 0..m on a tree with m edges.  A labelled tree is a list of edges (a, b) with a < b.
import sys

def all_graceful(m):
    """Every graceful labelled tree with m edges: one edge (a, a+d) for each length d, no cycle."""
    par = list(range(m + 1))
    def find(x):
        while par[x] != x:
            x = par[x]
        return x
    edges = []
    def rec(d):
        if d == 0:
            yield list(edges)
            return
        for a in range(0, m - d + 1):
            ra, rb = find(a), find(a + d)
            if ra == rb:
                continue
            par[ra] = rb                      # no path compression, so undo is exact
            edges.append((a, a + d))
            yield from rec(d - 1)
            edges.pop()
            par[ra] = ra
    if m == 0:
        yield []
        return
    yield from rec(m)

def adjacency(edges, nv):
    adj = [[] for _ in range(nv)]
    for a, b in edges:
        adj[a].append(b); adj[b].append(a)
    return adj

def ahu(adj, r, p=-1):
    """Canonical string of the tree rooted at r."""
    return '(' + ''.join(sorted(ahu(adj, c, r) for c in adj[r] if c != p)) + ')'

def is_graceful(edges, nv):
    m = nv - 1
    if len(edges) != m:
        return False
    labs = set()
    for a, b in edges:
        labs.add(a); labs.add(b)
    if not labs <= set(range(nv)):
        return False
    if sorted(abs(a - b) for a, b in edges) != list(range(1, m + 1)):
        return False
    # connected (m edges, distinct lengths) -> check acyclic/connected
    adj = adjacency([(min(a, b), max(a, b)) for a, b in edges], nv)
    seen = {0}; st = [0]
    while st:
        x = st.pop()
        for y in adj[x]:
            if y not in seen:
                seen.add(y); st.append(y)
    return len(seen) == nv

def from_ahu(s):
    """Build an edge list (vertex 0 = root) from an AHU string."""
    edges = []; stack = []; cnt = 0
    for ch in s:
        if ch == '(':
            v = cnt; cnt += 1
            if stack:
                edges.append((stack[-1], v))
            stack.append(v)
        else:
            stack.pop()
    return edges, cnt

def rooted_forms(nmax):
    """All rooted trees on n <= nmax vertices as AHU strings, grouped by n (via networkx unrooted trees)."""
    import networkx as nx
    out = {1: {'()'}}
    for n in range(2, nmax + 1):
        S = set()
        for T in nx.nonisomorphic_trees(n):
            adj = [list(T.neighbors(v)) for v in range(n)]
            for v in range(n):
                S.add(ahu(adj, v))
        out[n] = S
    return out

def zero_table(mmax, want_witness=True):
    """For each m <= mmax: dict rooted-form-at-label-0 -> one witness labelling (edge list)."""
    tab = {}
    for m in range(0, mmax + 1):
        W = {}
        for E in all_graceful(m):
            adj = adjacency(E, m + 1)
            for r in (0, m):
                key = ahu(adj, r)
                if key not in W:
                    W[key] = E if r == 0 else [(m - b, m - a) for a, b in E]
        tab[m] = W
    return tab
