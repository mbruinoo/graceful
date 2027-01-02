#!/usr/bin/env python3
"""Route C of Theorem M, W inside the long path Q: the free shift (notes/zero_middle_repair.md),
carried out on real trees and tested from the edges.

(a) every pattern of degrees 2, 3, 4 on q0..qm (qm of even degree), m <= 10, everything else of
    odd degree: some k works, the sum over W is even, and the start is a closed box
    (left 0..x, right 0..y-1 filled, places 0..x+y-1 once each).
(b) the whole opening of route C on trees with about 125 000 nodes: Q, far paths, spares paid at
    left numbers <= 0.3h.  m small, among them all m where the old shift failed, and m near ell.
"""
import itertools, random, time

def choose(degs):
    """k with q_(k-1) having a spare (k = 1: always) and an odd number of nodes of W among
    q_k, q_(k+2), ...; 0 if the sum is even already.  degs = degrees of q0..qm."""
    m = len(degs) - 1
    W = [d % 2 == 0 for d in degs]
    s = sum((k // 2 if k % 2 == 0 else sum(W) + 1 - k // 2) for k in range(m + 1) if W[k])
    if s % 2 == 0: return 0
    for k in range(1, m + 1):
        if (k == 1 or degs[k - 1] >= 3) and sum(W[k::2]) % 2: return k
    return None

class Tree:
    def __init__(s): s.adj = []
    def node(s, nb=None):
        s.adj.append([]); i = len(s.adj) - 1
        if nb is not None: s.adj[i].append(nb); s.adj[nb].append(i)
        return i

def chain(T, start, degs, spare):
    """a path whose nodes get the given degrees; leaves hang on it. start = None or the node before."""
    out = []; prev = start
    for d in degs:
        x = T.node(prev); out.append(x); prev = x
    for i, (x, d) in enumerate(zip(out, degs)):
        while len(T.adj[x]) < d:
            r = T.node(x)
            spare.setdefault(x, []).append(r)
    return out

def test(T, L, R, W, x, Y):
    """left 0..x, right 0..Y-1 used; every place below once; sum over W even; from the edges."""
    pos = {}
    for a, u in L.items(): assert u not in pos; pos[u] = ('L', a)
    for b, u in R.items(): assert u not in pos; pos[u] = ('R', b)
    assert all(a in L for a in range(x + 1)) and all(b in R for b in range(Y))
    seen = set()
    for u, (s, a) in pos.items():
        for w in T.adj[u]:
            if w in pos and u < w:
                t, b = pos[w]; assert s != t, 'two nodes of one end are joined'
                assert a + b not in seen; seen.add(a + b)
    assert all(h in seen for h in range(x + Y)), 'a place is not paid'
    N = len(T.adj) - 1
    even = {u for u in range(N + 1) if len(T.adj[u]) % 2 == 0}
    assert even == set(W) and N % 2 == (len(W) + 1) % 2
    tot = sum(a if s == 'L' else N - a for s, a in (pos[w] for w in W))
    assert tot % 2 == 0, 'odd sum'
    return max(seen) + 1

def box(Q, spare, k, upto):
    """Q on left 0, right 0, left 1, ...; just before q_k a spare of q_(k-1) takes its number."""
    L, R = {}, {}; x = y = -1
    for i in range(upto + 1):
        if i == k and k:
            r = spare[Q[k - 1]][0]
            if k % 2: y += 1; R[y] = r
            else: x += 1; L[x] = r
        if i % 2: y += 1; R[y] = Q[i]
        else: x += 1; L[x] = Q[i]
    return L, R, x, y + 1

def part_a(M):
    cnt = shifted = 0
    for m in range(0, M + 1):
        for degs in itertools.product((2, 3, 4), repeat=m + 1):
            if degs[m] % 2: continue
            k = choose(degs); assert k is not None, degs
            T = Tree(); sp = {}
            Q = chain(T, None, list(degs) + [3, 3, 1], sp)
            L, R, x, Y = box(Q, sp, k, m + 3)
            h = test(T, L, R, [Q[i] for i in range(m + 1) if degs[i] % 2 == 0], x, Y)
            assert h == x + Y and len(L) + len(R) == h + 1
            cnt += 1; shifted += k > 0
    return cnt, shifted

def part_b(degs, rng, Lam=2, ell=5200, t=12):
    """far paths of ell nodes, all of odd degree; branch nodes on even positions below ell/20."""
    T = Tree(); sp = {}
    Q = chain(T, None, list(degs) + [3] * (2 * ell - len(degs) - 1) + [3], sp)
    far = []; last = Q[-1]
    join = chain(T, None, [3] * (20 * t), {})
    # the joining path hangs at the end of Q; the far paths hang at it, 20 steps apart
    a = sp[last].pop(); T.adj[a].append(join[0]); T.adj[join[0]].append(a)
    b = T.node(a)                                         # a has degree 3 now
    w = [r for r in T.adj[join[0]] if len(T.adj[r]) == 1][0]; T.adj[w].remove(join[0]); T.adj[join[0]].remove(w); gone = w
    for j in range(t - 2):
        c = join[20 * j + 10]; leaf = [r for r in T.adj[c] if len(T.adj[r]) == 1][0]
        for _ in range(8): leaf2 = T.node(leaf); T.node(leaf); leaf = leaf2
        P = chain(T, None, [3] * ell, sp)
        r = sp[P[-1]].pop(); T.adj[r].append(leaf); T.adj[leaf].append(r); T.node(r); T.node(leaf)
        far.append(P)
    # drop the unused node 'gone' (it has no edge): give its name to the last node
    z = len(T.adj) - 1
    if gone != z:
        for u in T.adj[z]: T.adj[u] = [gone if q == z else q for q in T.adj[u]]
        T.adj[gone] = T.adj[z]
        for K in [k for k in sp if k == z]: sp[gone] = sp.pop(K)
        for K in sp: sp[K] = [gone if q == z else q for q in sp[K]]
    T.adj.pop()
    assert sum(map(len, T.adj)) == 2 * (len(T.adj) - 1)
    k = choose(degs); m = len(degs) - 1
    L, R, x, y = box(Q, sp, k, 2 * ell - 1)
    branch = {a: u for a, u in L.items() if u in set(Q[m + 1:])}
    far_on = []; pays = 0
    def separate(h):
        nonlocal pays
        for u in sorted(branch):
            if u > .3 * h: break
            g = h - u
            if g not in R and g > y and all(abs(g - q) >= Lam for q in far_on):
                R[g] = sp[branch.pop(u)][-1]; far_on.append(g); pays += 1; return
        raise AssertionError('no spare at place %d' % h)
    for P in far:
        # the state: left 0..x, right 0..y-1 used, places below x+y paid
        separate(x + y)                                   # left x+1 starts a new path
        # that raised the place by one: the first node goes on left x+1, its edge to right y
        x += 1; L[x] = P[0]; i = 0
        # from now on the place in turn is x+y
        branch[x] = P[0]
        while i < ell - 1:
            while y in R: separate(x + y); y += 1
            i += 1; R[y] = P[i]
            if i == ell - 1: y += 1; break
            i += 1; x += 1; L[x] = P[i]; y += 1
            if i <= 128 * Lam: branch[x] = P[i]
        while y in R: separate(x + y); y += 1
    hh = test(T, L, R, [Q[i] for i in range(m + 1) if degs[i] % 2 == 0], x, y)
    return pays, len(T.adj), x + y, k

if __name__ == '__main__':
    t0 = time.time()
    print('(a) m <= 10: %d patterns, each on a tree, %d of them with a shift; all sums even, all boxes closed' % part_a(10), '%.0fs' % (time.time() - t0), flush=True)
    rng = random.Random(3)
    cases = [[2] * (m + 1) for m in (2, 5, 6, 9, 10, 13, 14, 17, 18, 21, 22)] + [[2, 3, 2], [3, 3, 2], [3, 2, 2], [4, 2, 3, 2]]
    for m in (40, 400, 2600, 5199, 5199, 5199):            # long ones with an odd sum
        d = [3]
        while not choose(d): d = [rng.choice((2, 3, 4)) for _ in range(m)] + [2]
        cases.append(d)
    worst = 0; ks = []
    for d in cases:
        p, n, S, k = part_b(d, rng); worst = max(worst, p); ks.append(k)
    print('(b) %d trees of about %d nodes, S about %d: all places paid once; separate payments at most %d; k used: %s' % (len(cases), n, S, worst, ks), '%.0fs' % (time.time() - t0))
