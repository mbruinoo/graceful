# Extreme sizes of the hypotheses: every place outside the four holes must be built by a named row and pass (a)-(d).
import random, sys
from ref15 import *

def run(n, seed, mode):
    rng = random.Random(seed); asked = built = 0; miss = {}
    for k in range(n):
        w = Q(1); v = w*rng.choice((8, 8, 9, 100, 10**6))
        S = v*rng.choice((6400, 6400, 6401, 10**5, 10**9))
        Y = rng.choice((4*S + 12*v, 4*S + 13*v, 10*S, 10**6*S))
        lo, hi = 2*S + 6*v, Y - 2*S - 6*v
        D = rng.choice((lo, hi, (lo + hi)/2, lo + Q(rng.randrange(0, 10**6), 10**6)*(hi - lo)))
        if mode == 'close': D = S/2; 
        if mode == 'far': D = 2*Y
        if mode == 'short': S = v*3
        if mode == 'short': Y = rng.choice((4*S + 12*v, 10*S)); D = 2*S + 6*v
        m = w/5
        N = Lop(Y + D, Y, S, v, w, m, w/20)
        holes = N.holes()
        pts = set()
        brk = [0, v, N.M, 4*v, S, S/2, S - 2*v, v*3, N.B - S, N.B, N.total, N.X, N.Y, 2*N.Y, D, Y - S, X_(N), S + w]
        for p in brk:
            for o in (-4*v, -3*v, -2*v, -v, -w, -m, 0, m, w, 2*w, v, 2*v, 3*v, 4*v, N.M):
                for eps in (-Q(1, 97), 0, Q(1, 97)):
                    pts.add(p + o + eps)
        for a, b in holes: pts |= {a - Q(1, 7), b + Q(1, 7), a, b}
        for _ in range(60): pts.add(Q(rng.randrange(1, int(N.total*7)), 7))
        for z in sorted(pts):
            if not 0 < z <= N.total or any(a <= z <= b for a, b in holes): continue
            asked += 1; ok = False; why = []
            for row in ('inside', 'Bfirst', 'Sfirst'):
                try:
                    Z = N.build(z, row)
                    if Z is None: continue
                    check(Z, N.m, N.mu, z); ok = True; break
                except Fail as e: why.append((row, str(e)))
            built += ok
            if not ok:
                miss.setdefault('z', []).append((float(v), float(S), float(Y), float(D), float(z), why))
    print(mode, f'{n} junctions, {built} of {asked} places built', flush=True)
    for x in miss.get('z', [])[:5]: print('   missed v S Y D z', x)
def X_(N): return N.X - N.Y
for mode, n, seed in (('asstated', 200, 1), ('asstated', 200, 2), ('close', 20, 3), ('far', 20, 4), ('short', 20, 5)):
    run(n, seed, mode)
