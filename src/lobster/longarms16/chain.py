# LONG_ARMS_16.md: rough labellings for lopsided junctions above one another, built by the page's rows in exact
# fractions; every join is re-matched and (a)-(d) re-checked with page eight's margins (longarms9/moves.match,
# longarms12/three.conditions).  A branch is Leaf(length) or J(one, other, parent stretch).
import sys
from fractions import Fraction as Q
from itertools import islice
for d in ('6', '9', '12'): sys.path.insert(0, '../longarms' + d)
import ride
from moves import match
from three import stretch3, conditions

class Leaf:
    w = 0; leaf = True
    def __init__(s, size): s.size = Q(size)
class J:
    leaf = False
    def __init__(s, A, B, w): s.kids, s.w = (A, B), Q(w); s.size = A.size + B.size + s.w

MU = Q(1, 20)                                  # page eight: mu = w_min/20, with w_min = 1 here

def done(Z, m):
    Z['edges'] = [list(e) for e in Z['edges']]
    if not match(Z): return None
    try: conditions(Z, m)
    except AssertionError: return None
    return Z

def ends(s, t, v, m, sig):
    """end stretch s, root on top at t, as first branch of a join with parent stretch v, leaving room sig"""
    if t == s: yield ride.whole(s); return
    M = Q(7, 5)*v; a = m + v
    if not 0 < t < s: return
    if a <= t <= (s - sig - a)/2 or (s + a)/2 <= t <= s - a - sig: yield ride.stretch(s, t)
    if 3*M + (v + sig if sig else 0) <= t <= s - 2*M - (v + sig if sig else 0): yield stretch3(s, t, M)

def flip(Z):
    o = {'bot': 'top', 'top': 'bot', 'free': 'free'}
    return {'order': Z['order'][::-1], 'ln': Z['ln'], 'junction': Z['junction'], 'root': Z['root'],
            'edges': [[None, (x[0], o[x[1]], x[2]), (y[0], o[y[1]], y[2])] for _, x, y in Z['edges']]}

def free(F, x, m):
    """F with its root free at x (page eight 2.3)"""
    if F.leaf:
        if m <= x <= F.size - m: yield ride.whole(F.size)
        return
    for off in (Q(1, 2), Q(1, 4), Q(3, 4)):
        for Z in islice(top(F, x + off*F.w, m, 0), 1): yield Z

def lop(N):
    """(S, B) if the junction N has a single stretch S much shorter than the other branch"""
    for S, B in (N.kids, N.kids[::-1]):
        if S.leaf and 8*S.size <= B.size: yield S, B

def insert(Bz, T, w, below):
    """the line T (root block A), with junction u and parent stretch R, put just above B's root block RB (below=False)
    or, B's line being upside down, just below it (below=True); B's root is set free in RB"""
    A = T['root']; Z = {'ln': {**Bz['ln'], **T['ln']}, 'junction': set(Bz['junction'] | T['junction']), 'edges': []}
    u = ride.new(Z, 0, True); R = ride.new(Z, w); i = T['order'].index(A); j = Bz['order'].index(Bz['root'])
    k = j if below else j + 1
    Z['order'] = Bz['order'][:k] + T['order'][:i+1] + [u, R] + T['order'][i+1:] + Bz['order'][k:]
    Z['edges'] = [list(e) for e in Bz['edges']] + [list(e) for e in T['edges']]
    Z['edges'] += [[None, (A, 'top', 1), (u, 'bot', 0)], [None, (u, 'bot', 0), (R, 'bot', 0)],
                   [None, (u, 'bot', 0), (Bz['root'], 'free', 1)]]
    Z['root'] = R
    return Z

def top(N, z, m, sig, used=None):
    """labellings of N with its root on top at z, the edges above the root's block able to move by sig"""
    if N.leaf:
        yield from ends(N.size, z, Q(1), m - 1, sig); return
    w, mc = N.w, m + N.w
    for P, F in (N.kids, N.kids[::-1]):                                  # page eight's two rows
        for above in (False, True):
            if above and sig and not F.leaf: continue
            t = z - w if above else z - w - F.size
            x = P.size + w - t if above else F.size - t
            if not (0 < t <= P.size and 0 < x < F.size): continue
            for TP in (ends(P.size, t, w, m, sig) if P.leaf else islice(top(P, t, mc, sig + w if sig else 0), 1)):
                for TF in free(F, x, mc):
                    Z = done(ride.join(ride.copy(TP), ride.copy(TF), w, above), m)
                    if Z and ride.rootpos(Z) == z:
                        if used is not None: used.append('F above' if above else 'F below')
                        yield Z
    for S, B in lop(N):
        v = 8*w if B.leaf else B.w                                      # inside: S above B's root block
        for t in (v/2,):
            for Bz in islice(top(B, z - t - w, mc, sig + S.size + w), 1):
                for T in ends(S.size, t, w, m, sig):
                    Z = done(insert(Bz, T, w, False), m)
                    if Z and ride.rootpos(Z) == z:
                        if used is not None: used.append('inside')
                        yield Z
        if not sig:                                                      # upside down: S below B's parent stretch
            y = z - S.size - w
            if 0 < y < B.size:
                for Bz in islice(top(B, B.size - y, mc, S.size + w), 1):
                    Z = done(insert(flip(Bz), ride.whole(S.size), w, True), m)
                    if Z and ride.rootpos(Z) == z:
                        if used is not None: used.append('upside down')
                        yield Z

def first(N, z, used=None):
    for Z in top(N, z, MU, 0, used): return Z
    return None
