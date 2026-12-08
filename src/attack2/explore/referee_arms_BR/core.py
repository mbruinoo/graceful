# Referee BR: own code for checking Theorem A of arms/PROOF.txt (written from the definitions only).
# A placement = dict vertex -> distinct integer label (any integers; only the order matters, ranks are
# taken), plus an edge list.  Graceful = edge lengths (in ranks) are exactly 1..m.
import itertools

def ranks(lab, verts):
    order = sorted(verts, key=lambda v: lab[v])
    return {v: i for i, v in enumerate(order)}

def is_graceful(pos, E):
    m = len(E)
    return sorted(abs(pos[a] - pos[b]) for a, b in E) == list(range(1, m + 1))

def removable_slow(pos, E, v):
    """Lemma LR straight from the definition: brackets strictly over v are exactly those longer than r."""
    deg = sum(1 for e in E if v in e)
    if deg != 1: return False
    (e,) = [e for e in E if v in e]
    r = abs(pos[e[0]] - pos[e[1]]); x = pos[v]
    for a, b in E:
        lo, hi = min(pos[a], pos[b]), max(pos[a], pos[b])
        if (lo < x < hi) != (hi - lo > r): return False
    return True

def removable_all_fast(pos, E):
    """Set of removable leaves, O(m) after sorting: v removable iff every bracket not strictly over v has
    length <= r (max over brackets with hi <= x or lo >= x) and #over(x) = m - r."""
    m = len(E); n = m + 1
    deg = {}; inc = {}
    for a, b in E:
        deg[a] = deg.get(a, 0) + 1; deg[b] = deg.get(b, 0) + 1
        inc[a] = (a, b); inc[b] = (a, b)
    pref = [0] * (n + 1)   # pref[x] = max len of bracket with hi <= x
    suf = [0] * (n + 2)    # suf[x] = max len with lo >= x
    diff = [0] * (n + 2)
    for a, b in E:
        lo, hi = min(pos[a], pos[b]), max(pos[a], pos[b]); L = hi - lo
        pref[hi] = max(pref[hi], L); suf[lo] = max(suf[lo], L)
        diff[lo + 1] += 1; diff[hi] -= 1
    for x in range(1, n): pref[x] = max(pref[x], pref[x - 1])
    for x in range(n - 2, -1, -1): suf[x] = max(suf[x], suf[x + 1])
    over = [0] * n; c = 0
    for x in range(n): c += diff[x]; over[x] = c
    out = []
    for v, d in deg.items():
        if d != 1: continue
        a, b = inc[v]; r = abs(pos[a] - pos[b]); x = pos[v]
        notmax = max(pref[x], suf[x])   # brackets with hi <= x or lo >= x (includes v's own, length r)
        if notmax <= r and over[x] == m - r: out.append(v)
    return out

def peel_greedy(lab, E, fast=True):
    """Remove removable leaves greedily (any order; diamond lemma) until one edge is left.
    Returns (buildable?, removal order, remaining edges)."""
    E = list(E); order = []
    while len(E) > 1:
        verts = {x for e in E for x in e}; pos = ranks(lab, verts)
        assert is_graceful(pos, E)
        if fast:
            R = removable_all_fast(pos, E)
        else:
            R = [v for v in verts if removable_slow(pos, E, v)]
        if not R: return False, order, E
        v = min(R, key=lambda v: lab[v])
        order.append(v); E = [e for e in E if v not in e]
    return True, order, E

def buildable_exhaustive(lab, E):
    """Search ALL removal orders (no diamond lemma) -- small cases only."""
    memo = {}
    def rec(Ef):
        if len(Ef) <= 1: return True
        if Ef in memo: return memo[Ef]
        El = list(Ef); verts = {x for e in El for x in e}; pos = ranks(lab, verts)
        res = False
        for v in verts:
            if removable_slow(pos, El, v):
                if rec(frozenset(e for e in El if v not in e)): res = True; break
        memo[Ef] = res; return res
    return rec(frozenset(E))

def is_F(lab, E, beta, s, k, c):
    """Is the tree F(beta,s,k) with centre c?"""
    adj = {}
    for a, b in E: adj.setdefault(a, set()).add(b); adj.setdefault(b, set()).add(a)
    if len(adj) != 1 + beta + k + s * k + 0 and len(adj) != beta + k + s * k + 1: return False
    if len(E) != len(adj) - 1: return False
    nb = adj[c]
    if len(nb) != beta + k: return False
    leaves = sum(1 for u in nb if len(adj[u]) == 1)
    arms = [u for u in nb if len(adj[u]) != 1]
    if leaves != beta or len(arms) != k: return False
    for u in arms:
        if len(adj[u]) != s + 1: return False
        if any(len(adj[x]) != 1 for x in adj[u] if x != c): return False
    # connectivity
    seen = {c}; st = [c]
    while st:
        x = st.pop()
        for y in adj[x]:
            if y not in seen: seen.add(y); st.append(y)
    return len(seen) == len(adj)

def recipe_core(s, k):
    """Section 2 of PROOF.txt, typed from the text: beta = 1, k = 2p+1."""
    assert k % 2 == 1
    p = (k - 1) // 2; m = (s + 1) * k + 1
    lab = {'c': 0}; E = []
    for b in range(1, p + 1): lab[('B', b)] = b; E.append(('c', ('B', b)))
    for tau in range(1, p + 2): lab[('T', tau)] = m - p - 2 + tau; E.append(('c', ('T', tau)))
    lab['x'] = m; E.append(('c', 'x'))
    for j in range(s):
        for t in range(1, k + 1):
            i = j * k + t; v = ('l', j, t); lab[v] = p + i
            arm = ('T', p + 2 - t) if t <= p + 1 else ('B', k + 1 - t)
            E.append((arm, v))
    return lab, E

def recipe_full(beta, s, k):
    """Section 3 as read: odd core, then end insertions (Theorem G).  Top insertion = new max label joined
    to the vertex at the bottom; bottom insertion = new min label joined to the vertex at the top."""
    k0 = k if k % 2 else k - 1
    lab, E = recipe_core(s, k0)
    def top(name):
        lo = min(lab, key=lambda v: lab[v]); lab[name] = max(lab.values()) + 1; E.append((lo, name))
    def bottom(name):
        hi = max(lab, key=lambda v: lab[v]); lab[name] = min(lab.values()) - 1; E.append((hi, name))
    for i in range(beta - 1): top(('X', i))
    if k % 2 == 0:
        top('u')
        for i in range(s): bottom(('U', i))
    mn = min(lab.values())
    for v in lab: lab[v] -= mn
    return lab, E
