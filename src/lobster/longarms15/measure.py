# LONG_ARMS_15.md section 4: when S is tiny no condition on X - Y is needed.  The exact union of the rows' ranges for
# N = (S, (X, Y)) with X/Y from 1 to 2.9; its missing length is compared with sigma = S + w.  Points of the union are
# also built (rows15.py) as a check of the ranges.
import random
from rows15 import *

def union(a):
    out = []
    for l, r in sorted(i for i in a if i[0] <= i[1]):
        if out and l <= out[-1][1]: out[-1] = (out[-1][0], max(out[-1][1], r))
        else: out.append((l, r))
    return out
def cut(a, lo, hi): return [(max(l, lo), min(r, hi)) for l, r in a]

def ends(n, s, sig):
    v, M = n.v, n.M
    if not sig: return [(M, s - v - M), (s, s)]                       # kept inside the ranges of rows15.bee
    return union([(M, (s - sig - M)/2), ((s + M)/2, s - v - sig - M), (3*M + v + sig, s - 2*M - v - sig)])

def bees(n, sig):
    X, Y, v, M, m = n.X, n.Y, n.v, n.M, n.mB; D = X - Y; out = []
    for P, F, above in ((Y, X, True), (X, Y, True), (X, Y, False), (Y, X, False)):
        t = ends(n, P, sig)
        if above:                               # z = t + v, q = P + v - t in [M, F - sig - M]
            out += [(l + v, r + v) for l, r in cut(t, P + v - F + sig + M, P + v - M)]
        else:                                   # z = t + v + F, q = F - t in [M, F - M]
            out += [(l + v + F, r + v + F) for l, r in cut(t, M if not sig else M, F - M)]
    if not sig: out.append((n.B, n.B))
    return union(out)

def nn(n):
    v, w, m, S, B, M = n.v, n.w, n.m, n.S, n.B, n.M
    out = [(l + v/2 + w, r + v/2 + w) for l, r in bees(n, S + w)]
    U0 = bees(n, 0)
    out += cut([(l + w, r + w) for l, r in U0], B + 2*w - S + m, B + 2*w - m)
    out += [(B + w + M, B + w + v - M), (B + w + 3*v, B + w + S - M)]
    return union(out)

def sizes(rng):
    w = Q(1); v = w*rng.choice((8, 20, 100)); S = v*rng.randrange(100, 1000)
    Y = S*rng.randrange(200, 2000); X = Q(int(Y*rng.uniform(1, 2.9)))
    if rng.random() < .2: X = Y + rng.choice((0, S/2, S, 2*S))
    return N(Q(X), Q(Y), Q(S), v, w)

rng = random.Random(1); worst = 0; asked = built = 0
for k in range(400):
    n = sizes(rng); U = nn(n)
    miss = n.total - sum(r - l for l, r in U); worst = max(worst, float(miss/(n.S + n.w)))
    if k < 100:
        for _ in range(12):
            l, r = rng.choice([i for i in U if i[1] - i[0] > 2]); z = l + (r - l)*Q(rng.randrange(1, 1000), 1000)
            if z <= n.B - n.S or z >= n.B: z = z
            asked += 1; built += bool(n.build(z))
print('400 junctions, X/Y to 2.9: most length missing from the union of the rows = %.2f sigma' % worst)
print('points of the union built by rows15.build: %d of %d' % (built, asked))
