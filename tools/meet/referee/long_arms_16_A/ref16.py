# Referee A on LONG_ARMS_16.md.  The data model, the checker (halfway, margins, (a)-(d)), the page-eight join and the
# inside row are the page-fifteen referee's (../long_arms_15_A/ref15.py); nothing of the page-16 writer is imported.
# Here: the rows of page 16 section 2 for any depth, twice over: (1) as exact interval sets, to measure what is lost;
# (2) as constructions, checked from the definition of a rough labelling at sampled places of those sets.
import os, sys
from fractions import Fraction as Q
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../long_arms_15_A'))
from ref15 import L, Fail, name, end_stretch, pieces_of, ranges, positions, free_points, check, join, inside

MU = Q(1, 20)
class Leaf:
    leaf = True; marked = False
    def __init__(s, size, sid=None): s.size = Q(size); s.sid = sid or name('s'); s.w = 0
class J:
    """unmarked junction (A, B) or, marked=True, the lopsided junction (S=A, big side B)"""
    leaf = False
    def __init__(s, A, B, w, marked=False, sid=None):
        s.A, s.B, s.w, s.marked = A, B, Q(w), marked; s.size = A.size + B.size + s.w; s.sid = sid or name('r')
def vin(N): return 8*N.w if N.B.leaf else N.B.w        # the v of the inside row

# ---------------- interval sets
def norm(I):
    out = []
    for a, b in sorted((a, b) for a, b in I if a <= b):
        if out and a <= out[-1][1]: out[-1][1] = max(out[-1][1], b)
        else: out.append([a, b])
    return [tuple(x) for x in out]
def shift(I, c): return [(a + c, b + c) for a, b in I]
def mirror(I, c): return norm([(c - b, c - a) for a, b in I])
def cap(I, K): return norm([(max(a, c), min(b, d)) for a, b in I for c, d in K])
def length(I): return sum(b - a for a, b in I)

memo = {}
def places(N, m, sig, v):
    """places of N's root on top (margin m, room sig; v = parent stretch of the join above, used by end stretches)"""
    key = (id(N), m, sig, v)
    if key in memo: return memo[key]
    if N.leaf:
        s = N.size; M = Q(7, 5)*v
        rr = [(max(a, M), b) for a, b in ranges(s, v, M, sig)]
        out = norm(rr + [(s, s)])
    else:
        out = []; w = N.w
        for name_, I in rows(N, m, sig): out += I
        out = norm(out)
    memo[key] = out; return out
def free_places(F, m, w):
    """places where F's root can be set free"""
    if F.leaf: return [(m, F.size - m)]
    return cap(shift(places(F, m, 0, w), -F.w/2), [(0, F.size)])
def page8(N, m, sig, P, F, above):
    w = N.w; T = places(P, m + w, sig + w if sig else 0, w); X = free_places(F, m + w, w)
    if above:
        if sig:
            if not F.leaf: return []
            X = cap(X, [(m, F.size - sig - m)])
        return shift(cap(T, mirror(X, P.size + w)), w)
    return shift(cap(T, mirror(X, F.size)), F.size + w)
def under(B, m, sig, v):
    """places of B usable under an insertion: its root is set free there, so an end stretch must not use the high
    two-piece shape (two free ends on the root's piece)"""
    if not B.leaf: return places(B, m, sig, v)
    lo, hi, three = [(max(a, Q(7, 5)*v), b) for a, b in ranges(B.size, v, Q(7, 5)*v, sig)]
    return norm([lo, three])
def rows(N, m, sig):
    w = N.w
    if not N.marked:
        for P, F, k in ((N.A, N.B, 'AB'), (N.B, N.A, 'BA')):
            for above in (False, True):
                yield (k, above), page8(N, m, sig, P, F, above)
    else:
        S, B = N.A, N.B; sn = S.size + w; v = vin(N)
        yield 'inside', shift(under(B, m + w, sig + sn, v), v/2 + w)
        yield ('AB', False), page8(N, m, sig, S, B, False)          # S first, B below
        yield ('BA', True), page8(N, m, sig, B, S, True)            # B first, S above
        if not sig: yield 'upside', shift(mirror(under(B, m + w, sn, v), B.size), sn)

# ---------------- constructions
def flip(Z):
    o = {'bot': 'top', 'top': 'bot', 'free': 'free'}
    nxt = {Z.order[i]: Z.order[i+1] for i in range(len(Z.order) - 1)}
    return L(Z.order[::-1], Z.blk, [[(a[0], a[1], o[a[2]]), (b[0], b[1], o[b[2]]), nxt[ab]] for a, b, ab in Z.edges], Z.root)
def upside(B, S, w, wsid):
    """B's line upside down; S (one block), u, R just below B's parent stretch; B's root set free"""
    F = flip(B); RB, rbend = B.root; (A,) = S.order; u, R = name('u'), name('R'); i = F.order.index(RB)
    order = F.order[:i] + [A, u, R] + F.order[i:]
    blk = {**F.blk, **S.blk, u: (0, 'junction', None, 0), R: (w, 'piece', wsid, 0)}
    edges = [list(e) for e in F.edges]
    edges += [[(A, 'first', 'top'), (u, 'j', 'top'), A], [(u, 'j', 'top'), (R, 'first', 'bot'), u],
              [(u, 'j', 'top'), (RB, rbend, 'free'), R]]
    return L(order, blk, edges, (R, 'last'))
def has(I, z): return any(a <= z <= b for a, b in I)

def build(N, z, m, sig, v, low=False):
    """a labelling of N with its root on top at z; follows any row whose interval set holds z"""
    if low and N.leaf:
        if not has(under(N, m, sig, v), z): raise Fail('no shape')
        M = Q(7, 5)*v; make2, make3, _ = end_stretch(N.sid, N.size, z, M, m)
        a, b = ranges(N.size, v, M, sig)[0]
        return make2() if a <= z <= b else make3()
    if N.leaf:
        if not has(places(N, m, sig, v), z): raise Fail('no shape')
        M = Q(7, 5)*v
        if z == N.size: return end_stretch(N.sid, N.size, z, M, m)
        return pieces_of(N.sid, N.size, z, M, m, ranges(N.size, v, M, sig))
    w = N.w; why = []
    for row, I in rows(N, m, sig):
        if not has(I, z): continue
        if row == 'inside':
            S, B = N.A, N.B; vv = vin(N); t = vv/2
            Bz = strip(build(B, z - t - w, m + w, sig + S.size + w, vv, low=True))
            T = end_stretch(S.sid, S.size, t, 0, 0)[0]()
            return inside(Bz, T, w, N.sid), 'inside'
        if row == 'upside':
            S, B = N.A, N.B; y = z - S.size - w
            Bz = strip(build(B, B.size - y, m + w, S.size + w, vin(N), low=True))
            return upside(Bz, end_stretch(S.sid, S.size, S.size, 0, 0), w, N.sid), 'upside'
        k, above = row
        P, F = (N.A, N.B) if k == 'AB' else (N.B, N.A)
        t = z - w if above else z - w - F.size
        x = P.size + w - t if above else F.size - t
        TP = strip(build(P, t, m + w, sig + w if sig else 0, w))
        if F.leaf: TF = end_stretch(F.sid, F.size, F.size, 0, 0)
        else: TF = strip(build(F, x + F.w/2, m + w, 0, w))
        return join(TP, TF, w, above, wsid=N.sid), row
    raise Fail('no row holds z')

def strip(r): return r[0] if isinstance(r, tuple) else r

def verify(N, z, m=MU, sig=0, v=1, mu=MU):
    Z = strip(build(N, z, m, sig, v))
    check(Z, m, mu, z)
    pos, pts = free_points(Z); idx = {b: i for i, b in enumerate(Z.order)}; r = idx[Z.root[0]]
    for k, (a, b, ab) in enumerate(Z.edges):                       # room, with the direction it will be moved in
        x, y = sorted((idx[a[0]], idx[b[0]]))
        if sig and x <= r < y:
            e, p = (a, pts[k][0]) if a[2] == 'free' else (b, pts[k][1])
            lo, hi = pos[e[0]]
            if (hi - p if idx[ab] >= r else p - lo) < m + sig: raise Fail('no room')
    return Z
