# LONG_ARMS_15.md section 2: the rows for a lopsided junction N = (S, B), B = (X, Y), at ANY parent stretches v (B's)
# and w (N's) with v >= 8 w, margins as in page eight (m(N) = 0.2 w, m(B) = m(N) + w).  Every place of N outside the
# four stated holes is built by the row the page names, in exact fractions, and (a)-(d) are re-checked from scratch.
#   python3 rows15.py            (about a minute; the last two lines are controls that must miss places)
import sys, random
from fractions import Fraction as Q
for d in ('6', '9', '12'): sys.path.insert(0, '../longarms' + d)
import ride
from moves import match
from three import stretch3, conditions

def done(Z, m, piece):
    Z['edges'] = [list(e) for e in Z['edges']]
    if not match(Z): return None
    try: conditions(Z, m)
    except AssertionError: return None
    return Z

class N:
    def __init__(s, X, Y, S, v, w):
        s.X, s.Y, s.S, s.v, s.w = X, Y, S, v, w
        s.m = w/5; s.mB = s.m + w; s.M = Q(7, 5)*v
        s.B = X + Y + v; s.total = s.B + S + w

    def end(n, s, t, sig):
        """end stretch s, root on top at t, whose crossing edge can still move by sig (+ v)"""
        v, M = n.v, n.M
        if t == s: return ride.whole(s)
        if M <= t <= (s - sig - M)/2: return ride.stretch(s, t)
        if (s + M)/2 <= t <= s - (v + sig + M if sig else M): return ride.stretch(s, t)
        lo = 3*M + v + sig if sig else 3*M; hi = s - 2*M - v - sig if sig else s - 2*M
        if lo <= t <= hi: return stretch3(s, t, M)
        return None

    def bee(n, z, sig):
        """B with root on top at z, rows b1-b4 and the point |B|"""
        X, Y, v, M, B = n.X, n.Y, n.v, n.M, n.B; D = X - Y
        for row, P, F, a, b in (('b2', Y, X, M + v, Y - sig - M), ('b3', X, Y, D + 2*v + sig + M, X - sig - M),
                                ('b4', X, Y, Y + v + M, 2*Y + v - M), ('b1', Y, X, X + v + M, X + Y - sig - M),
                                ('point', Y, X, B, B)):
            if not a <= z <= b or (row == 'point' and sig): continue
            above = row in ('b2', 'b3'); t = z - v if above else z - v - F
            T = n.end(P, t, sig)
            if T is None: continue
            Z = done(ride.join(T, ride.whole(F), v, above), n.mB, None)
            if Z: return Z
        return None

    def inside(n, Bz, T):
        A = T['root']; Z = {'ln': {**Bz['ln'], **T['ln']}, 'junction': set(Bz['junction'] | T['junction']), 'edges': []}
        u = ride.new(Z, 0, True); R = ride.new(Z, n.w); i = T['order'].index(A); j = Bz['order'].index(Bz['root'])
        Z['order'] = Bz['order'][:j+1] + T['order'][:i+1] + [u, R] + T['order'][i+1:] + Bz['order'][j+1:]
        Z['edges'] = [list(e) for e in Bz['edges']] + [list(e) for e in T['edges']]
        Z['edges'] += [[None, (A, 'top', 1), (u, 'bot', 0)], [None, (u, 'bot', 0), (R, 'bot', 0)],
                       [None, (u, 'bot', 0), (Bz['root'], 'free', 1)]]
        Z['root'] = R
        return done(Z, n.m, None)

    def build(n, z):
        S, v, w, m, B, M = n.S, n.v, n.w, n.m, n.B, n.M
        t = v/2                                                    # S inside B
        Bz = n.bee(z - t - w, S + w)
        if Bz:
            Z = n.inside(Bz, ride.stretch(S, t))
            if Z and ride.rootpos(Z) == z: return 'inside'
        if m <= B + 2*w - z <= S - m:                              # B first, S above (q = |B| + 2w - z)
            Bz = n.bee(z - w, 0)
            if Bz:
                Z = done(ride.join(Bz, ride.whole(S), w, True), n.m, None)
                if Z and ride.rootpos(Z) == z: return 'R3'
        t = z - w - B                                              # S first, B below
        if 0 < t < S:
            T = ride.stretch(S, t) if (m + w <= t <= (S - m - w)/2 or (S + m + w)/2 <= t <= S - m - w) else \
                (stretch3(S, t, M) if 3*M <= t <= S - 2*M else None)
            if T:
                zb = B if t <= v/2 else B - t + v/2
                Bz = n.bee(zb, 0)
                if Bz:
                    Z = done(ride.join(T, Bz, w, False), n.m, None)
                    if Z and ride.rootpos(Z) == z: return 'R4'
        return None

    def holes(n):
        B, S, v = n.B, n.S, n.v
        return [(0, 4*v), (B - S - 2*v, B - S + v), (B - 3*v, B + 4*v), (n.total - 2*v, n.total)]

def sizes(rng, ctl):
    w = Q(1); v = w*rng.choice((8, 8, 9, 20, 100, 1000))
    S = v*rng.randrange(100, 3000)                                 # condition 1 gives far more than this
    Y = rng.randrange(int(4*S + 100*v), int(40*S)) if ctl != 'tiny' else 30*S
    lo, hi = 2*S + 6*v, Y - 2*S - 6*v
    D = rng.choice((lo, hi, Q(rng.randrange(int(lo), int(hi)))))
    if ctl == 'close': D = S/2
    if ctl == 'far': D = 2*Y
    return N(Q(Y) + D, Q(Y), Q(S), v, w)

def run(k, seed, ctl=None):
    rng = random.Random(seed); asked = built = 0; miss = []
    for _ in range(k):
        n = sizes(rng, ctl); g = n.holes(); B, S, X, Y, v = n.B, n.S, n.X, n.Y, n.v
        zs = [a - Q(1, 7) for a, b in g] + [b + Q(1, 7) for a, b in g]
        zs += [rng.randrange(1, int(n.total)) + Q(1, 7) for _ in range(30)]
        zs += [p + v*rng.randrange(-80, 80)/8 + Q(1, 7) for p in (S, S/2, X - S, X, Y, 2*Y, Y - S, B - S, B, X - Y, B + S/2)]
        for z in zs:
            if not 0 < z <= n.total or any(a <= z <= b for a, b in g): continue
            r = n.build(z); asked += 1; built += bool(r)
            if not r: miss.append((float(v), float(X), float(Y), float(S), float(z)))
    print('%s: %d junctions, %d of %d places outside the four holes built' % (ctl or 'as stated', k, built, asked), flush=True)
    for x in miss[:4]: print('   missed v X Y S z', x)

if __name__ == '__main__':
    run(150, 1); run(150, 2)
    run(30, 3, 'close'); run(30, 4, 'far')
