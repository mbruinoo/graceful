#!/usr/bin/env python3
"""Build the construction of Younso, hexagon 2612.01789v4, Appendices B.3 and F
(Lemma 5, "only finitely many nongraceful trees have a given skeleton"),
re-implemented from the printed description, and check every output.

Constants are REDUCED so that it runs (the paper needs D > 400kR, and size
factors 1000 and 200):
  local path operation: H >= 5(y+10) instead of 100(y+10);
  whole run: D = 3, preparation factors 8 and 4, path widths factors 6 and 20.
With D = 3 the five-strand switch cannot occur inside the tree; it is checked
on its own. So this tests the construction's identities and one end-to-end run
from a spider on 28 nodes, not the final length bookkeeping.

    python3 lemma5.py parts    # path orders, switch, local operation, returning paths
    python3 lemma5.py start    # merged start trees, up to 6.3 million nodes
    python3 lemma5.py whole    # preparation + returning paths, 17.9 million nodes, about 10 GB
    python3 lemma5.py          # all three
"""
import random, sys, itertools

# ---------- B.3: path orders with prescribed ends ----------
def order(b, d, e):
    """alternating path on classes of sizes b+d (class 0) and b (class 1),
    starting at index e of class 0; returns indices in path order.
    The printed induction, unrolled into a loop: (s, o) map local indices to global."""
    out = []; s = [1, 1]; o = [0, 0]
    def small(b, d, e):
        if 2*b+d == 1: return [0]
        if e == 0: return [i//2 for i in range(2*b+d)]
        if d == 0 and b == 2*e+1:
            return [e-(i+1)//2 for i in range(2*e+1)] + [2*e-i//2 for i in range(2*e+1)]
        return None
    def emit(seq): out.extend(o[i & 1] + s[i & 1]*v for i, v in enumerate(seq))
    while True:
        if 2*b+d > 1 and e != 0 and 2*e > b-1+d:          # reflect both classes
            o[0] += s[0]*(b+d-1); o[1] += s[1]*(b-1)
            s[0] = -s[0]; s[1] = -s[1]; e = b-1+d-e
        q = small(b, d, e)
        if q is not None:
            emit(q); return out
        p = e+1
        if d == 1 and b == 3*e+1: p += 1
        emit(order(p, 0, e))                            # first piece: depth 1 or 2
        o[0] += s[0]*p; o[1] += s[1]*p; b -= p

def check_order(b, d, e):
    s = order(b, d, e)
    a = s[0::2]; c = s[1::2]
    assert s[0] == e and s[-1] == b-1+d-e, (b, d, e, s)
    assert sorted(a) == list(range(b+d)) and sorted(c) == list(range(b)), (b, d, e)
    assert sorted(s[i]+s[i+1] for i in range(len(s)-1)) == list(range(2*b+d-1)), (b, d, e)

# ---------- seeds: alpha labelling with a tail ----------
class Seed:
    def __init__(s, lab, edges, cut, tail, base):
        s.lab, s.edges, s.cut, s.tail, s.base = lab, edges, cut, tail, base
    n = property(lambda s: len(s.lab))
    tip = property(lambda s: s.tail[-1])

class Ids:
    k = 0
    @classmethod
    def new(c, m):
        r = list(range(c.k, c.k+m)); c.k += m; return r

def check_alpha(s):
    n = s.n; c = s.cut
    assert sorted(s.lab.values()) == list(range(n))
    assert len(s.edges) == n-1
    ln = set()
    for u, v in s.edges:
        a, b = s.lab[u], s.lab[v]
        assert (a < c) != (b < c), "edge does not cross the cut"
        ln.add(abs(a-b))
    assert ln == set(range(1, n))

def complement(s):
    return Seed({v: s.n-1-r for v, r in s.lab.items()}, s.edges, s.n-s.cut, s.tail, s.base)
def invert(s):
    n, c = s.n, s.cut
    return Seed({v: (c-1-r if r < c else c+n-1-r) for v, r in s.lab.items()}, s.edges, c, s.tail, s.base)

def alpha_path(b, d, e):
    """path as (vertex list, labels), cut b"""
    seq = order(b, d, e)
    vs = Ids.new(len(seq))
    lab = {v: (b+x if i % 2 == 0 else b-1-x) for i, (v, x) in enumerate(zip(vs, seq))}
    return vs, lab

def block_join(inner_lab, inner_edges, ni, ci, px, outer_lab, outer_edges, co, po):
    x = inner_lab[px]
    assert x < ci and outer_lab[po] == co + x, "ports do not match"
    lab = {v: r+co for v, r in inner_lab.items()}
    lab.update({v: (r+ni if r >= co else r) for v, r in outer_lab.items()})
    return lab, inner_edges + outer_edges + [(px, po)], co+ci

def append(s, v, d):
    """append a path of 2v+d vertices at a low tip"""
    y = s.lab[s.tip]
    assert y < s.cut and v > (2*y if d else y)
    vs, lab = alpha_path(v, d, y)
    pe = list(zip(vs, vs[1:]))
    nl, ne, cut = block_join(s.lab, s.edges, s.n, s.cut, s.tip, lab, pe, v, vs[0])
    return Seed(nl, ne, cut, s.tail + vs, s.base)

def inv_even(s, v): return invert(append(invert(s), v, 0))

def low(s, v): return s.lab[v] < s.cut

def exchange(F, B, u, w):
    if not low(F, F.tip): F = complement(F)
    if not low(F, u):
        F = complement(append(F, 2*F.n, 1))
    if not low(B, B.tip): B = complement(B)
    if low(B, w):
        B = complement(append(B, 2*B.n, 1))
    assert low(F, F.tip) and low(F, u) and low(B, B.tip) and not low(B, w)
    f, b = F.n, B.n
    x0, y0 = F.lab[u], F.lab[F.tip]
    B = inv_even(B, b + 2*f)
    x = B.lab[w] - B.cut
    assert x >= 2*f and x - x0 > y0
    F = append(F, x - x0, 0)
    F = inv_even(F, F.n + 3*B.n)
    assert F.lab[u] == x
    y = F.lab[F.tip]; assert y >= 3*B.n
    l, h = B.cut, B.n - B.cut
    t = B.lab[B.tip]
    r, t1 = B.base, B.tail[0]
    d = abs(B.lab[r] - B.lab[t1])
    p = d + t - h + y; assert p > 2*t
    vs, lab = alpha_path(p, 1, t)
    assert lab[vs[0]] == p+t and lab[vs[-1]] == 2*p - t
    pe = list(zip(vs, vs[1:]))
    nl, ne, cut = block_join(B.lab, B.edges, B.n, B.cut, B.tip, lab, pe, p, vs[0])
    assert cut == p + l and nl[w] - cut == x
    nl, ne, cut = block_join(F.lab, F.edges, F.n, F.cut, u, nl, ne, cut, w)
    ne = [e for e in ne if set(e) != {r, t1}]
    ne.append((F.tip, vs[-1]))
    assert abs(nl[F.tip] - nl[vs[-1]]) == d + F.n
    tail = F.tail + vs[::-1] + B.tail[::-1][:-1] + [t1]
    return Seed(nl, ne, cut, tail, F.base)

def path_seed(core, tail=2):
    """path piece of `core` vertices with a tail at its last vertex"""
    n = core + tail
    b, d = n//2, n % 2
    vs, lab = alpha_path(b, d, 0)
    return Seed(lab, list(zip(vs, vs[1:])), b, vs[core:], vs[core-1]), vs[:core]

def side_seed(legs):
    """a skeleton vertex with paths of the given numbers of vertices hanging on it"""
    F, core = path_seed(1)
    root = core[0]; chains = []
    for m in legs:
        B, bc = path_seed(m)
        w = bc[-1]; bc = bc[::-1]          # w is the end where the tail sits; it joins root
        F = exchange(F, B, root, w)
        check_alpha(F)
        chains.append([root] + bc)
    assert F.base == root
    return F, root, chains

# ---------- F: the start tree ----------
def start(legs1, legs2, L1mod4, D):
    A, ra, ca = side_seed(legs1)
    B, rb, cb = side_seed(legs2)
    if (len(A.tail) + len(B.tail) + 1 - L1mod4) % 2:
        if not low(A, A.tip): A = complement(A)
        A = append(A, 2*A.n, 1)
    if not low(A, A.tip): A = complement(A)
    if not low(B, B.tip): B = complement(B)
    x, c, y, d = A.lab[A.tip], A.cut, B.lab[B.tip], B.cut
    A = invert(append(A, d+x+1, 0)); B = invert(append(B, c+y+1, 0))
    z = c + d
    assert A.lab[A.tip] == z == B.lab[B.tip]
    q = z + 1
    while True:
        b1 = len(A.tail) + len(B.tail) + 2*q + 1
        if b1 >= 2*D and b1 % 4 == L1mod4: break
        q += 1
    B2 = complement(invert(append(B, q, 0)))
    assert B2.lab[B2.tip] - B2.cut == z
    lab, edges, cut = block_join(A.lab, A.edges, A.n, A.cut, A.tip, B2.lab, B2.edges, B2.cut, B2.tip)
    S = Seed(lab, edges, cut, [A.tip], ra); check_alpha(S)
    chain1 = [ra] + A.tail + B2.tail[::-1] + [rb]
    assert len(chain1) - 1 == b1
    return lab, edges, [chain1] + ca + cb

def check_graceful(rank, edges):
    n = len(rank)
    assert len(edges) == n-1
    assert sorted(rank.values()) == list(range(n)), "labels"
    assert sorted(abs(rank[u]-rank[v]) for u, v in edges) == list(range(1, n)), "lengths"
    par = {v: v for v in rank}
    def fd(v):
        while par[v] != v: par[v] = par[par[v]]; v = par[v]
        return v
    for u, v in edges:
        a, b = fd(u), fd(v); assert a != b, "cycle"; par[a] = b

# ---------- F: the local path operation ----------
def local_op(ux, uy, x, y, H, t, A, delta, vert, edges, old=None):
    """ux, uy: the two end vertices (local index w+x, w+y, side U).
    vert(side, i) gives the vertex at local index i. old: (side of the index -1 end, its vertex, the -2 end)."""
    w = 2*H
    B = H + x - delta//2 + t
    assert (A + 2*H + y + t) % 2 == 0
    C = (A + 2*H + y + t)//2
    s = [0, A, B, C, w]
    other = {'U': 'V', 'V': 'U'}
    def block(i, enterv):                     # even order of width s[i+1]-s[i], entering side V at enterv
        lo, W = s[i], s[i+1]-s[i]
        e = enterv - lo; assert 0 <= e < W
        seq = order(W, 0, e)
        vs = [vert('V' if k % 2 == 0 else 'U', lo+z) for k, z in enumerate(seq)]
        edges.extend(zip(vs, vs[1:]))
        return lo + seq[-1]
    def step(end, h, i, j):                   # end vertex U_h, enters block i with joining sum 2 s_j - 1
        v = 2*s[j]-1-h
        edges.append((end, vert('V', v)))
        if i == 0 and delta == 2:
            exit_ = block0(v, h)
        else:
            exit_ = block(i, v)
        assert exit_ == h + s[i] + s[i+1] - 2*s[j] - (delta if i == 0 else 0)
        return vert('U', exit_), exit_
    def block0(f, h1):
        side, p1, p2 = old
        idx = [0, 1, -1, -2, 1, 2, 2, 0]
        sides = [side if k % 2 == 0 else other[side] for k in range(8)]
        vs = [p1 if z == -1 else p2 if z == -2 else vert(S, z) for S, z in zip(sides, idx)]
        for k in range(7):
            if k != 2: edges.append((vs[k], vs[k+1]))
        ends = {sides[0]: 0, sides[7]: 0}
        def extend(S, c, b):
            z = ends[S]; assert c > b-1-z
            first = vert(other[S], b + (b-1-z))
            edges.append((vert(S, z), first))
            seq = order(c, 0, b-1-z)
            vs = [vert(other[S] if k % 2 == 0 else S, b+q) for k, q in enumerate(seq)]
            edges.extend(zip(vs, vs[1:]))
            ends[S] = b + seq[-1]; assert ends[S] == z + c
        e = h1 - A - 2
        assert f > 2 and e > f+2 and e + f == A-1-delta
        extend('V', f, 3); extend('U', e, 3+f)
        assert ends == {'V': f, 'U': e}
        return e
    end, h = step(ux, w+x, 3, 4)
    end, h = step(end, h, 0, 1)
    end1, h1 = step(end, h, 2, 2)
    end2, h2 = step(uy, w+y, 1, 3)
    assert h1 == H+y-delta//2 and h2 == H+x-delta//2
    edges.append((end1, end2))

# ---------- F: preparation, returning paths ----------
def whole(rank, edges, chains, D=3, K1=(8, 4), K2=6, Ktop=20):
    a = (D-1)//2
    check_graceful(rank, edges)
    eset = {frozenset(e) for e in edges}
    nxt = [max(rank)+1]
    def new():
        nxt[0] += 1; return nxt[0]-1
    # one prepared edge per layer, all on chain 0 except as listed
    where = [j % len(chains) for j in range(a+1)]
    assert all(len(c)-1 >= 2*D for c in chains), "short chains must have length >= 2D"
    M0 = len(eset)
    Hs = []; M = M0
    for j in range(a+1):
        H = K1[j]*(M+D+10); Hs.append(H); M += 4*H
    Mfinal = M
    Nlen = None
    # widths
    l = [D-2*j for j in range(a+1)]
    w = [0]*(a+1); P = [0]*(a+1)
    def even(z): return z + (z % 2)
    for j in range(a, 0, -1):
        P[j] = sum(l[i]-1+l[i]*w[i] for i in range(j+1, a+1))
        w[j] = even((Ktop if j == a else K2)*(P[j]+Mfinal+D+10))
        if j == a: w[j] += 2*D-2; wa_max = w[j]
    P[0] = sum(l[i]-1+l[i]*w[i] for i in range(1, a+1))
    wmin = even(K2*(P[0]+Mfinal+D+10))
    base = 2*a*a + sum(l[j]*w[j] for j in range(1, a+1)) - (2*D-2)
    w0 = wmin
    for extra in range(0, 2*D, 2):
        if (base + extra + D*w0) % 2 == 0: break
    W = base + extra + D*w0            # W even
    W += W % 2
    for extra in range(0, 2*D, 2):
        if (W - base - extra) % (2*D) == 0: break
    w[a] = wa_max - (2*D-2) + extra
    w[0] = (W - 2*a*a - sum(l[j]*w[j] for j in range(1, a+1)))//D
    assert w[0] % 2 == 0 and W == 2*a*a + sum(l[j]*w[j] for j in range(a+1))
    P = [sum(l[i]-1+l[i]*w[i] for i in range(j+1, a+1)) for j in range(a+1)]
    # prepare
    prepared = [None]*(a+1); used = set()
    rank = dict(rank)
    cur = len(eset)
    chain_added = [0]*len(chains)
    for j in range(a+1):
        ci = where[j]; ch = chains[ci]
        cand = None
        for uu, vv in zip(ch, ch[1:]):
            e = frozenset((uu, vv))
            if e in eset and e not in used and abs(rank[uu]-rank[vv]) >= D:
                cand = e; break
        assert cand, "no eligible original edge"
        used.add(cand); eset.remove(cand)
        uu, vv = sorted(cand, key=lambda z: rank[z])
        x, y = rank[uu], rank[vv]
        H = Hs[j]; ww = 2*H; N1 = cur + 4*H
        later = sum(2*Hs[i] for i in range(j+1, a+1))
        lj = l[j]; rho = (-P[j] - later) % lj
        found = None
        for t in range(1, min(lj, y-x)+1):
            lo = (79*H+99)//100
            for A in range(lo, (81*H)//100):
                if (2*A - N1 - 1) % lj == 0 and (A+2*H+y+t - 2*(rho-x)) % lj == 0 and (A+y+t) % 2 == 0:
                    found = (t, A); break
            if found: break
        assert found
        t, A = found
        for v in rank: rank[v] += 2*H
        cache = {}
        def vert(S, i):
            if (S, i) not in cache:
                v = new(); cache[(S, i)] = v
                assert 0 <= i < ww
                rank[v] = i if S == 'U' else N1 - i
            return cache[(S, i)]
        es = []
        local_op(uu, vv, x, y, H, t, A, 0, vert, es)
        assert len(cache) == 2*ww
        eset.update(frozenset(e) for e in es)
        C = (A+2*H+y+t)//2
        p, q = vert('U', C+x), vert('V', 2*A-1-C-x)
        assert frozenset((p, q)) in eset
        prepared[j] = (p, q, later)
        cur = N1
        chain_added[ci] += 2*ww
    assert cur == Mfinal
    check_graceful(rank, [tuple(e) for e in eset])
    # returning paths
    N = Mfinal + 2*W
    for v in rank: rank[v] += W
    band = {}
    def bv(S, i):
        if (S, i) not in band:
            v = new(); band[(S, i)] = v
            assert 0 <= i < W
            rank[v] = i if S == 'U' else N - i
        return band[(S, i)]
    other = {'U': 'V', 'V': 'U'}
    def rung(i): eset.add(frozenset((bv('U', i), bv('V', i))))
    def advance(end, dist):
        S, i = end
        rung(i+dist)
        eset.add(frozenset((bv(S, i), bv(other[S], i+dist))))
        return (S, i+dist)
    F = 0; paths = []
    for b in range(1, a+1):
        moved = [[advance(e, 2*b-1) for e in p] for p in paths]
        rung(F); rung(F+2*b-1)
        eset.add(frozenset((bv('U', F), bv('V', F+2*b-1))))
        first = [('U', F+2*b-1), ('V', F)]
        paths = [first] + moved
        F += 2*b
        for r, p in enumerate(paths, 1):
            assert sorted(i for _, i in p) == sorted([F-r, F-(2*b+1-r)]) and p[0][0] != p[1][0]
    for j in range(a+1):
        lj = l[j]; b = a-j; G = W - P[j] - lj*w[j]
        if j:
            F2 = F + lj - 1
            assert F2 == G
            one, rest = paths[0], paths[1:]
            paths = [[advance(e, lj) for e in p] for p in rest]
            assert sorted(i for _, i in one) == [G-2*lj, G-lj]
            F = G
        assert F == G and lj == 2*b+1
        for k in range(w[j]):
            paths = [[advance(e, lj) for e in p] for p in paths]
            F += lj
        p, q, later = prepared[j]
        uu, vv = sorted((p, q), key=lambda z: rank[z])
        x, rx = divmod(rank[uu]-W + P[j], lj); y, ry = divmod(rank[vv]-W + P[j], lj)
        assert rx == 0 and ry == 0, "prepared edge has the wrong residue"
        eset.remove(frozenset((p, q)))
        H = w[j]//2
        assert H >= 5*(y+10)
        for t in range(1, y-x+1):
            A = (80*H)//100
            if (A+y+t) % 2: A += 1
            break
        es = []
        vert = lambda S, i, G=G, lj=lj: bv(S, G+lj*i)
        old = None
        if j:
            (s1, i1), (s2, i2) = sorted(one, key=lambda e: -e[1])   # local -1 then -2
            assert s1 != s2 and i1 == G-lj and i2 == G-2*lj
            old = (s1, bv(s1, i1), bv(s2, i2))
        local_op(uu, vv, x, y, H, t, A, 2 if j else 0, vert, es, old)
        eset.update(frozenset(e) for e in es)
        Rj = w[0] if j == 0 else 4*j-2 + 2*sum(w[:j]) + w[j]
        chain_added[where[j]] += 2*Rj
    assert F == W and not paths
    edges = [tuple(e) for e in eset]
    check_graceful(rank, edges)
    # skeleton: suppress degree-2 nodes and compare chain lengths with the accounting
    adj = {v: [] for v in rank}
    for u, v in edges: adj[u].append(v); adj[v].append(u)
    special = {v for v in adj if len(adj[v]) != 2}
    lengths = []
    seen = set()
    for s in special:
        for nb in adj[s]:
            prev, cur_, m = s, nb, 1
            while cur_ not in special:
                prev, cur_ = cur_, [z for z in adj[cur_] if z != prev][0]; m += 1
            if frozenset((s, cur_)) not in seen:
                seen.add(frozenset((s, cur_))); lengths.append(m)
    predicted = [len(c)-1 + chain_added[i] for i, c in enumerate(chains)]
    assert sorted(lengths) == sorted(predicted), (sorted(lengths), sorted(predicted))
    return N, len(special), sorted(lengths)

# ---------- F: the five-strand switch ----------
def check_switch():
    strands = [('U', [0,0,2,5,3,6,10,10]), ('V', [1,5,13,11]), ('V', [2,8,11,12]),
               ('V', [3,1,4,7,7,6,9,13]), ('U', [4,8,9,12,14,14])]
    normal = []
    for k, (S, _) in enumerate(strands):
        normal.append((S, [k, k, k+5, k+5, k+10, k+10]))
    def stat(st):
        used = {'U': [], 'V': []}; sums = []; ends = []
        for S, idx in st:
            o = {'U': 'V', 'V': 'U'}[S]
            sd = [S if i % 2 == 0 else o for i in range(len(idx))]
            for s, i in zip(sd, idx): used[s].append(i)
            sums += [idx[i]+idx[i+1] for i in range(len(idx)-1)]
            ends.append((S, idx[0], sd[-1], idx[-1]))
        return sorted(used['U']), sorted(used['V']), sorted(sums), ends
    assert stat(strands) == stat(normal), (stat(strands), stat(normal))
    return [(len(a[1])-len(b[1]))//2 for a, b in zip(strands, normal)]

# ---------- separate checks of the two parts of F ----------
def check_local(trials=3000, seed=2):
    """the local operation alone: every index used once, every sum in [0, 2w) once,
    plus exactly one same-side edge of difference y-x"""
    random.seed(seed)
    for _ in range(trials):
        delta = random.choice([0, 2])
        x = random.randint(0, 6); y = x + random.randint(1, 12)
        H = random.randint(5*(y+10), 9*(y+10)); w = 2*H
        t = random.randint(1, y-x)
        A = random.randint((79*H+99)//100, (81*H)//100)
        if (A+y+t) % 2: A += 1
        cache = {}; info = {}
        def vert(S, i):
            assert 0 <= i < w
            if (S, i) not in cache:
                cache[(S, i)] = (S, i)
            return (S, i)
        ux, uy = ('U', w+x), ('U', w+y)
        old = None; pre = []
        if delta:
            side = random.choice('UV'); o = {'U': 'V', 'V': 'U'}[side]
            old = (side, (side, -1), (o, -2)); pre = [(-1) + (-2)]
        es = []
        local_op(ux, uy, x, y, H, t, A, delta, vert, es, old)
        assert len(cache) == 2*w
        sums = [] ; same = []
        deg = {}
        for p, q in es:
            deg[p] = deg.get(p, 0)+1; deg[q] = deg.get(q, 0)+1
            if p[0] == q[0]: same.append(abs(p[1]-q[1]))
            else: sums.append(p[1]+q[1])
        assert same == [y-x]
        want = list(range(0, 2*w)) + ([-1] if delta else [])
        assert sorted(sums) == sorted(want), (delta, x, y, H, t, A)
        # one path from ux to uy
        if delta: es = es + [((old[1]), (old[2]))]
        adj = {}
        for p, q in es: adj.setdefault(p, []).append(q); adj.setdefault(q, []).append(p)
        prev, cur, m = None, ux, 1
        while cur != uy:
            nxt = [z for z in adj[cur] if z != prev]; assert len(nxt) == 1
            prev, cur = cur, nxt[0]; m += 1
        assert m == 2*w + 2 + (2 if delta else 0)
    return trials

def check_returning(a, widths):
    """returning paths alone; each local operation is replaced by 'use all reserved
    indices and sums'. Checks the cut rule, the end positions, F = W at the end."""
    D = 2*a+1; l = [D-2*j for j in range(a+1)]; w = widths
    W = 2*a*a + sum(l[j]*w[j] for j in range(a+1))
    P = [sum(l[i]-1+l[i]*w[i] for i in range(j+1, a+1)) for j in range(a+1)]
    used = {'U': set(), 'V': set()}; sums = []
    def take(S, i):
        assert i not in used[S] and 0 <= i < W; used[S].add(i)
    def rung(i): take('U', i); take('V', i); sums.append(2*i)
    other = {'U': 'V', 'V': 'U'}
    def advance(end, dist):
        S, i = end; rung(i+dist); sums.append(i + i + dist)
        return (S, i+dist)
    F = 0; paths = []
    for b in range(1, a+1):
        moved = [[advance(e, 2*b-1) for e in p] for p in paths]
        rung(F); rung(F+2*b-1); sums.append(2*F+2*b-1)
        paths = [[('U', F+2*b-1), ('V', F)]] + moved
        F += 2*b
        for r, p in enumerate(paths, 1):
            assert sorted(i for _, i in p) == sorted([F-r, F-(2*b+1-r)]) and p[0][0] != p[1][0]
    for j in range(a+1):
        lj = l[j]; b = a-j; G = W - P[j] - lj*w[j]
        if j:
            assert F + lj - 1 == G
            one, rest = paths[0], paths[1:]
            paths = [[advance(e, lj) for e in p] for p in rest]
            assert sorted(i for _, i in one) == [G-2*lj, G-lj] and one[0][0] != one[1][0]
            sums.append(None)  # placeholder: the sum between the two ends is spent by the local op
            sums.pop()
            F = G
        assert F == G and lj == 2*b+1
        for k in range(w[j]):
            g = G + k*lj
            paths = [[advance(e, lj) for e in p] for p in paths]
            F += lj
        for i in range(w[j]): take('U', G+lj*i); take('V', G+lj*i)
        sums += [2*G + lj*s for s in range(2*w[j])]
        if j:  # the extra sum -1 of the local op joins the absorbed path: 2G - l
            sums.append(2*G - lj)
    assert F == W and not paths
    assert used['U'] == used['V'] == set(range(W))
    assert sorted(sums) == list(range(2*W)), "sums not exactly [0, 2W)"
    return W

def small_graceful(edges, n):
    """graceful labelling by backtracking, longest length first, connected growth"""
    adj = [[] for _ in range(n)]
    for u, v in edges: adj[u].append(v); adj[v].append(u)
    lab = {}; used = set()
    steps = [0]
    def go(d, rng):
        if d == 0: return True
        steps[0] += 1
        if steps[0] > 200000: raise TimeoutError
        cand = []
        for u in list(lab):
            for v in adj[u]:
                if v in lab: continue
                for z in (lab[u]-d, lab[u]+d):
                    if 0 <= z < n and z not in used: cand.append((v, z))
        rng.shuffle(cand)
        for v, z in cand:
            lab[v] = z; used.add(z)
            if go(d-1, rng): return True
            del lab[v]; used.discard(z)
        return False
    for seed in range(10000):
        rng = random.Random(seed); lab.clear(); used.clear(); steps[0] = 0
        v = rng.randrange(n); lab[v] = 0; used.add(0)
        try:
            if go(n-1, rng): return dict(lab)
        except TimeoutError:
            pass
    raise RuntimeError("no labelling found")

def spider(legs):
    edges = []; chains = []; n = 1
    for m in legs:
        prev = 0; ch = [0]
        for _ in range(m):
            edges.append((prev, n)); prev = n; ch.append(n); n += 1
        chains.append(ch)
    return edges, chains, n

if __name__ == '__main__':
    sys.setrecursionlimit(10000)
    part = sys.argv[1] if len(sys.argv) > 1 else 'all'
    if part in ('all', 'parts'):
        cnt = 0
        for b in range(0, 150):
            for d in (0, 1):
                for e in range(b+d):
                    if d == 1 and b > 0 and 2*e == b: continue
                    if 2*b+d == 0: continue
                    check_order(b, d, e); cnt += 1
        print("B.3 path orders checked:", cnt, "(b < 150)")
        print("five-strand switch: same indices, sums, ends; unit changes", check_switch())
        print("local path operation: trials", check_local())
        random.seed(3); m = 0
        for a in range(1, 8):
            for _ in range(20):
                w = [2*random.randint(1, 12) for _ in range(a+1)]
                check_returning(a, w); m += 1
        print("returning paths, a = 1..7, random widths: runs", m)
    if part in ('all', 'start'):
        for legs1, legs2, m in [([10, 11], [10, 12], 1), ([12, 10], [11, 13], 2), ([3], [2], 3), ([1, 4], [2], 0)]:
            lab, edges, chains = start(legs1, legs2, m, 5)
            print("start tree (B.3 merges + F), legs", legs1, legs2, ": alpha labelling on", len(lab), "nodes")
    if part in ('all', 'whole'):
        edges, chains, n = spider([8, 9, 10])
        rank = small_graceful(edges, n)
        N, sk, lens = whole(rank, edges, chains, D=3)
        print("preparation + returning paths, D=3, from a spider on", n, "nodes: graceful on", N+1, "nodes; chain lengths", lens, "as the unit count predicts")
