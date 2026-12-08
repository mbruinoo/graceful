#!/usr/bin/env python3
"""Referee BU: independent checker for PROOF_even.txt (even k = 2p, F(beta,s,k), c at 0).

Everything is checked from the definitions (README section 1 and Lemma LR's statement of
'deleting v and closing its cell gives a graceful placement'): removal is done literally
(delete label v, shift labels above v down by one, recompute all lengths), never via LR or
the band lemma.  Usage:  python3 check_bu.py sweep | large | algebra
"""
import sys
from itertools import product


def build(beta, s, k):
    """Placement from PROOF_even.txt section 0 (+ section 6 top insertions).
    Returns (m, edges as list of (label,label), role dict label->name)."""
    assert k % 2 == 0 and k >= 2
    p = k // 2
    m = (s + 1) * k + 1
    role = {0: 'c'}
    for b in range(1, p + 1):
        role[b] = ('B', b)
    role[m - p] = 'centreleaf'
    for tau in range(1, p + 1):
        role[m - p + tau] = ('T', tau)
    lab = {v: x for x, v in role.items()}
    edges = [(0, b) for b in range(1, p + 1)] + [(0, m - p)] + [(0, m - p + t) for t in range(1, p + 1)]
    for j in range(s):
        for t in range(1, k + 1):
            x = p + j * k + t
            assert x not in role
            if t <= p:
                arm = ('T', p + 1 - t)
            else:
                arm = ('B', k + 1 - t)
            role[x] = ('leaf', arm, j, t)
            edges.append((lab[arm], x))
    assert sorted(role) == list(range(m + 1)), "labels not 0..m once"
    # top insertions, checked literally: gap m+1, new leaf on 0
    for _ in range(beta - 1):
        m += 1
        role[m] = 'centreleaf'
        edges.append((0, m))
        assert graceful(m, edges)
    return m, edges, role


def graceful(m, edges):
    if len(edges) != m:
        return False
    L = sorted(abs(a - b) for a, b in edges)
    return L == list(range(1, m + 1))


def is_tree(m, edges):
    par = list(range(m + 1))

    def f(x):
        while par[x] != x:
            par[x] = par[par[x]]
            x = par[x]
        return x
    for a, b in edges:
        ra, rb = f(a), f(b)
        if ra == rb:
            return False
        par[ra] = rb
    return len(edges) == m


def shape_ok(m, edges, beta, s, k):
    adj = {x: [] for x in range(m + 1)}
    for a, b in edges:
        adj[a].append(b)
        adj[b].append(a)
    if m + 1 != 1 + beta + k + k * s:
        return False
    nb = adj[0]
    leaves0 = [x for x in nb if len(adj[x]) == 1]
    arms = [x for x in nb if len(adj[x]) > 1]
    if len(leaves0) != beta or len(arms) != k:
        return False
    for a in arms:
        ch = [y for y in adj[a] if y != 0]
        if len(ch) != s or any(len(adj[y]) != 1 for y in ch):
            return False
    return True


def remove(m, edges, v):
    """Literal removal of leaf label v. Returns new (m, edges) or None if v is not a leaf
    or the result is not graceful."""
    inc = [e for e in edges if v in e]
    if len(inc) != 1:
        return None
    sh = lambda x: x - 1 if x > v else x
    ne = [(sh(a), sh(b)) for (a, b) in edges if v not in (a, b)]
    if not graceful(m - 1, ne):
        return None
    return m - 1, ne


def peel_greedy(m, edges):
    """Remove literally-removable leaves in any order down to one bracket (diamond lemma:
    order is irrelevant; failure here would mean the core is not one bracket)."""
    while m > 1:
        for v in range(m, -1, -1):
            r = remove(m, edges, v)
            if r is not None:
                m, edges = r
                break
        else:
            return False
    return True


def proof_checks(s, k):
    """beta = 1: (i),(ii), A and L counted from the placement vs the formulas, chain of I(v),
    explicit order replayed with literal removals, then the rest literally."""
    p = k // 2
    m, edges, role = build(1, s, k)
    blen = {}
    for a, b in edges:
        for x in (a, b):
            if isinstance(role[x], tuple) and role[x][0] == 'leaf':
                blen[x] = abs(a - b)
    Bs = sorted(x for x in blen if role[x][1][0] == 'B')
    Ts = sorted(x for x in blen if role[x][1][0] == 'T')
    assert len(Bs) == s * p and len(Ts) == s * p
    assert all(blen[Bs[i]] < blen[Bs[i + 1]] for i in range(len(Bs) - 1)), "(i)"
    assert all(blen[Ts[i]] > blen[Ts[i + 1]] for i in range(len(Ts) - 1)), "(ii)"
    # band lengths exactly p+1..m-q
    assert sorted(blen.values()) == list(range(p + 1, m - p)), "band lengths"
    # lambda formulas
    for x in blen:
        _, arm, j, t = role[x]
        lam = blen[x] - p
        if arm[0] == 'T':
            assert lam == (s - j) * k + 2 - 2 * t and lam % 2 == 0
            assert (s - 1 - j) * k < lam <= (s - j) * k
        else:
            assert lam == (j - 1) * k + 2 * t - 1 and lam % 2 == 1
            assert j * k < lam <= (j + 1) * k
    # I(v) directly from the pairwise definition P(v|w) (literal 'passes strictly over')
    def over(w, v):
        a, b = sorted(e for e in edges if w in e)[0]
        lo, hi = min(a, b), max(a, b)
        return lo < v < hi
    I = {}
    for v in Bs:
        _, arm, j, t = role[v]
        A = sum(1 for w in Ts if w < v)
        Lc = sum(1 for w in Ts if blen[w] > blen[v])
        assert A == (j + 1) * p, ("A", A)
        cc = Lc - (s - 1 - j) * p
        assert 0 <= cc <= p, ("c", cc)
        Iv = frozenset(i + 1 for i, w in enumerate(Ts) if over(w, v) != (blen[w] > blen[v]))
        assert Iv == frozenset(range(min(A, Lc) + 1, max(A, Lc) + 1)), "I(v) interval"
        I[v] = Iv
        # also: B-B pairs and c-edges never fail P(v|.) (literal)
        for w in Bs:
            if w != v:
                assert over(w, v) == (blen[w] > blen[v])
        for (a, b) in edges:
            if 0 in (a, b):
                y = a + b
                assert (0 < v < y) == (y > blen[v]), "c-edge on wrong side"
    order = sorted(Bs, key=lambda v: len(I[v]))
    for a in range(len(order) - 1):
        assert I[order[a]] <= I[order[a + 1]], "not a chain"
    # explicit removal order, literal removals on the shrinking placement (track labels)
    seq = []
    done = set()
    for v in order:
        for i in sorted(I[v] - done):
            seq.append(Ts[i - 1])
            done.add(i)
        seq.append(v)
    for i in range(1, len(Ts) + 1):
        if i not in done:
            seq.append(Ts[i - 1])
    cur = {x: x for x in range(m + 1)}  # original label -> current label
    mm, ee = m, edges
    for x in seq:
        r = remove(mm, ee, cur[x])
        assert r is not None, ("explicit order fails at", x)
        cx = cur[x]
        mm, ee = r
        for y in cur:
            if cur[y] is not None and cur[y] > cx:
                cur[y] -= 1
        cur[x] = None
    # remainder must be a star at 0 with p+q = 2p+1 leaves
    assert mm == 2 * p + 1 and all(0 in e for e in ee), "remainder not star at 0"
    # star peels literally: remove top label each time
    while mm > 1:
        r = remove(mm, ee, mm)
        assert r is not None
        mm, ee = r
    return True


def case(beta, s, k, greedy=True):
    m, edges, role = build(beta, s, k)
    assert m == (s + 1) * k + beta
    assert graceful(m, edges), "not graceful"
    assert is_tree(m, edges), "not a tree"
    assert shape_ok(m, edges, beta, s, k), "not F(beta,s,k)"
    assert role[0] == 'c'
    if greedy:
        assert peel_greedy(m, edges), "not buildable"
    else:
        # peel the beta-1 top leaves literally, then the beta=1 explicit order
        mm, ee = m, edges
        for _ in range(beta - 1):
            r = remove(mm, ee, mm)
            assert r is not None
            mm, ee = r
        m1, e1, _ = build(1, s, k)
        assert mm == m1 and sorted(map(tuple, map(sorted, ee))) == sorted(map(tuple, map(sorted, e1)))
    proof_checks(s, k)
    return m


def algebra(P=12, S=14):
    """Section 4 inequality, exhaustively in (p, s, j1, j2, c1, c2): the integer sets
    (min(A,L), max(A,L)] are comparable, with A=(j+1)p, L=(s-1-j)p+c, c in 0..p."""
    n = 0
    for p in range(1, P + 1):
        for s in range(1, S + 1):
            sets = []
            for j in range(s):
                for c in range(p + 1):
                    A = (j + 1) * p
                    L = (s - 1 - j) * p + c
                    sets.append(set(range(min(A, L) + 1, max(A, L) + 1)))
            for X in sets:
                for Y in sets:
                    n += 1
                    assert X <= Y or Y <= X, (p, s)
            # and the claimed D formula / iff
            for j in range(s):
                e = 2 * j + 2 - s
                for c in range(p + 1):
                    D = abs(e * p - c)
                    assert D == (e * p - c if e >= 1 else abs(e) * p + c)
    print("algebra: %d pairs comparable, p<=%d, s<=%d" % (n, P, S))


if __name__ == "__main__":
    mode = sys.argv[1] if len(sys.argv) > 1 else "sweep"
    if mode == "algebra":
        algebra()
    elif mode == "sweep":
        cnt = 0
        for beta in range(1, 5):
            for s in range(1, 7):
                for k in range(2, 17, 2):
                    case(beta, s, k, greedy=(s + 1) * k + beta <= 60)
                    cnt += 1
        print("sweep: beta 1..4, s 1..6, k 2..16 even: %d cases pass" % cnt)
    elif mode == "large":
        for beta, s, k in [(1, 1, 60), (2, 3, 40), (1, 7, 24), (5, 2, 30), (1, 12, 10), (3, 1, 100)]:
            m = case(beta, s, k, greedy=False)
            print("large: beta=%d s=%d k=%d m=%d pass" % (beta, s, k, m))
