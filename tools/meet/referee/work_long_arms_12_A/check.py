# Referee A, LONG_ARMS_12 sections 1-3. Own program; uses no code of the authors.
# Builds, at every junction, the row the proof NAMES, then re-checks the rough labelling from scratch:
# a matching of boundaries to cut edges (halfway, crossing), (a)-(d). Then it also checks margins.
import random, sys
from fractions import Fraction as Q
from collections import Counter

W = 200000          # most nodes on a parent stretch
A = Q(13, 2) * W    # the page's a
H7, H85 = 7 * W, Q(17, 2) * W
CTL = set()
STAT = Counter()

class Fail(Exception): pass

class Br:
    def __init__(s, kind, n=0, kids=None, w=0):
        s.kind, s.w, s.kids = kind, w, kids
        s.n = n if kind == 'E' else kids[0].n + kids[1].n + w
        s.h = 0 if kind == 'E' else 1 + max(k.h for k in kids)
def walk(N):
    yield N
    if N.kids:
        for k in N.kids: yield from walk(k)

def margins(N, above, mu):
    """c, d, alpha, beta as section 2.1"""
    m = mu + above
    N.m = m
    if N.kind == 'E':
        N.c = N.d = m; N.al = N.be = m; return
    for k in N.kids: margins(k, above + N.w, mu)
    S, B = sorted(N.kids, key=lambda k: k.n); D = B.n - S.n
    if N.kind == 'F': N.c, N.d = N.w + S.c, S.d
    else: N.c, N.d = N.w + max(S.c, N.w + B.be - D), max(S.d, B.al - D)
    N.al = max(0, N.c - N.w + m); N.be = N.d + m
    assert N.c <= 5 * W - Q(6, 5) * N.w and N.d <= 5 * W - Q(6, 5) * N.w, 'margin bound 2.1'
    assert N.al <= Q(32, 5) * W and N.be <= Q(32, 5) * W, 'alpha/beta bound'
    assert m < Q(139, 100) * W

# labelling: order (block ids), ln {id: length (None key absent for junction)}, edges [[end,end]], end=(block,end#,type,off)
_c = [0]
def nid():
    _c[0] += 1; return _c[0]

def one(s):
    b = nid(); return dict(order=[b], ln={b: Q(s)}, J=set(), edges=[], root=b)

def endlab(N, t, rng):
    s, m = N.n, N.m
    if t == s: L = one(s); return L
    two = (m <= t <= Q(s - m, 2)) or (Q(s + m, 2) <= t <= s - m)
    three = 3 * m <= t <= s - 2 * m and 'two' not in CTL
    if 'short3' in CTL: three = 0 <= t <= s - 2 * m and t >= m
    if three and (not two or rng.random() < .5):
        a = m
        p0, p1, p2 = nid(), nid(), nid()
        STAT['three'] += 1
        return dict(order=[p2, p0, p1], ln={p0: a, p1: s - t, p2: t - a}, J=set(), root=p0,
                    edges=[[(p0, 1, 'bot', 0), (p1, 0, 'free', t + a - t)], [(p1, 1, 'bot', 0), (p2, 0, 'free', t - 2 * a)]])
    if not two: raise Fail('end stretch: no place t=%s s=%s m=%s' % (t, s, m))
    a_, b_ = nid(), nid()
    ln = {a_: t, b_: s - t}
    if t > Q(s, 2): e = [(a_, 1, 'free', 2 * t - s), (b_, 0, 'top', 0)]
    else: e = [(a_, 1, 'bot', 0), (b_, 0, 'free', 2 * t - t)]
    return dict(order=[a_, b_], ln=ln, J=set(), edges=[e], root=a_)

def pos_of(L):
    lo, hi, x = {}, {}, Q(0)
    for b in L['order']:
        lo[b] = x; x += L['ln'].get(b, 0); hi[b] = x
    return lo, hi

def point(L, lo, hi, e):
    b, k, ty, off = e
    if b in L['J']: return lo[b]
    return lo[b] if ty == 'bot' else hi[b] if ty == 'top' else lo[b] + off

def check(L, N, z, mfree, mpiece, rootfree=False):
    lo, hi = pos_of(L); at = {b: i for i, b in enumerate(L['order'])}; K = len(L['order'])
    if len(L['edges']) != K - 1: raise Fail('edge count')
    cand = []
    for e in L['edges']:
        p, q = point(L, lo, hi, e[0]), point(L, lo, hi, e[1])
        i, j = sorted((at[e[0][0]], at[e[1][0]]))
        cand.append([g for g in range(i, j) if 2 * hi[L['order'][g]] == p + q])
    match = {}
    def aug(x, seen):
        for g in cand[x]:
            if g in seen: continue
            seen.add(g)
            if g not in match or aug(match[g], seen):
                match[g] = x; return True
        return False
    for x in range(len(cand)):
        if not aug(x, set()): raise Fail('(halfway) boundary matching')
    R = L['root']; rb = at[R]
    ends = {}
    for e in L['edges']:
        i, j = sorted((at[e[0][0]], at[e[1][0]]))
        typ = [x[2] for x in e]
        if not rootfree and i <= rb < j and 'free' not in typ: raise Fail('(a)')
        if 'free' not in typ:
            if not ((e[0][0] in L['J']) != (e[1][0] in L['J']) and j == i + 1): raise Fail('(b)')
        for x in e:
            if x[0] not in L['J']:
                d = ends.setdefault(x[0], {})
                if x[1] in d: raise Fail('end used twice')
                d[x[1]] = x[2]
                if x[2] == 'free':
                    if not (mfree <= x[3] <= L['ln'][x[0]] - mfree): raise Fail('(d) free')
    for b in L['order']:
        if b in L['J']: continue
        d = dict(ends.get(b, {}))
        if b == R:
            if 1 == 0: pass
            if rootfree:
                if not (mfree <= L['x'] - lo[b] <= L['ln'][b] - mfree): raise Fail('(d) free root')
                d['root'] = 'free'
            else:
                if hi[b] != z: raise Fail('root not at z')
                d['root'] = 'top'
        v = list(d.values())
        if len(v) > 2: raise Fail('three ends')
        if v.count('free') > 1: raise Fail('(c) two free')
        if len(v) == 2 and 'free' not in v and v[0] == v[1]: raise Fail('(c) rims')
        if L['ln'][b] < mpiece: raise Fail('(d) short piece')
    if sum(L['ln'].values()) != N.n: raise Fail('length')

def rootend(L, R_far):
    return R_far

def join(P, F, w, above, t):
    """insert u, R above P's root block; repair free ends; F above or below"""
    lo, hi = pos_of(P)
    u, R = nid(), nid()
    ia = P['order'].index(P['root'])
    porder = P['order'][:ia + 1] + [u, R] + P['order'][ia + 1:]
    A_ = P['root']
    order = porder + F['order'] if above else F['order'] + porder
    ln = dict(P['ln']); ln.update(F['ln']); ln[R] = Q(w)
    J = P['J'] | F['J'] | {u}
    Ptot = sum(P['ln'].values()); Ftot = sum(F['ln'].values())
    at = {b: i for i, b in enumerate(P['order'])}
    nlo = {b: lo[b] + (w if at[b] > ia else 0) for b in P['order']}
    edges = []
    for e in P['edges']:
        i, j = sorted((at[e[0][0]], at[e[1][0]]))
        if i <= ia < j:
            # which old boundary was this edge's? midpoint
            p, q = point(P, lo, hi, e[0]), point(P, lo, hi, e[1])
            mid = (p + q) / 2
            bmov = w if mid >= hi[A_] else 0
            def np(x): return point(P, lo, hi, x) + (w if at[x[0]] > ia else 0)
            err = np(e[0]) + np(e[1]) - 2 * (mid + bmov)
            e = list(e)
            k = next((k for k in (0, 1) if e[k][2] == 'free'), None)
            if k is None: raise Fail('(a) crossing edge with no free end')
            b, en, ty, off = e[k]
            e[k] = (b, en, ty, off - err)
        edges.append(e)
    edges += [list(e) for e in F['edges']]
    # end numbers: root end of P is end 0 if P is a single stretch end, choose the unused one
    used = Counter((x[0], x[1]) for e in P['edges'] + F['edges'] for x in e)
    def freeend(b, avoid=()):
        for k in (0, 1):
            if not used[(b, k)] and k not in avoid: return k
        raise Fail('no end left')
    ka = freeend(A_); used[(A_, ka)] += 1
    edges.append([(A_, ka, 'top', 0), (u, 0, 'bot', 0)])
    edges.append([(u, 1, 'bot', 0), (R, 0, 'bot', 0)])
    FR = F['root']; kf = freeend(FR)
    Flo, Fhi = pos_of(F)
    off = F['x'] - Flo[FR]
    edges.append([(u, 2, 'bot', 0), (FR, kf, 'free', off)])
    return dict(order=order, ln=ln, J=J, edges=edges, root=R)

def build(N, z, rng, mu):
    """root on top at z"""
    if N.kind == 'E':
        L = endlab(N, z, rng)
    else:
        S, B = sorted(N.kids, key=lambda k: k.n)
        name, P, F, above, t, x = choose(N, S, B, z, rng)
        STAT[name] += 1
        LP = build(P, t, rng, mu)
        LF = buildfree(F, x, rng, mu)
        L = join(LP, LF, N.w, above, t)
        zz = t + N.w if above else F.n + t + N.w
        assert zz == z, (name, zz, z)
    check(L, N, z, N.m, mu)
    return L

def buildfree(F, x, rng, mu):
    if F.kind == 'E':
        if not F.m <= x <= F.n - F.m: raise Fail('free end stretch x out: x=%s' % x)
        L = one(F.n); L['x'] = Q(x)
    else:
        lo_, hi_ = max(x + F.m, F.c), min(x + F.w - F.m, F.n - F.d)
        parts = [(lo_, hi_)]
        if F.kind == 'N':
            l, r = Q(F.n, 2) - H7, Q(F.n, 2) + H7
            parts = [(lo_, min(hi_, l - 1)), (max(lo_, r + 1), hi_)]
        parts = [p for p in parts if p[0] <= p[1]]
        if not parts:
            # claim: only for x within 8.5W of the middle
            if F.kind == 'N' and abs(x - Q(F.n, 2)) <= H85: raise Fail('x in Fr hole of B used')
            raise Fail('no t for free root, kind %s' % F.kind)
        p = rng.choice(parts); tF = rng.choice((p[0], p[1], Q(rng.randrange(int(p[0]), int(p[1]) + 1))))
        tF = min(max(tF, p[0]), p[1])
        L = build(F, tF, rng, mu); L['x'] = Q(x)
    check(L, F, None, F.m, mu, rootfree=True)
    return L

def rows(N, S, B, z):
    w = N.w
    return {'R1': (S, B, True, z - w, S.n + w - (z - w)),
            'R2': (B, S, False, z - S.n - w, S.n - (z - S.n - w)),
            'R3': (B, S, True, z - w, B.n + w - (z - w)),
            'R4': (S, B, False, z - B.n - w, B.n - (z - B.n - w))}

def choose(N, S, B, z, rng):
    r = rows(N, S, B, z); w = N.w; D = B.n - S.n
    def give(n): P, F, ab, t, x = r[n]; return (n, P, F, ab, t, x)
    if N.kind == 'N':
        iv = {'R1': (N.c, S.n + 2 * w - A),
              'R3': (w + max(B.c, D + w + S.be), B.n + 2 * w - A),
              'R2': (S.n + w + A, 2 * S.n + w - A),
              'R4': (B.n + w + max(S.c, B.be), B.n + w + min(S.n - S.d, B.n - B.al))}
        c = [n for n in iv if iv[n][0] <= z <= iv[n][1]]
        if not c: raise Fail('kind N: z=%s in no interval, off middle %s W' % (z, float((z - Q(N.n, 2)) / W)))
        return give(rng.choice(c))
    c = []
    if N.c <= z <= S.n + w - A:
        t = z - w
        bad = abs(t - Q(S.n, 2)) <= H7 or abs(S.n + w - t - Q(B.n, 2)) <= H85
        c.append('R3' if bad and 'noswitch' not in CTL else 'R1')
    if B.n + w + A <= z <= N.n - N.d:
        t = z - B.n - w
        bad = abs(t - Q(S.n, 2)) <= H7 or abs(B.n - t - Q(B.n, 2)) <= H85
        if bad and 'noswitch' not in CTL:
            STAT['R2sw'] += 1
            return ('R2', B, S, False, t + D, S.n - (t + D))
        c.append('R4')
    if S.n + w - A <= z <= B.n + 2 * w - A: c.append('R3')
    if B.n + 2 * w - A <= z <= B.n + w + A: c.append('R2')
    if not c: raise Fail('kind F: z uncovered')
    return give(rng.choice(c))

def mk(h, kind, size, rng, top, level):
    """level: 0 at the root; parent stretch there is the smallest"""
    if kind == 'E':
        if size < 400 * W: return None
        return Br('E', int(size))
    w = W // 4 ** (top - 1 - level)
    if rng.random() < .3 and level < top - 1: w = w * rng.randrange(50, 101) // 100 if level == 0 else w
    T = int(size) - w
    lower = ['E']
    if h >= 2: lower += ['F', 'F', 'N', 'N']
    if kind == 'F':
        hiD = Q(T, 9)          # D <= S/4  with S=(T-D)/2
        if hiD < 50 * W: return None
        D = int(rng.choice((50 * W, hiD, rng.uniform(50 * W, float(hiD)), 50 * W + W, hiD)))
        S = (T - D) // 2; B = T - S
        ks = [rng.choice(lower), rng.choice(lower)]
    else:
        D = int(rng.choice((0, 0, 1, W // 2, W, 7 * W, 12 * W, 13 * W, 30 * W, 50 * W - 2, rng.uniform(0, 49 * W))))
        if 'bigD' in CTL: D = 200 * W
        S = (T - D) // 2; B = T - S
        holeless = ['E'] + (['F', 'F', 'F'] if h >= 2 else [])
        if 'NN' in CTL and h >= 2: holeless = ['N']
        ks = [rng.choice(holeless), rng.choice(holeless)]
    if h == 1: ks = ['E', 'E']
    kids = [mk(h - 1, k, s, rng, top, level + 1) for k, s in zip(ks, (S, B))]
    if None in kids: return None
    D = abs(kids[0].n - kids[1].n)
    if kind == 'F' and not (50 * W <= D <= Q(min(k.n for k in kids), 4)): return None
    if kind == 'N' and not D < 50 * W and 'bigD' not in CTL: return None
    return Br(kind, kids=kids, w=w)

def targets(N, S, B, rng):
    w = N.w; D = B.n - S.n
    pts = [N.c, N.n - N.d, Q(N.n, 2), S.n + w - A, B.n + w + A, B.n + 2 * w - A, S.n + w + A, S.n + 2 * w - A, B.n + w]
    for t in (Q(S.n, 2), Q(S.n, 2) + w - Q(D, 2), Q(S.n, 2) + Q(D, 2)):
        for dv in (-H85, -H7, 0, H7, H85):
            pts += [t + dv + w, t + dv + B.n + w]
    pts += [Q(N.n, 2) + k * W for k in (-8, -7, -6, 6, 7, 8)]
    pts += [Q(rng.randrange(int(N.c), int(N.n - N.d))) for _ in range(15)]
    out = []
    for z in pts:
        z += rng.choice((0, 0, 1, -1))
        if N.c <= z <= N.n - N.d and not (N.kind == 'N' and abs(z - Q(N.n, 2)) <= H7): out.append(Q(z))
    return out

def run(ntrees, seed, H, ctl=()):
    CTL.clear(); CTL.update(ctl)
    rng = random.Random(seed); done = tries = 0; bad = 0; places = 0; why = Counter(); kinds = Counter()
    while done < ntrees and tries < 300 * ntrees:
        tries += 1
        N = mk(H, rng.choice('FN') if 'N' not in CTL else 'N', rng.uniform(850, 1900 if H > 1 else 3000) * W * 2.1 ** (H - 1), rng, H, 0)
        if N is None: continue
        ws = [x.w for x in walk(N) if x.kids]; mu = Q(min(ws), 20)
        margins(N, 0, mu); done += 1
        for x in walk(N):
            if x.kids: kinds[x.kind + ''.join(sorted(k.kind for k in x.kids))] += 1
        treebad = False
        S, B = sorted(N.kids, key=lambda k: k.n)
        for z in targets(N, S, B, rng):
            places += 1
            try: build(N, z, rng, mu)
            except Fail as e:
                treebad = True; why[str(e).split(':')[0]] += 1
        bad += treebad
    return done, places, bad, why, kinds

def lemma(n, seed):
    CTL.clear(); rng = random.Random(seed)
    for i in range(n):
        s = rng.randrange(4000, 40000); m = rng.randrange(1, s // 8)
        N = Br('E', s); N.m = m
        for t in (3 * m, s - 2 * m, Q(s, 2), Q(rng.randrange(3 * m, s - 2 * m + 1)), m, s - m, s):
            L = endlab(N, Q(t), rng); check(L, N, Q(t), m, m)
    return n * 7

if __name__ == '__main__':
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 400
    print('lemma and end-stretch places checked:', lemma(3000, 1))
    for H in (1, 2, 3, 4, 5):
        d, p, b, why, k = run(n, 10 + H, H)
        print('H=%d trees %d places %d bad trees %d %s junctions %s' % (H, d, p, b, dict(why), dict(k)), flush=True)
    print('rows used', dict(STAT))
    for name, ctl, H in (('no three-piece places', ('two', 'N'), 1), ('N over N (not allowed)', ('NN', 'N'), 2),
                         ('kind F without switching rows (N branches)', ('noswitch',), 3), ('three pieces pushed below 3a', ('short3',), 1)):
        d, p, b, why, k = run(100, 99, H, ctl)
        print('CONTROL %s: bad trees %d of %d %s' % (name, b, d, dict(why)), flush=True)
