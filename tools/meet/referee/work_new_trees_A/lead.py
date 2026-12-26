"""Referee's lead: rows B - A1 - A2 - ... - O in which every middle piece hangs by its two spine ends; middle pieces are words over 0,1,2 (README 43.1),
from 19 nodes, ANY sizes, sizes going down; y anywhere up to the last allowed distance G-1; O a good caterpillar of 16+ nodes, x' with at least 6 of its colour.
usage: lead.py seed count"""
import sys, random
from own import *
rng = random.Random(int(sys.argv[1])); N = int(sys.argv[2]); OW = [w for n in (16, 17, 18, 19) for w in words(n) if good(w)]
OW += [w for w in OW if degs(tree(w)[1]).count(2) == 1] * 300
def parity_type(w): # after three letters off each end the rest is a stretch: left out here
    t = w[3:-3]; return all(z == 1 for z in t) or all((z == 2 and k == 0) or (z == 0 and k == 2) for z, k in zip(t, t[1:]))
def rword(n):
    p = rng.choice([(1, 1, 1), (1, 1, 0), (1, 3, 0), (3, 1, 3)])
    while True:
        w = []; m = 0
        while m < n:
            z = rng.choices((0, 1, 2), p)[0]
            if not (z == 0 and w[-2:] == [0, 0]): w.append(z); m += z + 1
        if m == n and not parity_type(w): return w
def step(par, b, a, E, f, y):
    """middle piece round (E, f); returns the new tree with a on 0..5 from an end"""
    n = len(f); c = colours(par); s = c.count(c[b]); d = min(f[y], n - 1 - f[y]); g = f if n - 1 - f[y] == d else [n - 1 - v for v in f]
    q = s - 1 - d; assert q >= 0; same = c[a] == c[b]
    if a is None: P = [None]
    P = [0] if q >= 5 else [5] if q == 0 else [p for p in (1, 2, 3, 4) if not (same and p == q)]
    r = solve([(par, {a: P[0], b: q})], 400000)[0]; assert not isinstance(r, str), (r, par, P, q)
    return join(edges(par), numbers(par, r, c[b]), b, E, g, y, s) + (P[0], q)
rows = joins = small = 0; big = 0; odd = 0
for it in range(N):
    sizes = sorted((rng.randint(25, 38) for _ in range(rng.randint(1, 3))), reverse=True); E = None
    for j, n in enumerate(sizes):
        w = rword(n); _, par, sp = tree(w); c = colours(par); b, a = sp[-1], sp[0]; G = c.count(c[b])
        if j == 0: d = rng.choice([G - 1, G - 2, G - 1 - rng.randint(0, 4), rng.randrange(G)]); bb = 2 * d + 1 + rng.randint(1, 4); E, f, y = random_graceful(bb, rng), list(range(bb)), d
        E, f, p, q = step(par, b, a, E, f, y); y = a; joins += 1; small += q < 5; assert is_graceful(len(f), E, f)
    while True:
        w = rng.choice(OW); par = tree(w)[1]; c = colours(par); D = degs(par); x = D.index(2) if D.count(2) == 1 else rng.randrange(len(c)); s = c.count(c[x]); m = len(f); d = min(f[y], m - 1 - f[y])
        if s >= 6 and not (D.count(2) == 1 and d % 2): break
    odd += D.count(2) == 1; g = f if m - 1 - f[y] == d else [m - 1 - v for v in f]
    r = solve([(par, {x: s - 1 - d})])[0]; assert not isinstance(r, str); E, f = join(edges(par), numbers(par, r, c[x]), x, E, g, y, s)
    assert is_graceful(len(f), E, f); rows += 1; big = max(big, len(f))
print(f"rows {rows}, middle pieces {joins}, of these with b on 0..4 {small}, O by its odd node {odd}, largest {big} nodes: all right")
