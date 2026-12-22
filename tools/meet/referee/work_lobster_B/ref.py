"""Referee B, leafy lobster theorem.  Own code: imports nothing from src/lobster.

A spec is a list of spine nodes (K, [a1, a2, ...]): K single leaves, arms with a1, a2, ... leaves.
A labelling is (n, edges): edges are pairs of labels 0..n-1.
A ring is a labelling in which x1 has label 0, a cut t exists with every edge from below t to t or above,
and the last spine node is t-1 or t.
"""
from math import gcd
from functools import reduce

# ------------------------------------------------------------ checker, from the definition, on the bare tree
def bare(spec):
    e, n, prev = [], 0, None
    for K, arms in spec:
        x = n; n += 1
        if prev is not None: e.append((prev, x))
        prev = x
        for _ in range(K): e.append((x, n)); n += 1
        for a in arms:
            c = n; n += 1; e.append((x, c))
            for _ in range(a): e.append((c, n)); n += 1
    return n, e

def canon(n, e, memo):
    """isomorphism type of a tree (peel leaves to the centre, number the rooted types); None if not a tree"""
    if len(e) != n - 1: return None
    adj = [[] for _ in range(n)]
    for u, v in e: adj[u].append(v); adj[v].append(u)
    seen = [False]*n; seen[0] = True; st = [0]
    while st:
        for w in adj[st.pop()]:
            if not seen[w]: seen[w] = True; st.append(w)
    if not all(seen): return None
    deg = [len(a) for a in adj]; layer = [v for v in range(n) if deg[v] <= 1]; left = n
    while left > 2:
        left -= len(layer); nxt = []
        for v in layer:
            for w in adj[v]:
                deg[w] -= 1
                if deg[w] == 1: nxt.append(w)
        layer = nxt
    best = []
    for r in layer:
        order, par = [r], {r: None}
        for v in order:
            for w in adj[v]:
                if w != par[v]: par[w] = v; order.append(w)
        kids = {v: [] for v in order}; t = None
        for v in reversed(order):
            t = memo.setdefault(tuple(sorted(kids[v])), len(memo))
            if par[v] is not None: kids[par[v]].append(t)
        best.append(t)
    return tuple(sorted(best))

def graceful(n, e):
    return (len(e) == n-1 and all(0 <= u < n and 0 <= v < n for u, v in e)
            and sorted(abs(u-v) for u, v in e) == list(range(1, n)))

def alpha(e):
    return not e or max(min(p) for p in e) < min(max(p) for p in e)

def check(spec, lab, want_alpha=True):
    n, e = lab; memo = {}
    assert graceful(n, e), "not graceful"
    N, E = bare(spec)
    assert N == n and canon(n, e, memo) == canon(N, E, memo), "wrong tree"
    if want_alpha: assert alpha(e), "no cut"
    return True

# ------------------------------------------------------------ the referee's explicit constants
def gmm(spec):
    sizes = [a for _, A in spec for a in A]; g = reduce(gcd, sizes)
    return g, max(sizes)//g, len(sizes)

def enough(spec):
    g, M, m = gmm(spec); return (g+1)*(2*M*M+1)**(m-1)

def moves(spec):
    """f for arms of x1, h for arms of x2, c for arms of x3: whole numbers, multiples of g+1, balanced,
    no part of the moves balances unless the counts are proportional to all of them."""
    g, M, m = gmm(spec); R = 2*M*M+1
    A = [[a//g for a in s[1]] for s in spec] + [[]]*(3-len(spec))
    last = 2 if len(spec) == 3 else 1
    d = A[last][0]                                  # this arm's move is solved for
    names = [(0, i) for i in range(len(A[0]))] + [(k, i) for k in (1, 2) for i in range(len(A[k])) if (k, i) != (last, 0)]
    val = {nm: R**(len(names)-1-k) for k, nm in enumerate(names)}   # x1's first arm gets the top power
    s = sum(A[k][i]*v*(1 if k == 0 else -1) for (k, i), v in val.items())
    assert s > 0
    out = {nm: (g+1)*d*v for nm, v in val.items()}; out[(last, 0)] = (g+1)*s
    return [[out[(k, i)] for i in range(len(A[k]))] for k in range(3)]

def walk(spec, mv, starts, g):
    """the loops; returns the re-hangings {position: (which spine node's arm, arm number)}"""
    used = {}
    for x0 in starts:
        x = x0; left = [[a//g for a in s[1]] for s in spec] + [[]]*(3-len(spec))
        def step(k, i, sign):
            nonlocal x
            assert x not in used and x != 0, "position twice or 0"
            used[x] = (k, i); left[k][i] -= 1; x += sign*mv[k][i]
        for i in range(len(left[2])):
            while left[2][i]: assert x < 0; step(2, i, -1)
        while any(map(any, left)):
            k = 0 if x < 0 else 1
            i = next((i for i, c in enumerate(left[k]) if c), None)
            assert i is not None, "stuck"
            step(k, i, 1 if k == 0 else -1)
        assert x == x0
    assert not set(used) & (set(mv[0]) | {-h for h in mv[1]}), "on an arm centre"
    return used

def line(spec, mv, used):
    """starting line for these leaf numbers, then the re-hangings"""
    three = len(spec) == 3; S = lambda k: sum(spec[k][1]); L = lambda k: len(spec[k][1])
    q = spec[0][0] + L(0) + S(1)
    p = spec[1][0] + L(1) + S(0) + (S(2) if three else 0)
    r = spec[2][0] + L(2) if three else 0
    P = p+r+2 if three else p+1                       # label of x2
    assert min(used) >= -p and max(used) <= q and max(mv[0]) <= q and max(mv[1], default=0) <= p and max(mv[2], default=0) <= r, "too few leaves"
    e = [(0, P)]
    if three: x3 = p+1; e += [(x3, P)] + [(x3, P-c) for c in range(1, r+1)]
    for pos in list(range(-p, 0)) + list(range(1, q+1)):
        leaf = -pos if pos < 0 else P+pos
        if pos in used:
            k, i = used[pos]; at = P+mv[0][i] if k == 0 else mv[1][i] if k == 1 else P-mv[2][i]
        else: at = P if pos < 0 else 0
        e.append((leaf, at))
    n = P+q+1; return n, e, (p+1 if three else P)     # last item: label of the last spine node

def need(spec, mv, used):
    """least leaf numbers for which this walk fits"""
    S = lambda k: sum(spec[k][1]); L = lambda k: len(spec[k][1]); three = len(spec) == 3
    q = max(max(used), *mv[0]); p = max(-min(used), *(mv[1] or [0]))
    k = [q-L(0)-S(1), p-L(1)-S(0)-(S(2) if three else 0)] + ([max(mv[2])-L(2)] if three else [])
    return [max(0, z) for z in k]

def ring_explicit(spec):
    g = gmm(spec)[0]; mv = moves(spec); return line(spec, mv, walk(spec, mv, range(-g, 0), g))

def theorem2(spec):
    (K1, A), (K2, B) = spec; g = gmm(spec)[0]; m = len(A); assert m == len(B)
    u, v, w = sum(A)//g, sum(B)//g, g+1; x1more, x2more = K1-(v-m), K2-(u-m)
    assert x1more >= 0 and x2more >= 0, "below the bound"
    P = u*w+1+x2more; near = [k*w for k in range(u+1)]; far = [P+k*w for k in range(v+1)]
    e = [(0, y) for y in far] + [(y, P) for y in near[1:]]
    e += [(u*w+1+k, P) for k in range(x2more)] + [(0, far[-1]+1+k) for k in range(x1more)]
    n = f = 0
    for a, b in zip(A, B):
        for _ in range(b//g): e += [(near[u-n], far[f]+t) for t in range(1, w)]; f += 1
        for _ in range(a//g): e += [(near[u-n-1]+t, far[f]) for t in range(1, w)]; n += 1
    return P+v*w+1+x1more, e, P

def end_piece(K, A):
    """one armed node at label 0"""
    m = len(A); N = K+m+sum(A)
    if m == 1:
        a = A[0]; return N+1, [(0, a+1)] + [(i, a+1) for i in range(1, a+1)] + [(0, y) for y in range(a+2, N+1)]
    ys = [y for y in range(N, 0, -1) if y % 2 == 0][:m]; assert len(ys) == m
    e, taken, s = [(0, y) for y in ys], set(ys), 0
    for y, a in zip(ys, A):
        got = []
        while len(got) < a//2*2:
            s += 1
            if y-s in ys: continue
            got += [s, y-s]
        if a % 2: got.append(y//2)
        for l in got: assert 0 < l and l not in taken, "clash"; taken.add(l); e.append((l, y))
    return N+1, e + [(0, l) for l in range(1, N+1) if l not in taken]

def nest(rings, end=None):
    """rings from the outside in; each is (n, edges, last spine node); end = (n, edges) with its spine node at 0"""
    cur = end
    for n, e, last in reversed(rings):
        t = min(max(p) for p in e) if e else 0        # first label above the cut
        if not e: t = 1 if n == 1 else None
        if cur is None: cur = (n, e); continue
        N, E = cur; up = lambda v: v+N if v >= t else v
        flip = last >= t                              # the last spine node is above: x1 of the inner one goes low
        inner = (lambda v: v+t) if flip else (lambda v: N-1-v+t)
        cur = (n+N, [(up(a), up(b)) for a, b in e] + [(inner(a), inner(b)) for a, b in E] + [(up(last), inner(0))])
    return cur

def star(K): return K+1, [(0, i) for i in range(1, K+1)], 0
