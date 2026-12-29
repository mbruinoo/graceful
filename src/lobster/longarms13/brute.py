# coarse: S (with u and the parent stretch) put at EVERY gap of B's line, B and S possibly upside down.
# usage: python3 brute.py X Y S z...
import sys, time
from fractions import Fraction as Q
from rows import *

def flip(Z):
    o = {'bot': 'top', 'top': 'bot', 'free': 'free'}
    return {'order': Z['order'][::-1], 'ln': Z['ln'], 'junction': Z['junction'], 'root': Z['root'],
            'edges': [[None, (x[0], o[x[1]], x[2]), (y[0], o[y[1]], y[2])] for _, x, y in Z['edges']]}

def fill(X, Y, S, z, step=1, budget=60):
    size = X + Y + WB; t0 = time.time(); zb = Q(0)
    cands = []                                                  # z_B to try: near the places the gaps could need
    for c in (z, z - S, z - S/2, size, size - WB, z - W, X, Y, X + Y - z if X + Y > z else X, z - 2*S, z + S, size - S, 2*Y, X - Y):
        cands += [c + d for d in (-12, -8, -5, -3, -2, -1, 0, 1, 2, 3, 5, 8, 12, -S/2, S/2)]
    for zb in cands:
        if not 0 < zb <= size or time.time() - t0 > budget: continue
        for B in Bs(X, Y, zb):
            for fb in (False, True):
                BB = flip(B) if fb else B
                lo, _ = ride.lows(BB); hs = [Q(0)] + [lo[b] + BB['ln'][b] for b in BB['order']]
                for j, h in enumerate(hs):
                    for fs in (False, True):
                        t = z - h - W if not fs else (h + S + W) - z            # root's distance inside the S line
                        if not 0 < t <= S: continue
                        for T in stretches(S, t):
                            A = T['root']; Z = {'ln': {**BB['ln'], **T['ln']}, 'junction': set(BB['junction'] | T['junction'])}
                            u = ride.new(Z, 0, True); R = ride.new(Z, W); i = T['order'].index(A)
                            line = {'order': T['order'][:i+1] + [u, R] + T['order'][i+1:], 'ln': Z['ln'], 'junction': Z['junction'], 'root': R,
                                    'edges': [list(e) for e in T['edges']] + [[None, (A, 'top', 1), (u, 'bot', 0)], [None, (u, 'bot', 0), (R, 'bot', 0)]]}
                            if fs: line = flip(line)
                            Z['order'] = BB['order'][:j] + line['order'] + BB['order'][j:]
                            ub = next(1 for _ in [0])
                            ue = [None, (u, 'top' if fs else 'bot', 0), (BB['root'], 'free', 1)]
                            Z['edges'] = [list(e) for e in BB['edges']] + line['edges'] + [ue]
                            Z['root'] = R
                            if not match(Z): continue
                            lo2, _ = ride.lows(Z)
                            if (lo2[R] + (0 if fs else W)) != z: continue
                            try: conditions(Z, MN)
                            except AssertionError: continue
                            return dict(zb=zb, gap=j, gaps=len(hs) - 1, flipB=fb, flipS=fs, t=t, order=Z['order'], R=R)
    return None

if __name__ == '__main__':
    X, Y, S = map(int, sys.argv[1:4])
    for a in sys.argv[4:]:
        z = Q(a); print(a, fill(X, Y, S, z), flush=True)
