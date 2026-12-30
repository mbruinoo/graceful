# Referee A on LONG_ARMS_15.md: own program, written from the page's text (no program of the page is imported).
# A rough labelling = blocks in line order + edges, each edge with its boundary named "just above block X".
# Every free point is SOLVED from its boundary; then halfway, inside-block margin, (a)-(d) are checked from scratch.
from fractions import Fraction as Q

class Fail(Exception): pass

class L:
    """a labelling: order = block names; blk[name] = (length, kind, stretch, part); edges = [endA, endB, above]
       an end = (block, 'first'|'last'|'j', mode) with mode 'bot'|'top'|'free' """
    def __init__(s, order, blk, edges, root):
        s.order, s.blk, s.edges, s.root = order, blk, edges, root      # root = (block, end)

N_ = [0]
def name(x):
    N_[0] += 1; return f'{x}{N_[0]}'

def end_stretch(sid, s, t, M, m, sig=None, v=0):
    """end stretch of length s, root on top at t: one, two or three pieces"""
    if t == s:
        a = name('A'); return L([a], {a: (s, 'piece', sid, 0)}, [], (a, 'first'))
    lo2 = t <= (s - (0 if sig is None else sig))/2 and t >= m
    hi2 = t >= s/2 and t <= s - m
    two = (m <= t <= (s - m)/2) or ((s + m)/2 <= t <= s - m)
    def make2():
        a, b = name('A'), name('B')
        if t < Q(s)/2: e = [(a, 'last', 'bot'), (b, 'first', 'free'), a]
        else: e = [(a, 'last', 'free'), (b, 'last' if False else 'first', 'top'), a]
        return L([a, b], {a: (t, 'piece', sid, 0), b: (s - t, 'piece', sid, 1)}, [e], (a, 'first'))
    def make3():
        p0, p1, p2 = name('p0'), name('p1'), name('p2')
        e1 = [(p0, 'last', 'bot'), (p1, 'first', 'free'), p0]
        e2 = [(p1, 'last', 'bot'), (p2, 'first', 'free'), p2]
        return L([p2, p0, p1], {p0: (M, 'piece', sid, 0), p1: (s - t, 'piece', sid, 1), p2: (t - M, 'piece', sid, 2)},
                 [e1, e2], (p0, 'first'))
    return (make2, make3, two)

def pieces_of(sid, s, t, M, m, rng):
    """the page's choice with its ranges (sig, v as given): rng = (two_low, two_high, three)"""
    make2, make3, _ = end_stretch(sid, s, t, M, m)
    (a, b), (c, d), (e, f) = rng
    if t == s: return end_stretch(sid, s, s, M, m)
    if a <= t <= b or c <= t <= d: return make2()
    if e <= t <= f: return make3()
    return None

def ranges(s, v, M, sig):
    if sig: return ((M, (s - sig - M)/2), ((s + M)/2, s - v - sig - M), (3*M + v + sig, s - 2*M - v - sig))
    return ((M, (s - M)/2), ((s + M)/2, s - M), (3*M, s - 2*M))

def positions(Z):
    pos = {}; x = 0
    for b in Z.order:
        pos[b] = (x, x + Z.blk[b][0]); x += Z.blk[b][0]
    return pos

def free_points(Z):
    pos = positions(Z); pts = {}
    for k, (a, b, above) in enumerate(Z.edges):
        bd = pos[above][1]
        def fixed(e):
            lo, hi = pos[e[0]]
            if Z.blk[e[0]][1] == 'junction': return lo
            return lo if e[2] == 'bot' else hi
        fa, fb = a[2] == 'free', b[2] == 'free'
        if fa and fb: raise Fail('two free ends on an edge')
        if fa: pa, pb = 2*bd - fixed(b), fixed(b)
        elif fb: pa, pb = fixed(a), 2*bd - fixed(a)
        else:
            pa, pb = fixed(a), fixed(b)
            if pa + pb != 2*bd: raise Fail('pinned pair not halfway')
        pts[k] = (pa, pb)
    return pos, pts

def check(Z, m, mu, root_z=None, inner=True):
    """all of page eight 2.1 for root on top; margin m"""
    pos, pts = free_points(Z)
    idx = {b: i for i, b in enumerate(Z.order)}
    if len(Z.edges) != len(Z.order) - 1 or sorted(idx[e[2]] for e in Z.edges) != list(range(len(Z.order) - 1)):
        raise Fail('not one edge per boundary')
    freecnt, pins = {}, {}
    for k, (a, b, above) in enumerate(Z.edges):
        i = idx[above]
        x, y = sorted((idx[a[0]], idx[b[0]]))
        if not (x <= i < y): raise Fail('edge does not cross its boundary')
        for e, p in ((a, pts[k][0]), (b, pts[k][1])):
            lo, hi = pos[e[0]]
            if e[2] == 'free':
                if p - lo < m or hi - p < m: raise Fail(f'free point near rim: {float(p-lo)} {float(hi-p)} < {float(m)}')
                freecnt[e[0]] = freecnt.get(e[0], 0) + 1
            elif Z.blk[e[0]][1] == 'piece':
                pins.setdefault(e[0], []).append((e[1], e[2]))
        if a[2] != 'free' and b[2] != 'free':
            if y - x != 1 or (Z.blk[a[0]][1] != 'junction' and Z.blk[b[0]][1] != 'junction'): raise Fail('(b)')
    R = Z.root
    if R[0] is not None:
        r = idx[R[0]]
        for a, b, above in Z.edges:
            x, y = sorted((idx[a[0]], idx[b[0]]))
            if x <= r < y and a[2] != 'free' and b[2] != 'free': raise Fail('(a)')
        pins.setdefault(R[0], []).append((R[1], 'top'))
        if root_z is not None and pos[R[0]][1] != root_z: raise Fail(f'root at {float(pos[R[0]][1])} not {float(root_z)}')
    for b, (ln, kind, sid, part) in Z.blk.items():
        if kind == 'piece':
            if ln < mu: raise Fail('piece short')
            if freecnt.get(b, 0) > 1: raise Fail('(c) two free')
            p = pins.get(b, [])
            if len(p) == 2 and p[0][1] == p[1][1]: raise Fail('(c) pinned same rim')
            if len(p) + freecnt.get(b, 0) > 2: raise Fail('(c) more than two ends')
    return True

def join(P, F, w, above, fsid_root_free=True, wsid=None):
    """page eight 2.4: junction u and parent stretch R above P's root block; F's line above or below"""
    A, aend = P.root; u, R = name('u'), name('R')
    i = P.order.index(A)
    porder = P.order[:i+1] + [u, R] + P.order[i+1:]
    blk = {**P.blk, **F.blk, u: (0, 'junction', None, 0), R: (w, 'piece', wsid or R, 0)}
    edges = [[a, b, (R if ab == A else ab)] for a, b, ab in P.edges] + [list(e) for e in F.edges]
    edges.append([(A, aend, 'top'), (u, 'j', 'top'), A])
    edges.append([(u, 'j', 'top'), (R, 'first', 'bot'), u])
    fb, fe = F.root
    if above: order = porder + F.order; edges.append([(u, 'j', 'top'), (fb, fe, 'free'), porder[-1]])
    else: order = F.order + porder; edges.append([(u, 'j', 'top'), (fb, fe, 'free'), F.order[-1]])
    return L(order, blk, edges, (R, 'last'))

def inside(B, S, w, wsid=None):
    """the new row: S's two pieces, u and N's parent stretch put into the gap just above B's parent stretch"""
    RB, rbend = B.root; A, C = S.order; u, R = name('u'), name('R')
    i = B.order.index(RB)
    order = B.order[:i+1] + [A, u, R, C] + B.order[i+1:]
    blk = {**B.blk, **S.blk, u: (0, 'junction', None, 0), R: (w, 'piece', wsid or R, 0)}
    edges = [[a, b, (C if ab == RB else ab)] for a, b, ab in B.edges]
    edges += [[a, b, R] for a, b, ab in S.edges]
    edges.append([(u, 'j', 'top'), (RB, rbend, 'free'), RB])
    edges.append([(A, 'first', 'top'), (u, 'j', 'top'), A])
    edges.append([(u, 'j', 'top'), (R, 'first', 'bot'), u])
    return L(order, blk, edges, (R, 'last'))

class Lop:
    def __init__(s, X, Y, S, v, w, m, mu, sids=None):
        s.X, s.Y, s.S, s.v, s.w, s.m, s.mu = X, Y, S, v, w, m, mu
        s.M = Q(7, 5)*v; s.B = X + Y + v; s.total = s.B + S + w
        s.sid = sids or {k: k for k in ('X', 'Y', 'S', 'v', 'w')}
    def stretch(s, k, ln, t, v, sig, m, M):
        return pieces_of(s.sid[k], ln, t, M, m, ranges(ln, v, M, sig))
    def whole(s, k, ln):
        return end_stretch(s.sid[k], ln, ln, 0, 0)
    def bee(s, z, sig):
        """B root on top at z: the rows b1-b4 and |B|; yields every row that applies"""
        X, Y, v, M = s.X, s.Y, s.v, s.M
        for row, Pk, P, Fk, F, above, a, b in (
                ('b1', 'Y', Y, 'X', X, False, X + v + M, X + Y - sig - M), ('b2', 'Y', Y, 'X', X, True, M + v, Y - sig - M),
                ('b3', 'X', X, 'Y', Y, True, X - Y + 2*v + sig + M, X - sig - M),
                ('b4', 'X', X, 'Y', Y, False, Y + v + M, 2*Y + v - M), ('pt', 'Y', Y, 'X', X, False, s.B, s.B)):
            if not a <= z <= b or (row == 'pt' and sig): continue
            t = z - v if above else z - v - F
            T = s.stretch(Pk, P, t, v, sig, v + s.m + s.w, M)
            if T is None: continue
            yield row, join(T, s.whole(Fk, F), v, above, wsid=s.sid['v'])
    def Brow(s, z, sig, want=None):
        for row, Z in s.bee(z, sig):
            if want is None or row in want: return Z
        return None
    def build(s, z, want):
        """N with root on top at z by the row 'want' of section 2.3; returns labelling or None (no row applies)"""
        S, v, w, m, B, M = s.S, s.v, s.w, s.m, s.B, s.M
        if want == 'inside':
            t = v/2; zb = z - t - w
            if not (M + v <= zb <= B - (S + w) - v - M): return None
            Bz = s.Brow(zb, S + w)
            if Bz is None: raise Fail('U has a hole at %s' % float(zb))
            make2, make3, _ = end_stretch(s.sid['S'], S, t, M, m)
            return inside(Bz, make2(), w, s.sid['w'])
        if want == 'Bfirst':
            zb = z - w
            if not (B - S + 2*w + m <= z <= B - v - M + w): return None
            Bz = s.Brow(zb, 0)
            if Bz is None: raise Fail('U0 has a hole at %s' % float(zb))
            return join(Bz, s.whole('S', S), w, True, wsid=s.sid['w'])
        if want == 'Sfirst':
            t = z - w - B
            if not (B + 2*w + m/1 <= z <= s.total - 1) : pass
            if not (m + w <= t <= S - m - w): return None
            if t <= v/2: zb = B
            elif t >= 3*v: zb = B - t + v/2
            else: return None
            T = pieces_of(s.sid['S'], S, t, M, m + w, (((m + w), (S - m - w)/2), ((S + m + w)/2, S - m - w), (3*M, S - 2*M)))
            if T is None: raise Fail('S has no shape at t=%s' % float(t))
            Bz = s.Brow(zb, 0)
            if Bz is None: raise Fail('B row missing at %s' % float(zb))
            return join(T, Bz, w, False, wsid=s.sid['w'])
    def holes(s):
        B, S, v = s.B, s.S, s.v
        return [(0, 4*v), (B - S - 2*v, B - S + v), (B - 3*v, B + 4*v), (s.total - 2*v, s.total)]
