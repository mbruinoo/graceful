# LONG_ARMS_14.md sections 1-3: every place of the lopsided junction N built by the row the proof NAMES, with the
# proof's margins: the finished N keeps MN = w/3 + w/20 (all it needs below further junctions), B keeps m = 1.4 w on its
# own (checked in bee); M = 1.4 Wb only trims the ranges.
import random
from fractions import Fraction as Q
from rows import *
w = Q(1); Wb = 4*w; m = Q(7, 5)*w; M = Q(7, 5)*Wb

def end(s, t, sig):
    """end stretch s, root on top at t, with room sig for the insertion (section 1)"""
    if t == s: return ride.whole(s)
    if M <= t <= (s - sig - M)/2: return ride.stretch(s, t)
    if (s + M)/2 <= t <= s - (Wb + sig + M if sig else M): return ride.stretch(s, t)
    a = M; lo = 2*a + Wb + sig + M if sig else 3*M; hi = s - a - Wb - sig - M if sig else s - 2*M
    if lo <= t <= hi: return stretch3(s, t, a)
    return None

def bee(X, Y, z, sig):
    """B with root on top at z, by the first of the rows b1-b4 whose range holds z"""
    D = X - Y; low = Wb + M
    for row, P, F, a, b in (('b2', Y, X, low, Y - sig - M), ('b3', X, Y, D + 2*Wb + sig + M, X - sig - M),
                            ('b4', X, Y, Y + Wb + M, 2*Y + Wb - M), ('b1', Y, X, X + Wb + M, X + Y - sig - M),
                            ('point', Y, X, X + Y + Wb, X + Y + Wb)):
        if not a <= z <= b or (row == 'point' and sig): continue
        above = row in ('b2', 'b3'); t = z - Wb if above else z - Wb - F
        S = end(P, t, sig)
        if S is None: continue
        Z = done(ride.join(S, ride.whole(F), Wb, above), m)
        if Z: return Z
    return None

def N_named(X, Y, S, z):
    B = X + Y + Wb; sig = S + w; total = B + S + w
    if z <= B - S - M - m:                                   # section 2: S inside
        tS = None
        for t in (m, Q(3)*w, Wb - m, Wb/2):
            Bz = bee(X, Y, z - t - w, sig)
            if Bz is None: continue
            T = ride.stretch(S, t)
            for Z in inside_fixed(Bz, T):
                if ride.rootpos(Z) == z: return 'inside'
    if B - S + 2*w + m <= z <= B - Wb - M + w:               # S above B
        Bz = bee(X, Y, z - w, 0)
        if Bz:
            Z = done(ride.join(Bz, ride.whole(S), w, True), MN)
            if Z and ride.rootpos(Z) == z: return 'R3'
    if B + w + m <= z <= total - m:                          # S first, B set free below
        t = z - w - B; x = B - t
        T = ride.stretch(S, t) if (m <= t <= (S - m)/2 or (S + m)/2 <= t <= S - m) else (stretch3(S, t, m) if 3*m <= t <= S - 2*m else None)
        if T:
            for zb in ([B] if t <= Wb - m else [x + Wb/2, x + m, x + Wb - m]):
                Bz = bee(X, Y, zb, 0)
                if Bz:
                    Z = done(ride.join(T, Bz, w, False), MN)
                    if Z and ride.rootpos(Z) == z: return 'R4'
    return None

def inside_fixed(Bz, T):
    A = T['root']; Z = {'ln': {**Bz['ln'], **T['ln']}, 'junction': set(Bz['junction'] | T['junction']), 'edges': []}
    u = ride.new(Z, 0, True); R = ride.new(Z, w); i = T['order'].index(A); j = Bz['order'].index(Bz['root'])
    Z['order'] = Bz['order'][:j+1] + T['order'][:i+1] + [u, R] + T['order'][i+1:] + Bz['order'][j+1:]
    Z['edges'] = [list(e) for e in Bz['edges']] + [list(e) for e in T['edges']] + [[None, (A, 'top', 1), (u, 'bot', 0)],
                 [None, (u, 'bot', 0), (R, 'bot', 0)], [None, (u, 'bot', 0), (Bz['root'], 'free', 1)]]
    Z['root'] = R
    Z = done(Z, MN)
    if Z: yield Z

def sizes(rng, ctl=None):
    S = rng.randrange(4*int(Wb), 2000)
    while True:
        Y = rng.randrange(4*S + 100, 40*S); lo = 2*S + 6*int(Wb); hi = Y - 2*S - 6*int(Wb)
        if lo < hi: break
    D = rng.choice((lo, hi, rng.randrange(lo, hi)))
    return Q(Y + D), Q(Y), Q(S)

def run(n, seed):
    rng = random.Random(seed); asked = built = 0; miss = []
    for _ in range(n):
        X, Y, S = sizes(rng); B = X + Y + Wb; total = B + S + w
        g = [(B - S - 2*Wb, B - S + Wb), (B - 3*Wb, B + 3*Wb)]
        zs = [3*Wb, total - 2*w] + [a - Q(1, 7) for a, b in g] + [b + Q(1, 7) for a, b in g]
        zs += [rng.randrange(int(3*Wb), int(total - 2*w)) + Q(1, 7) for _ in range(40)]
        zs += [p + rng.randrange(-60, 60) + Q(1, 7) for p in (S, X - S, X, Y, 2*Y, B - S, B, X - Y)]
        for z in zs:
            if not 3*Wb <= z <= total - 2*w or any(a < z < b for a, b in g): continue
            r = N_named(X, Y, S, z); asked += 1; built += bool(r)
            if not r: miss.append((int(X), int(Y), int(S), float(z), float(B)))
    print('%d junctions: %d of %d places outside the two gaps built by the named row' % (n, built, asked))
    for x in miss[:6]: print('  missed X Y S z |B|:', x)

if __name__ == '__main__':
    run(150, 1); run(150, 2)
