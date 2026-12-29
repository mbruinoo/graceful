# LONG_ARMS_13.md: a small end stretch S at a junction beside a junction B of two much longer end stretches X >= Y.
# Every structure is built from scratch in exact fractions, its edges matched to boundaries (longarms9/moves.match),
# then halfway and conditions (a)-(d) are re-checked (longarms12/three.conditions).
import sys, random
from fractions import Fraction as Q
sys.path.insert(0, '../longarms6'); sys.path.insert(0, '../longarms9'); sys.path.insert(0, '../longarms12')
import ride
from moves import match
from three import stretch3, conditions
W = Q(1)                    # parent stretch of N
WB = 4*W                    # parent stretch of B (4 times N's)
MU = W/20
AE = 3*W                   # length of the short piece used in three-piece stretches
MN = MU + W/3               # margin N keeps, so that it can be used below further junctions

def done(Z, m=MU):
    """match edges, check halfway and (a)-(d) with margin m; the structure or None"""
    Z['edges'] = [list(e) for e in Z['edges']]
    if not match(Z): return None
    try: conditions(Z, m)
    except AssertionError: return None
    return Z

def stretches(s, t):
    """the end stretch of length s with its root on top at t: two pieces, or three"""
    if t == s: yield ride.whole(s); return
    if 0 < t < s and 2*t != s: yield ride.stretch(s, t)
    if 3*AE <= t <= s - 2*AE: yield stretch3(s, t, AE)

def Bs(X, Y, z):
    """labellings of B (junction over end stretches X and Y) with its root on top at z: the four orders"""
    for P, F, row in ((Y, X, 'R1'), (X, Y, 'R3'), (X, Y, 'R2'), (Y, X, 'R4')):
        above = row in ('R1', 'R3')
        t = z - WB if above else z - WB - F
        q = P + WB - t if above else F - t                  # where the other branch's free root then is
        if not (0 < t <= P and 0 < q < F): continue
        for S in stretches(P, t):
            Z = done(ride.join(S, ride.whole(F), WB, above), m=MU)
            if Z and ride.rootpos(Z) == z: yield Z

def inside(B, S, t):
    """the new order R10: S (root on top at t, then u and the parent stretch) put into the gap just above B's root block;
    B's root is set free inside its block."""
    for T in stretches(S, t):
        A = T['root']; Z = {'ln': {**B['ln'], **T['ln']}, 'junction': set(B['junction'] | T['junction']), 'edges': []}
        u = ride.new(Z, 0, True); R = ride.new(Z, W); i = T['order'].index(A); j = B['order'].index(B['root'])
        line = T['order'][:i+1] + [u, R] + T['order'][i+1:]
        Z['order'] = B['order'][:j+1] + line + B['order'][j+1:]
        Z['edges'] = [list(e) for e in B['edges']] + [list(e) for e in T['edges']]
        Z['edges'] += [[None, (A, 'top', 1), (u, 'bot', 0)], [None, (u, 'bot', 0), (R, 'bot', 0)],
                       [None, (u, 'bot', 0), (B['root'], 'free', 1)]]
        Z['root'] = R
        Z = done(Z, MN)
        if Z: yield Z

T1S = (2*W, 7*W/2, W/2, W/8)  # the place in S used by R10 (B's root is then T1 below the top of its block)

def N(X, Y, S, z, use_inside=True):
    """a labelling of N = junction over S and B with its root on top at z; (name, structure) or None"""
    size = X + Y + WB                                        # |B|
    if use_inside:
        for t1 in T1S:
            for B in Bs(X, Y, z - t1 - W):
                for Z in inside(B, S, t1):
                    if ride.rootpos(Z) == z: return 'R10', Z
    for row in ('R1', 'R2', 'R3', 'R4'):
        above = row in ('R1', 'R3')
        if row in ('R2', 'R3'):                              # B first, S set free whole
            zb = z - W if above else z - W - S
            x = size + W - zb if above else S - zb
            if not (0 < x < S): continue
            for B in Bs(X, Y, zb):
                Z = done(ride.join(B, ride.whole(S), W, above), MN)
                if Z and ride.rootpos(Z) == z: return row, Z
        else:                                                # S first, B set free
            t = z - W if above else z - W - size
            x = S + W - t if above else size - t
            if not (0 < t <= S and 0 < x < size): continue
            for off in (Q(1, 2), Q(1, 4), Q(3, 4)):
                for B in Bs(X, Y, x + off*WB):
                    for T in stretches(S, t):
                        Z = done(ride.join(T, B, W, above), MN)
                        if Z and ride.rootpos(Z) == z: return row, Z
    return None
