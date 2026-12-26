"""Theorem 2 at its boundary: |T0| = 2 s1, s' = s_i wherever possible, sizes may go down, both colours used. usage: t2.py seed rows"""
import sys, random
from own import *
rng = random.Random(int(sys.argv[1])); N = int(sys.argv[2])
P = {n: [w for w in words(n) if good(w)] for n in range(16, 25)}
def oddnode(par): d = degs(par); t = [i for i, x in enumerate(d) if x == 2]; return t[0] if len(t) == 1 else -1
def outer(par, x, E, f, y, alpha):
    """hang the tree (E, f) by y inside a new caterpillar at x; None if the distance is too large"""
    b = len(f); c = colours(par); s = c.count(c[x]); g = f
    if alpha:                                   # turn so that y is a high node
        nb = next(q if p == y else p for p, q in E if y in (p, q))
        if f[y] < f[nb]: g = [b - 1 - v for v in f]
    elif f[y] < b - 1 - f[y]: g = [b - 1 - v for v in f]
    d = b - 1 - g[y]
    if d > s - 1: return None
    r = solve([(par, {x: s - 1 - d})])[0]; assert not isinstance(r, str), (r, par, x, s - 1 - d)
    E2, h = join(edges(par), numbers(par, r, c[x]), x, E, g, y, s); return E2, h, d == s - 1
rows = steps = eq = down = tight = flips = 0; big = 0
for it in range(N):
    alpha = it % 2 == 1; k = rng.randint(2, 6); E = None; prev = None; size = 0
    for i in range(k):
        while True:
            n = rng.choice([18, 20, 22, 24, 16]) if alpha else rng.randint(16, 24); w = rng.choice(P[n]); par = tree(w)[1]; c = colours(par)
            if alpha and (2 * c.count(0) != n or n < size): continue
            x = rng.randrange(n); s = c.count(c[x])
            if x == oddnode(par): continue
            if i == 0: break
            pc = colours(prev); y = rng.randrange(len(prev)); s1 = pc.count(pc[y])
            if s1 == s or (s1 < s and rng.random() < .1): eq += s1 == s; down += n < len(prev); flips += pc[y] != pc[px]; break
        if i == 0:
            if alpha: r = solve([(par, {})])[0]; E, f = edges(par), numbers(par, r, 0); prev, px, size = par, x, n; continue
            b = 2 * s; E = random_graceful(b, rng); f = list(range(b)); y = rng.choice([s - 1, s])   # the middle of T0
        o = outer(par, x, E, f, y, alpha); assert o, "distance too large"
        E, f, t = o; prev, px, size = par, x, n; steps += 1; tight += t
        assert (is_alpha if alpha else is_graceful)(len(f), E, f)
    rows += 1; big = max(big, len(f))
print(f"rows {rows}, joins {steps}, s' = s {eq}, smaller than the one before {down}, other colour than the last joint {flips}, distance exactly s-1 {tight}, largest {big} nodes: all right")
