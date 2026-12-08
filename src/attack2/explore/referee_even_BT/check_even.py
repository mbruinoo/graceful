# Independent check of the even-k placement (k=2p) of F(beta,s,k) with c at 0.  Written from the definitions.
import sys, itertools
import numpy as np

def build(s, k):
    """beta=1 placement. returns edges list of (x,y) labels, m, and role dict."""
    p = k // 2
    m = (s + 1) * k + 1
    edges = []
    role = {}
    B = {b: b for b in range(1, p + 1)}                  # B_b at label b
    T = {t: m - p + t for t in range(1, p + 1)}          # T_tau at m-p+tau
    for b in B.values(): edges.append((0, b))
    edges.append((0, m - p))                             # centre leaf
    for t in T.values(): edges.append((0, t))
    word = [('T', p + 1 - t) for t in range(1, p + 1)] + [('B', k + 1 - t) for t in range(p + 1, k + 1)]
    pos = p + 1
    for j in range(s):
        for kind, idx in word:
            arm = T[idx] if kind == 'T' else B[idx]
            edges.append((arm, pos)); role[pos] = (kind, idx, j); pos += 1
    assert pos == p + s * k + 1
    return edges, m, role

def shape_ok(edges, beta, s, k):
    n = 1 + beta + k + k * s
    if len(edges) != n - 1: return False
    labs = sorted({x for e in edges for x in e})
    if labs != list(range(n)): return False
    adj = {v: [] for v in labs}
    for x, y in edges: adj[x].append(y); adj[y].append(x)
    seen = {0}; st = [0]
    while st:
        u = st.pop()
        for w in adj[u]:
            if w not in seen: seen.add(w); st.append(w)
    if len(seen) != n: return False
    if len(adj[0]) != beta + k: return False
    leaves0 = [v for v in adj[0] if len(adj[v]) == 1]
    arms = [v for v in adj[0] if len(adj[v]) > 1]
    if len(leaves0) != beta or len(arms) != k: return False
    for a in arms:
        if len(adj[a]) != s + 1: return False
        if any(len(adj[w]) != 1 for w in adj[a] if w != 0): return False
    return True

def graceful(edges, m):
    return sorted(abs(x - y) for x, y in edges) == list(range(1, m + 1)) and len(edges) == m

def removable_leaf_list(E):
    """E: array (m,2) lo<hi. leaves = labels of degree 1. returns list of removable leaves (LR from definition)."""
    lo, hi = E[:, 0], E[:, 1]
    ln = hi - lo
    deg = np.bincount(E.ravel())
    res = []
    for v in np.nonzero(deg == 1)[0]:
        own = np.nonzero((lo == v) | (hi == v))[0][0]
        r = ln[own]
        over = (lo < v) & (v < hi)
        longer = ln > r
        if np.array_equal(over, longer): res.append(int(v))
    return res

def remove_leaf(E, v):
    own = np.nonzero((E[:, 0] == v) | (E[:, 1] == v))[0][0]
    E = np.delete(E, own, axis=0)
    E = E - (E > v)
    return E

def peel_greedy(edges, m, order_first=None):
    E = np.array([(min(x, y), max(x, y)) for x, y in edges])
    while len(E) > 1:
        # fresh deg array size
        rl = removable_leaf_list(E)
        if not rl: return False
        E = remove_leaf(E, rl[len(rl) // 2 if False else 0])
    return True

def peel_fast(edges, m):
    # same as greedy but removes via cached candidate scan (each step first removable leaf)
    return peel_greedy(edges, m)

def top_insert(edges, m):
    # Lemma IC at gap m+1: crossing set must be empty (r=m+1); leaf hangs on label g-r = 0
    g = m + 1
    cross = [abs(x - y) for x, y in edges if min(x, y) < g <= max(x, y) or False]
    # a bracket [a,b] crosses gap g (slot before label g) iff a < g <= b ; b<=m<g so none
    assert not [1 for x, y in edges if min(x, y) < g <= max(x, y)]
    r = m + 1
    return edges + [(g - r, m + 1)], m + 1

def proof_checks(s, k):
    """conditions (i),(ii), A,L, chain, explicit order, for beta=1."""
    p = k // 2
    edges, m, role = build(s, k)
    lam = {}
    for (a, b) in edges:
        if b in role: lam[b] = abs(b - a) - p
    Bpos = sorted(x for x in role if role[x][0] == 'B')
    Tpos = sorted(x for x in role if role[x][0] == 'T')
    # (i), (ii)
    assert all(lam[Bpos[i]] < lam[Bpos[i + 1]] for i in range(len(Bpos) - 1)), 'i'
    assert all(lam[Tpos[i]] > lam[Tpos[i + 1]] for i in range(len(Tpos) - 1)), 'ii'
    # chain: I(v) = T-indices in (min(A,L), max(A,L)]
    I = {}
    for v in Bpos:
        A = sum(1 for t in Tpos if t < v)
        L = sum(1 for t in Tpos if lam[t] > lam[v])
        j = role[v][2]
        c = L - (s - 1 - j) * p
        assert A == (j + 1) * p and 0 <= c <= p, 'A/L formula'
        I[v] = set(range(min(A, L) + 1, max(A, L) + 1))
    vs = sorted(Bpos, key=lambda v: len(I[v]))
    for a, b in zip(vs, vs[1:]): assert I[a] <= I[b], 'chain'
    # explicit order, each step verified by LR from definition
    tidx = {t: i + 1 for i, t in enumerate(Tpos)}
    order = []; done = set()
    for v in vs:
        for i in sorted(I[v] - done): order.append(Tpos[i - 1])
        done |= I[v]; order.append(v)
    order += [Tpos[i - 1] for i in range(1, len(Tpos) + 1) if i not in done]
    E = np.array([(min(x, y), max(x, y)) for x, y in edges])
    cur = list(range(m + 1))  # original label -> current via rank
    alive = set(range(m + 1))
    for orig in order:
        cl = sum(1 for a in alive if a < orig)
        assert cl in removable_leaf_list(E), ('order step not removable', orig)
        E = remove_leaf(E, cl); alive.discard(orig)
    # remaining is a star at 0 with nested brackets
    assert (E[:, 0] == 0).all()
    return True

def full(beta, s, k):
    edges, m, _ = build(s, k)
    for _ in range(beta - 1): edges, m = top_insert(edges, m)
    ok = {}
    ok['graceful'] = graceful(edges, m)
    ok['shape'] = shape_ok(edges, beta, s, k)
    ok['c0'] = 0 in {x for e in edges for x in e} and sum(1 for e in edges if 0 in e) == beta + k
    ok['buildable'] = peel_greedy(edges, m)
    return ok

if __name__ == '__main__':
    bad = 0; cnt = 0
    mode = sys.argv[1] if len(sys.argv) > 1 else 'sweep'
    if mode == 'sweep':
        for k in range(2, 31, 2):
            for s in range(1, 7):
                proof_checks(s, k)
                for beta in range(1, 4):
                    ok = full(beta, s, k); cnt += 1
                    if not all(ok.values()): bad += 1; print('BAD', beta, s, k, ok)
        print('sweep cases', cnt, 'bad', bad)
    else:
        for (beta, s, k) in [(1, 1, 60), (1, 3, 50), (2, 2, 40), (1, 8, 20), (3, 1, 80), (1, 5, 36)]:
            proof_checks(s, k)
            ok = full(beta, s, k); print((beta, s, k), 'm=', (s + 1) * k + beta, ok)
