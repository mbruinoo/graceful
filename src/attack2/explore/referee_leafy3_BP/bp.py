# Referee BP: independent primitives for checking leafy3/REPORT.md.
# A placement is (edges, names): edges = list of (a, b) label pairs, labels 0..m;
# names[label] = name of the vertex at that label (used only to track which vertex is fed).
# Nothing here is imported from leafy/leafy2/leafy3.

def is_graceful(edges):
    m = len(edges)
    lens = sorted(abs(a - b) for a, b in edges)
    return lens == list(range(1, m + 1))

def crossing(edges, g):
    """lengths of brackets crossing gap g (the slot just before old label g)."""
    return sorted(abs(a - b) for a, b in edges if min(a, b) <= g - 1 and max(a, b) >= g)

def usable(edges, g):
    """Lemma IC: return r if gap g is usable, else None (computed from scratch)."""
    m = len(edges)
    C = crossing(edges, g)
    r = m + 1 - len(C)
    if C != list(range(r, m + 1)):
        return None
    return r

def insert(edges, names, g, t, newname):
    """put a new point at gap g joined to old label t (no checks)."""
    sh = lambda x: x + 1 if x >= g else x
    E = [(sh(a), sh(b)) for a, b in edges] + [(g, sh(t))]
    N = list(names[:g]) + [newname] + list(names[g:])
    return E, N

def checked_insert(edges, names, g, side, r_claim, newname):
    """feed the receiver on `side` ('a' = left g-r, 'b' = right g+r-1) at gap g; every check from scratch.
    returns (edges, names, fed_name, new_gap)."""
    m = len(edges)
    r = usable(edges, g)
    assert r is not None, ('gap not usable', g, edges)
    assert r == r_claim, ('wrong r', g, r, r_claim)
    t = g - r if side == 'a' else g + r - 1
    assert 0 <= t <= m, ('receiver missing', g, r, side)
    fed = names[t]
    E, N = insert(edges, names, g, t, newname)
    assert is_graceful(E), ('not graceful after insert',)
    return E, N, fed, (g if side == 'a' else g + 1)

def adj(n, edges):
    nb = [[] for _ in range(n)]
    for a, b in edges:
        nb[a].append(b); nb[b].append(a)
    return nb

def canon(edges):
    """canonical string of the (unlabelled) tree: AHU encoding at the centre(s)."""
    n = len(edges) + 1
    nb = adj(n, edges)
    if n == 1: return '()'
    deg = [len(x) for x in nb]
    leaves = [v for v in range(n) if deg[v] == 1]
    rem = n; removed = [False] * n
    while rem > 2:
        nxt = []
        for v in leaves:
            removed[v] = True; rem -= 1
            for w in nb[v]:
                if not removed[w]:
                    deg[w] -= 1
                    if deg[w] == 1: nxt.append(w)
        leaves = nxt
    centres = [v for v in range(n) if not removed[v]]
    def enc(v, p):
        return '(' + ''.join(sorted(enc(w, v) for w in nb[v] if w != p)) + ')'
    import sys
    sys.setrecursionlimit(10000)
    if len(centres) == 1: return enc(centres[0], -1)
    a, b = centres
    x, y = enc(a, b), enc(b, a)
    return min(x + y, y + x)

def peel_ends(edges):
    """True iff the placement is built from one edge by end insertions only: reverse them
    (the longest bracket is (0,m); remove whichever end is a leaf; repeat)."""
    E = [tuple(sorted(e)) for e in edges]
    while len(E) > 1:
        m = len(E)
        if not is_graceful(E): return False
        if (0, m) not in E: return False
        deg0 = sum(1 for a, b in E if a == 0 or b == 0)
        degm = sum(1 for a, b in E if a == m or b == m)
        F = [e for e in E if e != (0, m)]
        if deg0 == 1:
            E = [(a - 1, b - 1) for a, b in F]
        elif degm == 1:
            E = F
        else:
            return False
    return len(E) == 1 and E[0] == (0, 1)

def star3(beta, s):
    """target tree: centre 0, beta leaves, arms with s[i] leaves."""
    E = []; k = 1
    for _ in range(beta): E.append((0, k)); k += 1
    for x in s:
        u = k; E.append((0, u)); k += 1
        for _ in range(x): E.append((u, k)); k += 1
    return E
