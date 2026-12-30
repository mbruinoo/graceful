# Reader B's check of ../long_arms_16_B_30dec.md.  Written from that file (and page eight reader B's §§2-3 for the
# joining rule and the passage to nodes). No program of the writer, of referee A or of an earlier reader is imported.
# Borrowed: the piece labeller ../check_long_arms_8_B/oracle.cpp, which only proposes; whole trees are tested here.
#   python3 check.py rough N SEED | controls | real CASE
# A branch:  E(n)  end stretch;  J(X, Y, w)  junction, parent stretch w;  L(S, B, w)  lopsided junction, small S.
import sys, os, random, subprocess
from fractions import Fraction as F

class E:
    def __init__(s, n): s.n = F(n); s.kind = 'E'; s.h = 0
class J:
    def __init__(s, X, Y, w): s.X, s.Y, s.w = X, Y, F(w); s.n = X.n + Y.n + s.w; s.kind = 'J'; s.h = 1 + max(X.h, Y.h)
class L:
    def __init__(s, S, B, w): s.S, s.B, s.w = S, B, F(w); s.n = S.n + B.n + s.w; s.kind = 'L'; s.h = 1 + B.h
    sig = property(lambda s: s.S.n + s.w)

def isstack(T): return T.kind == 'E' or (T.kind == 'J' and T.X.kind == 'E' and T.Y.kind == 'E') or (T.kind == 'L' and isstack(T.B))
def isB(T): return (T.kind == 'J' and isstack(T.X) and isstack(T.Y)) or (T.kind == 'L' and isB(T.B))

# ---------- unions of closed intervals ----------
def norm(I):
    out = []
    for a, b in sorted((a, b) for a, b in I if a <= b):
        if out and a <= out[-1][1]: out[-1][1] = max(out[-1][1], b)
        else: out.append([a, b])
    return [tuple(p) for p in out]
def inter(I, K):
    out = []; i = j = 0
    while i < len(I) and j < len(K):
        a = max(I[i][0], K[j][0]); b = min(I[i][1], K[j][1])
        if a <= b: out.append((a, b))
        if I[i][1] < K[j][1]: i += 1
        else: j += 1
    return out
shift = lambda I, c: [(a + c, b + c) for a, b in I]
mirr = lambda I, c: [(c - b, c - a) for a, b in reversed(I)]          # {c - x}
has = lambda I, x: any(a <= x <= b for a, b in I)
length = lambda I: sum((b - a for a, b in I), F(0))

# ---------- a rough labelling: blocks on a line, one edge per boundary ----------
_id = [0]
class Bl:
    def __init__(s, n, src, j=False): _id[0] += 1; s.i = _id[0]; s.n = F(n); s.src = src; s.j = j
class R:                                    # line: blocks bottom to top; edges: [block below the boundary, end, end]
    def __init__(s, line, edges, root): s.line, s.edges, s.root = line, edges, root     # root = (block, endname)
# an end = (block, kind, endname): kind 'bot' 'top' 'free' 'j'; endname 'near' (towards the root) or 'far'

def whole(T, tag):
    A = Bl(T.n, (tag, 0)); return R([A], [], (A, 'near'))
def low(n, t, tag):                          # two pieces, root piece A = t below the rest
    A = Bl(t, (tag, 0)); C = Bl(n - t, (tag, 1))
    return R([A, C], [[A, (A, 'bot', 'far'), (C, 'free', 'near')]], (A, 'near'))
def three(n, t, M, tag):                     # from the bottom p2, p0, p1
    p0 = Bl(M, (tag, 0)); p1 = Bl(n - t, (tag, 1)); p2 = Bl(t - M, (tag, 2))
    return R([p2, p0, p1], [[p0, (p0, 'bot', 'far'), (p1, 'free', 'near')],
                            [p2, (p1, 'bot', 'far'), (p2, 'free', 'near')]], (p0, 'near'))

def join(P, Fl, w, above, tag):              # page eight: u and R above P's root block; F's line above or below
    A, an = P.root; u = Bl(0, None, True); Rr = Bl(w, (tag, 0)); Fb, fn = Fl.root
    i = P.line.index(A)
    pl = P.line[:i+1] + [u, Rr] + P.line[i+1:]
    es = [[Rr if b is A else b, x, y] for b, x, y in P.edges]
    es += [[A, (A, 'top', an), (u, 'j', 'j')], [u, (u, 'j', 'j'), (Rr, 'bot', 'far')]]
    fr = (Fb, 'free', fn)
    if above: line = pl + Fl.line; es += [[pl[-1], (u, 'j', 'j'), fr]]
    else: line = Fl.line + pl; es += [[Fl.line[-1], (u, 'j', 'j'), fr]]
    return R(line, es + Fl.edges, (Rr, 'near'))

def inside(B, S, t, w, tag, rtag):           # A, u, R, C just above R_B; B's root set free in R_B
    RB, rn = B.root; i = B.line.index(RB)
    A = Bl(t, (tag, 0)); u = Bl(0, None, True); Rr = Bl(w, (rtag, 0)); C = Bl(S.n - t, (tag, 1))
    line = B.line[:i+1] + [A, u, Rr, C] + B.line[i+1:]
    es = [[C if b is RB else b, x, y] for b, x, y in B.edges]
    es += [[RB, (RB, 'free', rn), (u, 'j', 'j')], [A, (A, 'top', 'near'), (u, 'j', 'j')],
           [u, (u, 'j', 'j'), (Rr, 'bot', 'far')], [Rr, (A, 'bot', 'far'), (C, 'free', 'near')]]
    return R(line, es, (Rr, 'near'))

def upside(B, S, w, tag, rtag, spoil=False):  # reverse B; S (one block), u, R just below R_B
    flip = {'bot': 'top', 'top': 'bot', 'free': 'free', 'j': 'j'}
    if spoil: flip = {k: k for k in flip}
    line = B.line[::-1]
    above = {id(b): B.line[B.line.index(b) + 1] for b, _, _ in B.edges}      # the old upper neighbour is now below
    es = [[above[id(b)], (x[0], flip[x[1]], x[2]), (y[0], flip[y[1]], y[2])] for b, x, y in B.edges]
    RB, rn = B.root; i = line.index(RB)
    Sb = Bl(S.n, (tag, 0)); u = Bl(0, None, True); Rr = Bl(w, (rtag, 0))
    below = line[i-1] if i else None
    es = [[b, x, y] for b, x, y in es]
    line = line[:i] + [Sb, u, Rr] + line[i:]
    es += [[Sb, (Sb, 'top', 'near'), (u, 'j', 'j')], [u, (u, 'j', 'j'), (Rr, 'bot', 'far')],
           [Rr, (u, 'j', 'j'), (RB, 'free', rn)]]
    return R(line, es, (Rr, 'near'))

def verify(l, z, m, mu, room):
    """one edge per boundary, halfway, (a)-(d), the room, root at z. Raises AssertionError."""
    idx = {b.i: k for k, b in enumerate(l.line)}; lo = []; p = F(0)
    for b in l.line: lo.append(p); p += b.n
    pos = lambda e: lo[idx[e[0].i]] + (e[0].n if e[1] == 'top' else 0)
    A, an = l.root; iA = idx[A.i]; top = lo[iA] + A.n
    assert top == z, 'root at %s not %s' % (float(top), float(z))
    assert len(l.edges) == len(l.line) - 1
    seen = set(); ends = {}
    for below, x, y in l.edges:
        k = idx[below.i]; assert k < len(l.line) - 1 and k not in seen; seen.add(k); bd = lo[k] + below.n
        a, b = idx[x[0].i], idx[y[0].i]; assert (a <= k) != (b <= k), 'does not cross'
        if 'free' in (x[1], y[1]):
            assert not (x[1] == y[1] == 'free')
            pin, fr = (x, y) if y[1] == 'free' else (y, x)
            fp = 2*bd - pos(pin); f = idx[fr[0].i]; lf, hf = lo[f], lo[f] + fr[0].n
            assert lf + m <= fp <= hf - m, '(d)'
            if (a <= iA) != (b <= iA):                        # crosses the gap above the root's block
                if bd >= top: assert fp + room <= hf - m, 'room up'
                else: assert fp - room >= lf + m, 'room down'
        else:
            assert pos(x) + pos(y) == 2*bd, 'not halfway'
            assert (x[1] == 'j' or y[1] == 'j') and abs(a - b) == 1, '(b)'
            assert not ((a <= iA) != (b <= iA)), '(a)'
        for e in (x, y):
            if not e[0].j:
                d = ends.setdefault(e[0].i, {}); assert e[2] not in d, 'end used twice'; d[e[2]] = e[1]
    d = ends.setdefault(A.i, {}); assert an not in d; d[an] = 'top'
    for b in l.line:
        if b.j: continue
        assert b.n >= mu, 'short piece'
        t = sorted(ends.get(b.i, {}).values())
        assert t.count('free') <= 1 and t not in (['bot', 'bot'], ['top', 'top']), '(c)'

# ---------- the sets and the rows of the proof ----------
class World:
    vfac = 8                                  # an end stretch as big side: its root piece is 1.4 vfac w (real trees: 2)
    mfac = F(7, 5)                            # end-stretch root piece / parent below (2 for real trees: parents grow only 3x)
    def __init__(s, T, mu, toppar=0, m0=None):
        s.T = T; s.mu = F(mu); s.margin = {}; s.room = {}; s.tag = {}; s.memo = {}
        s.walk(T, F(0) if m0 is None else F(m0), F(0), 'T')
    def walk(s, T, above, room, tag):
        """margin m = mu + parent stretches above; room = the sum of sigma over the lopsided junctions above"""
        s.margin[id(T)] = s.mu + above; s.room[id(T)] = room; s.tag[id(T)] = tag
        if T.kind == 'J': s.walk(T.X, above + T.w, room, tag + 'x'); s.walk(T.Y, above + T.w, room, tag + 'y')
        if T.kind == 'L': s.walk(T.S, above + T.w, room, tag + 's'); s.walk(T.B, above + T.w, room + T.sig, tag + 'b')
    def par(s, B, w):                        # length v of the root block used by 'inside'
        return B.w if B.kind != 'E' else s.vfac*w

    def stretch(s, X, v):
        """the two shapes of an end stretch below a join with parent stretch v: low, three"""
        m, r, n = s.margin[id(X)], s.room[id(X)], X.n; M = s.mfac*v
        return M, [(M, (n - M - r)/2)], [(3*M + r, n - 2*M - r)]
    def Eset(s, X, v):
        M, a, b = s.stretch(X, v); return norm(a + b + [(X.n, X.n)])
    def Ebuild(s, X, v, t):
        M, a, b = s.stretch(X, v); tag = s.tag[id(X)]
        if t == X.n: return whole(X, tag)
        if has(a, t): return low(X.n, t, tag)
        if has(b, t): return three(X.n, t, M, tag)
    # first branch: root on top with room; second branch: root free
    def Pset(s, P, v): return s.Eset(P, v) if P.kind == 'E' else s.G(P)
    def Pbuild(s, P, v, t): return s.Ebuild(P, v, t) if P.kind == 'E' else s.build(P, t)
    def Fset(s, Fb, above, room):
        """the places x of Fb's line at which its root can be free"""
        if Fb.kind == 'E':
            m = s.margin[id(Fb)]; return norm([(m, Fb.n - m - (room if above else 0))])
        return inter(shift(s.G(Fb), -Fb.w/2), [(F(0), Fb.n)]) if not above or room == 0 else []
    def Fbuild(s, Fb, x):
        if Fb.kind == 'E': l = whole(Fb, s.tag[id(Fb)]); return l
        l = s.build(Fb, x + Fb.w/2)
        if l is None: return None
        A, an = l.root                       # move the root's point to the middle of R (it is on no edge of Fb)
        return R(l.line, l.edges, (A, an))

    def joinrow(s, T, P, Fb, above):
        """z-set of page eight's join with P first"""
        r = s.room[id(T)]; X = s.Fset(Fb, above, r)
        if above: ts = inter(s.Pset(P, T.w), mirr(X, P.n + T.w)); return shift(ts, T.w), ts
        ts = inter(s.Pset(P, T.w), mirr(X, Fb.n)); return shift(ts, Fb.n + T.w), ts
    def rows(s, T):
        """list of (name, z-set, builder)"""
        out = []
        if T.kind == 'J':
            core2 = T.X.kind == 'E' and T.Y.kind == 'E'
            below_only = isB(T) and not core2 and s.room[id(T)] > 0
            for P, Q in ((T.X, T.Y), (T.Y, T.X)):
                for above in (True, False):
                    if above and (below_only or (Q.kind != 'E' and s.room[id(T)] > 0)): continue
                    zs, ts = s.joinrow(T, P, Q, above)
                    off = T.w if above else Q.n + T.w
                    def bld(z, P=P, Q=Q, above=above, off=off):
                        t = z - off; x = P.n + T.w - t if above else Q.n - t
                        a = s.Pbuild(P, T.w, t); b = s.Fbuild(Q, x)
                        if a and b: return join(a, b, T.w, above, s.tag[id(T)])
                    out.append(('P%s%s' % ('x' if P is T.X else 'y', '+' if above else '-'), zs, bld))
        if T.kind == 'L':
            B, S, w = T.B, T.S, T.w; v = s.par(B, w); t = v/2; r = s.room[id(T)]
            if B.kind == 'E':
                M, a, b = s.stretch(B, v); zB = norm(a + b)
                def bB(z, B=B, v=v): return s.Ebuild(B, v, z)
            else:
                zB = s.G(B)
                def bB(z, B=B): return s.build(B, z)
            def bin_(z, t=t, bB=bB):
                l = bB(z - t - w)
                if l: return inside(l, S, t, w, s.tag[id(S)], s.tag[id(T)])
            out.append(('inside', shift(zB, t + w), bin_))
            if r == 0 and B.kind != 'E' and isB(B):
                def bup(z, bB=bB):
                    l = bB(B.n + S.n + w - z)
                    if l: return upside(l, S, w, s.tag[id(S)], s.tag[id(T)])
                out.append(('upside', mirr(zB, B.n + S.n + w), bup))
        return out
    def G(s, T):
        if T.kind == 'E': return s.Eset(T, F(0))
        if id(T) not in s.memo: s.memo[id(T)] = norm([p for _, zs, _ in s.rows(T) for p in zs])
        return s.memo[id(T)]
    def build(s, T, z, pick=None):
        for name, zs, bld in s.rows(T):
            if (pick is None or name == pick) and has(zs, z):
                l = bld(z)
                if l:
                    if T.kind != 'E': s.last = name
                    return l
    def check(s, T, z, pick=None):
        l = s.build(T, z, pick)
        if l is None: return False
        verify(l, z, s.margin[id(T)], s.mu, s.room[id(T)]); return True

# ---------- rough runs at the theorem's sizes ----------
def make(rng, H, half, top=False):
    """a tree with the theorem's ratios: parents grow 8x (or more) downward, small stretches grow 2x (or 8x) downward,
       the smallest parent is 1, S <= l0/(c 8^H), l0 the shortest unmarked end stretch"""
    shape = None
    def stack(d):                            # d lopsided levels over a core
        core = rng.choice(('E', 'J', 'J'))
        t = ('E',) if core == 'E' else ('J', ('E',), ('E',))
        for _ in range(d): t = ('L', t)
        return t
    def cls_B(d, k): 
        t = ('J', stack(k), stack(rng.randrange(k + 1)))
        for _ in range(d): t = ('L', t)
        return t
    return stack, cls_B

def height(t): return 0 if t[0] == 'E' else 1 + max(height(u) for u in t[1:])

def sizes(rng, shape, H, step, c, extreme, common=None):
    """lengths for a shape: ('E',), ('J',a,b), ('L',b), ('U',a,b) unmarked junction of anything"""
    W = lambda d: F(8)**(d + 1)              # parent stretch at depth d (root junction depth 0): 8x longer each step down
    def lops(t): return (0 if t[0] == 'E' else max(lops(u) for u in t[1:])) + (t[0] == 'L')
    big = rng.choice((1, 10**6)) if extreme else 1
    Wmax = W(H - 1)
    S0 = 100*F(8)**H*Wmax*rng.choice((1, 3, big))         # the smallest small stretch
    Smax = S0*F(step)**max(lops(shape) - 1, 0)
    l0 = c*F(8)**H*Smax*rng.choice((1, 7, big))
    if common: Wmax, S0, Smax, l0 = common
    def go(t, d, inner):
        if t[0] == 'E': return E(l0*F(rng.choice((10, 10, 17, 29)), 10))
        if t[0] == 'L':
            B = go(t[1], d + 1, False); k = lops(t[1])
            return L(E(S0*F(step)**max(lops(shape) - 1 - k, 0)), B, W(d))
        X = go(t[1], d + 1, False); Y = go(t[2], d + 1, False)
        for _ in range(60):                               # balance the two branches: at most 2.9 apart
            a, b = (X, Y) if X.n >= Y.n else (Y, X)
            if a.n <= F(29, 10)*b.n: return J(X, Y, W(d))
            grow(b, a.n/F(rng.choice((10, 20, 29)), 10) - b.n)
            X, Y = rebuild(X), rebuild(Y)
        raise RuntimeError('cannot balance')
    def grow(T, by):
        while T.kind != 'E': T = T.B if T.kind == 'L' else (T.X if T.X.n <= T.Y.n else T.Y)
        T.n += by
    def rebuild(T):
        if T.kind == 'J': return J(rebuild(T.X), rebuild(T.Y), T.w)
        if T.kind == 'L': return L(T.S, rebuild(T.B), T.w)
        return T
    return go(shape, 0, False), Smax, l0, Wmax

def walk_all(T):
    yield T
    if T.kind == 'J': yield from walk_all(T.X); yield from walk_all(T.Y)
    if T.kind == 'L': yield from walk_all(T.B)

def bounds_ok(world, T, Smax, W, stats):
    """the length bounds of the proof, on the exact sets"""
    Sig = lambda Q: (Q.sig + Sig(Q.B)) if Q.kind == 'L' else F(0)
    for Q in walk_all(T):
        if Q.kind == 'E': continue
        lost = Q.n - length(inter(world.G(Q), [(F(0), Q.n)]))
        r = world.room[id(Q)]
        if isstack(Q):
            bound = 3*r + 4*Sig(Q) + 34*W; key = 'stack'
        elif Q.kind == 'L' and isB(Q) and r == 0:
            bound = 80*Smax; key = 'lop over B'
        else: continue
        assert lost <= bound, 'bound broken %s %s %s' % (key, float(lost), float(bound))
        stats[key] = max(stats.get(key, 0), float(lost/Smax))

def rand_stack(rng, k):
    t = ('E',) if rng.random() < .4 else ('J', ('E',), ('E',))
    for _ in range(k): t = ('L', t)
    return t
def rand_shape(rng, maxk):
    if rng.random() < .25: return rand_stack(rng, rng.randrange(1, maxk + 1))
    t = ('J', rand_stack(rng, rng.randrange(maxk)), rand_stack(rng, rng.randrange(maxk)))
    for _ in range(rng.randrange(1, 3)): t = ('L', t)
    if rng.random() < .4: t = ('J', t, ('E',) if rng.random() < .5 else t)     # an ordinary junction above
    return t

def sample(rng, I, k):
    pts = [p for iv in I for p in iv]
    for a, b in I: pts.append((a + b)/2)
    if len(pts) > k: pts = rng.sample(pts, k)
    for _ in range(k):
        a, b = rng.choice(I); pts.append(a + (b - a)*F(rng.randrange(10**9), 10**9))
    return pts

def rough(N, seed):
    rng = random.Random(seed); stats = {}; built = 0; rows = {}; deepest = 0
    for it in range(N):
        shape = rand_shape(rng, 4 if it % 5 == 0 else 3); H = height(shape)
        step = rng.choice((2, 2, 8, 10**4)); c = 100
        T, Smax, l0, W = sizes(rng, shape, H, step, c, True)
        world = World(T, F(8, 20))
        deepest = max(deepest, T.h)
        bounds_ok(world, T, Smax, W, stats)
        whole_lost = T.n - length(world.G(T))
        assert whole_lost <= F(8)**T.h*80*Smax, 'whole tree bound'
        stats['whole, share of l0'] = max(stats.get('whole, share of l0', 0), float(whole_lost/l0))
        for Q in walk_all(T):
            if Q.kind == 'E': continue
            for z in sample(rng, world.G(Q), 6 if Q is not T else 40):
                assert world.check(Q, z), 'no row for a place of the set'
                built += 1; rows[world.last] = rows.get(world.last, 0) + 1
    print('rough seed %d: %d trees up to height %d, %d places built and verified; rows %s' % (seed, N, deepest, built, rows))
    print('  largest lost length / largest small stretch:', {k: round(v, 3) for k, v in stats.items()})

def fails(f):
    try: return f() is False
    except AssertionError: return True

def controls():
    rng = random.Random(5); ok = True
    def say(name, k, n):
        nonlocal ok; print('control, %s: %d of %d failed, as required' % (name, k, n)); ok &= k == n and n > 0
    shape = ('L', ('J', ('L', ('J', ('E',), ('E',))), ('L', ('E',))))
    T, Smax, l0, W = sizes(rng, shape, height(shape), 2, 100, False); w = World(T, F(8, 20))
    ups = dict((n, z) for n, z, b in w.rows(T))['upside']
    pts = sample(rng, ups, 30)
    k = 0
    for z in pts:
        l = w.build(T, z, 'upside'); i, j = rng.sample(range(len(l.edges)), 2)
        l.edges[i][0], l.edges[j][0] = l.edges[j][0], l.edges[i][0]
        k += fails(lambda: verify(l, z, w.margin[id(T)], w.mu, 0))
    say('two edges exchange boundaries', k, len(pts))
    k = 0
    for z in pts:
        l = w.build(T.B, T.B.n + T.S.n + T.w - z)
        k += fails(lambda: verify(upside(l, T.S, T.w, 's', 'r', spoil=True), z, w.margin[id(T)], w.mu, 0))
    say('upside down without swapping the rims', k, len(pts))
    k = n = 0
    for z in sample(rng, w.G(T.B), 60):
        l = w.build(T.B, z)
        try: verify(l, z, w.margin[id(T.B)], w.mu, 3*l0)
        except AssertionError: k += 1
        n += 1
    say('far more room asked than the stretches have', k, n)
    # the upside-down row is needed: without it a balanced big side loses a fixed share
    lost = T.n - length(w.rows(T)[0][1]); print('  inside row alone over a balanced big side loses %.2f of the tree;'
        ' both rows lose %.6f' % (float(lost/T.n), float((T.n - length(w.G(T)))/T.n)))
    ok &= lost > T.n/10
    # three levels of junctions above the end stretches on the big side: the two rows are not enough
    q = ('J', ('J', ('E',), ('E',)), ('J', ('E',), ('E',)))
    for name, shape in (('two levels', ('L', q)), ('three levels', ('L', ('J', q, q)))):
        T, Smax, l0, W = sizes(random.Random(1), shape, height(shape), 2, 100, False); w = World(T, F(8, 20))
        B = T.B; zs = w.G(B) if name == 'two levels' else None
        if name == 'two levels': got = w.G(T)
        else:
            zs = norm([p for P, Q in ((B.X, B.Y), (B.Y, B.X)) for p in shift(inter(w.G(P), mirr(w.Fset(Q, False, 0), Q.n)), Q.n + B.w)])
            got = norm(shift(zs, B.w/2 + T.w) + mirr(zs, B.n + T.S.n + T.w))
        share = float((T.n - length(got))/T.n)
        print('  %s of junctions on the big side: share of places lost %.4f' % (name, share))
        ok &= (share < .01) if name == 'two levels' else (share > .2)
    return ok

# ---------- the top node: P = the smallest branch; the line is F3's, then P's with u on its root block, then F2's ----------
def top_worlds(T, mu):
    br = sorted(T, key=lambda t: t.n); ws = [World(t, mu) for t in br]
    for k, w in enumerate(ws):
        for key in list(w.tag): w.tag[key] = str(k) + w.tag[key]
    return ws, {}

def top_line(T, ws, mu, rng):
    P, F2, F3 = sorted(T, key=lambda t: t.n)
    def single(t):                           # P one stretch: page eight's two pieces, low or high, or whole
        m, n = ws[0].margin[id(P)], P.n
        if t == n: return whole(P, ws[0].tag[id(P)])
        if m <= t <= (n - m)/2: return low(n, t, ws[0].tag[id(P)])
        if (n + m)/2 <= t <= n - m:
            A = Bl(t, (ws[0].tag[id(P)], 0)); C = Bl(n - t, (ws[0].tag[id(P)], 1))
            return R([A, C], [[A, (C, 'top', 'near'), (A, 'free', 'far')]], (A, 'near'))
    if P.kind == 'E':
        m = ws[0].margin[id(P)]; PS = [(m, (P.n - m)/2), ((P.n + m)/2, P.n - m), (P.n, P.n)]
    else: PS = ws[0].G(P)
    good = inter(inter(PS, mirr(ws[1].Fset(F2, False, 0), P.n)), mirr(ws[2].Fset(F3, False, 0), F3.n))
    good = inter(good, [(F(0), P.n)])
    share = length(good)/P.n
    for attempt in range(200):
        a, b = rng.choice(good); t = a + (b - a)*F(rng.randrange(1, 10**6), 10**6)
        if not has(good, t): continue
        lp = single(t) if P.kind == 'E' else ws[0].build(P, t); l2 = ws[1].Fbuild(F2, P.n - t); l3 = ws[2].Fbuild(F3, F3.n - t)
        if lp and l2 and l3: break
    else: raise RuntimeError('no place at the top node: share %s, parts %s' % (float(share), (bool(lp), bool(l2), bool(l3), P.kind, F2.kind, F3.kind)))
    A, an = lp.root; u = Bl(0, None, True); i = lp.line.index(A)
    mid = lp.line[:i+1] + [u] + lp.line[i+1:]
    es = [[u if b is A else b, x, y] for b, x, y in lp.edges]
    es += [[A, (A, 'top', an), (u, 'j', 'j')], [l3.line[-1], (u, 'j', 'j'), (l3.root[0], 'free', l3.root[1])],
           [mid[-1], (u, 'j', 'j'), (l2.root[0], 'free', l2.root[1])]]
    l = R(l3.line + mid + l2.line, es + l2.edges + l3.edges, (u, 'j'))
    lo = {}; p = F(0)
    for b in l.line: lo[b.i] = p; p += b.n
    pos = lambda e: lo[e[0].i] + (e[0].n if e[1] == 'top' else 0)
    assert sorted(l.line.index(e[0]) for e in l.edges) == list(range(len(l.line) - 1))
    for bb, x, y in l.edges:
        bd = lo[bb.i] + bb.n
        if 'free' in (x[1], y[1]):
            a_, f = (x, y) if y[1] == 'free' else (y, x); fp = 2*bd - pos(a_)
            assert lo[f[0].i] + mu <= fp <= lo[f[0].i] + f[0].n - mu, '(d) at the top node'
        else: assert pos(x) + pos(y) == 2*bd, 'not halfway at the top node'
    ends = {}
    for bb, x, y in l.edges:
        for e in (x, y):
            if not e[0].j: ends.setdefault(e[0].i, []).append(e[1])
    for v in ends.values(): assert v.count('free') <= 1 and sorted(v) not in (['bot', 'bot'], ['top', 'top']), '(c)'
    return l, share

def rough_top(N, seed):
    """three branches at theorem sizes: one shared scale, S <= l0/(300 8^H)"""
    rng = random.Random(seed); worst = 1
    for it in range(N):
        shapes = [rand_shape(rng, 3) for _ in range(3)]
        if it % 3 == 0: shapes[0] = ('E',)
        H = max(height(t) for t in shapes) or 1
        step = rng.choice((2, 8))
        trees = []; st = rng.getstate()
        def lops(t): return 0 if t[0] == 'E' else max(lops(u) for u in t[1:]) + (t[0] == 'L')
        k = max(lops(t) for t in shapes)
        Wmax = F(8)**H; S0 = 100*F(8)**H*Wmax; Smax = S0*F(step)**max(k - 1, 0); l0 = 300*F(8)**H*Smax
        for t in shapes: trees.append(sizes(rng, t, H, step, 300, False, (Wmax, S0, Smax, l0))[0])
        ws, _ = top_worlds(trees, F(8, 20))
        l, share = top_line(tuple(trees), ws, F(8, 20), rng); worst = min(worst, share)
    print('top node seed %d: %d triples built at theorem sizes; least share of good places on the smallest branch %.3f' % (seed, N, float(worst)))
    assert worst > 0

# ---------- whole trees: page eight's passage from lengths to nodes, written anew ----------
OWN = (1, 1, 2, 3); OTH = (0, 1, 1, 1)
def word(nodes, rng):
    """a random stretch of about that many nodes with condition 5 (e = 1); letter x has x + 1 nodes"""
    w = []; d = 0; tot = 0
    while tot < nodes:
        for c in rng.sample(range(4), 4):
            nd = d + (1 if len(w) % 2 == 0 else -1)*(OWN[c] - OTH[c]); t = w[-14:] + [c]
            if abs(nd) > 1 or t[-3:] == [0, 0, 0]: continue
            if len(t) == 15 and (all(x in (1, 3) for x in t) or (set(t) <= {0, 2} and all(a != b for a, b in zip(t, t[1:])))): continue
            break
        else: c = 1; nd = d
        w.append(c); d = nd; tot += c + 1
    return w
def cnt(w): return sum(c + 1 for c in w)

PROC = None
def ask(w, p, q):
    global PROC
    if PROC is None: PROC = subprocess.Popen([os.environ['ORACLE']], stdin=subprocess.PIPE, stdout=subprocess.PIPE, text=True)
    PROC.stdin.write('%s %d %d\n' % (''.join(map(str, w)), p, q)); PROC.stdin.flush()
    r = PROC.stdout.readline().split()
    return None if r[0] == 'FAIL' else [int(t) for t in r]

def assemble(l, words, spoil=None):
    """cut the words at letters, stack the pieces, give the end nodes places, label, test from the definition"""
    parts = {}
    for b in l.line:
        if not b.j: parts.setdefault(b.src[0], {})[b.src[1]] = b
    piece = {}
    for tag, P in parts.items():              # part 0 holds the root end of the word, then 1, then 2
        w = words[tag]; pre = [0]
        for c in w: pre.append(pre[-1] + c + 1)
        cut = [0]; t = F(0)
        for k in range(len(P) - 1):
            t += P[k].n; cut.append(min(range(len(pre)), key=lambda i: abs(pre[i] - t)))
        cut.append(len(w))
        for k in range(len(P)): piece[P[k].i] = w[cut[k]:cut[k+1]]
    E_ = []; n = 0; first = []; size = []; end = {}
    for b in l.line:
        first.append(n)
        if b.j: end[(b.i, 'j')] = n; n += 1; size.append(1); continue
        start = n; spine = []
        for c in piece[b.i]:                  # spine node, then what it carries, in the order the labeller uses
            v = n; n += 1
            if spine: E_.append((spine[-1], v))
            spine.append(v)
            if c:
                u = n; n += 1; E_.append((v, u))
                for _ in range(c - 1): E_.append((u, n)); n += 1
        end[(b.i, 'near')] = spine[0]; end[(b.i, 'far')] = spine[-1]; size.append(n - start)
    node = lambda e: end[(e[0].i, 'j' if e[1] == 'j' else e[2])]
    for _, x, y in l.edges: E_.append((node(x), node(y)))
    adj = [[] for _ in range(n)]
    for a, b in E_: adj[a].append(b); adj[b].append(a)
    col = [-1]*n; col[0] = 0; stack = [0]; seen = 1
    while stack:
        v = stack.pop()
        for u in adj[v]:
            if col[u] < 0: col[u] = 1 - col[v]; stack.append(u); seen += 1
            else: assert col[u] != col[v]
    assert seen == n and len(E_) == n - 1 and max(map(len, adj)) <= 3, 'not a tree of maximum degree 3'
    idx = {b.i: k for k, b in enumerate(l.line)}
    below = [[0, 0]]
    for k, b in enumerate(l.line):
        c1 = sum(col[first[k]:first[k] + size[k]])
        below.append([below[-1][0] + size[k] - c1, below[-1][1] + c1])
    mine = lambda b, c: below[idx[b.i] + 1][c] - below[idx[b.i]][c]          # nodes of colour c in block b
    place = {}
    def put(v, p): assert place.setdefault(v, p) == p, 'two places for one end'
    for num, (bb, x, y) in enumerate(l.edges):
        M = sum(below[idx[bb.i] + 1])
        if 'free' not in (x[1], y[1]):
            for e in (x, y): put(node(e), 0 if e[1] != 'top' else mine(e[0], col[node(e)]) - 1)
        else:
            a, f = (x, y) if y[1] == 'free' else (y, x)
            pa = 0 if a[1] == 'j' else (1 if a[1] == 'bot' else mine(a[0], col[node(a)]) - 2)
            put(node(a), pa)
            ca, cf = col[node(a)], col[node(f)]
            q = M - 1 - (below[idx[a[0].i]][ca] + pa) - below[idx[f[0].i]][cf]
            if spoil == 'colour': q = M - 1 - (sum(below[idx[a[0].i]])//2 + pa) - sum(below[idx[f[0].i]])//2
            if spoil == 'shift' and num == len(l.edges) - 1: q += 1
            put(node(f), q)
    final = [None]*n
    root = node((l.root[0], 'top', l.root[1]))
    for k, b in enumerate(l.line):
        if b.j: final[first[k]] = below[k][col[first[k]]]; continue
        two = (end[(b.i, 'near')], end[(b.i, 'far')])
        for u, o in (two, two[::-1]):
            if u in place: continue
            assert o in place, 'a piece with no end used'
            kinds = [e[1] for _, x, y in l.edges for e in (x, y) if e[1] != 'j' and node(e) == o]
            if o == root: kinds = ['top']
            place[u] = mine(b, col[u]) - 2 if kinds[0] == 'bot' else 1
        p, q = place[two[0]], place[two[1]]
        if not (0 <= p < mine(b, col[two[0]]) and 0 <= q < mine(b, col[two[1]])): return n, 'place out of range'
        lab = ask(piece[b.i], p, q)
        if lab is None: return n, 'the labeller found nothing'
        assert len(lab) == size[k]
        for v in range(first[k], first[k] + size[k]): final[v] = below[k][col[v]] + lab[v - first[k]]
    a0 = col.count(0)
    label = [final[v] if col[v] == 0 else n - 1 - final[v] for v in range(n)]
    good = sorted(label) == list(range(n)) and len({abs(label[a] - label[b]) for a, b in E_}) == n - 1 \
        and all(min(label[a], label[b]) < a0 <= max(label[a], label[b]) for a, b in E_)
    return n, 'alpha-labelling' if good else 'labelling wrong'

# parents here grow 3x per step down (the theorem: 8x), and every size condition is far below the theorem's
P1, P2, P3 = 240, 720, 2200
def real_tree(kind, rng):
    """returns (tree, words). Stretch nodes are fixed first; lengths are then the true node counts."""
    words = {}
    def leaf(n):
        w = word(n, rng); t = E(cnt(w)); words[id(t)] = w; return t
    def jn(cls, a, b, w):
        ww = word(w, rng); t = cls(a, b, cnt(ww)); words[id(t)] = ww; return t
    if kind in ('lopB', 'above'):             # S over ((S1, X), (S2, Y)): parents 240, 720, 2200
        Q1 = jn(L, leaf(22000), leaf(200000), P3); Q2 = jn(L, leaf(22000), leaf(180000), P3)
        T = jn(L, leaf(5000), jn(J, Q1, Q2, P2), P1)
        if kind == 'above': T = jn(J, T, leaf(int(T.n*F(2, 5))), 90)
    if kind == 'top':                         # three branches, two of them lopsided over junctions
        a = jn(L, leaf(6000), jn(J, leaf(90000), leaf(70000), P2), P1)
        b = jn(L, leaf(5000), jn(J, jn(L, leaf(10000), leaf(120000), P3), leaf(70000), P2), P1)
        c = jn(L, leaf(5000), leaf(60000), P1)
        T = (a, b, c)
    return T, words

def tags(world, T, words, out):
    t = world.tag
    if T.kind == 'E': out[t[id(T)]] = words[id(T)]; return
    out[t[id(T)]] = words[id(T)]
    for U in ((T.X, T.Y) if T.kind == 'J' else (T.S, T.B)): tags(world, U, words, out)

def real(case, seed, spoil=None):
    World.vfac = 2; World.mfac = F(2)
    rng = random.Random(seed)
    kind = case.split('-')[0]
    T, words = real_tree(kind, rng)
    mu = P1//4
    if kind != 'top':
        world = World(T, mu); named = {}; tags(world, T, words, named)
        sets = {nm: zs for nm, zs, _ in world.rows(T)}
        pick = case.split('-')[1] if kind == 'lopB' else None
        zs = sets[pick] if pick else world.G(T)
        for attempt in range(400):
            a, b = rng.choice(zs); z = F(rng.randrange(int(a) + 2, max(int(b) - 1, int(a) + 3)))
            if not has(zs, z): continue
            l = world.build(T, z, pick)
            if l is None: continue
            try: verify(l, z, world.margin[id(T)], world.mu, 0)
            except AssertionError: continue
            break
        else: raise RuntimeError('no place')
    else:                                     # the top node: P = the smallest, F3's line, P with u on its root block, F2's
        ws, named = top_worlds(T, mu)
        for k, t in enumerate(sorted(T, key=lambda t: t.n)): tags(ws[k], t, words, named)
        l, _ = top_line(T, ws, mu, rng)
    n, res = assemble(l, named, spoil)
    stretches = [cnt(w) for w in words.values()]
    print('whole tree %-12s%s: %d nodes, %d stretches from %d to %d nodes: %s' %
          (case, ' spoil=' + spoil if spoil else '', n, len(words), min(stretches), max(stretches), res), flush=True)
    return res == 'alpha-labelling'

CASES = [('lopB-inside', 11, None), ('lopB-upside', 12, None), ('lopB-upside', 13, None), ('above', 14, None),
         ('top', 15, None), ('top', 16, None), ('lopB-upside', 12, 'colour'), ('lopB-upside', 12, 'shift')]

if __name__ == '__main__':
    a = sys.argv[1:]
    if a[0] == 'rough': rough(int(a[1]), int(a[2])); rough_top(int(a[1])//2, int(a[2]))
    if a[0] == 'controls': sys.exit(not controls())
    if a[0] == 'real':
        case, seed, spoil = CASES[int(a[1])]
        good = real(case, seed, spoil)
        sys.exit(good != (spoil is None))
