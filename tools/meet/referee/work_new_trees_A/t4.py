"""Theorem 4: x = last spine node on EVERY place. usage: t4.py nodes count seed [miss]"""
import sys, random
from own import *
n, N = int(sys.argv[1]), int(sys.argv[2]); rng = random.Random(int(sys.argv[3]))
def rword():
    p = rng.choice([(1, 1, 1), (3, 1, 3), (1, 3, 1), (4, 1, 6), (1, 0, 1)])
    while True:
        w = []; m = 0
        while m < n:
            z = rng.choices((0, 1, 2), p)[0]
            if z == 0 and w[-2:] == [0, 0]: continue
            w.append(z); m += z + 1
        if m == n: return w
def missed(w):  # the exact list found with par4.cpp
    w = [0, 0] + w[1:] if w[0] == 1 else w; i = 2 if w[:2] == [0, 0] else 0
    if w[0] == 0 and all(z == 1 for z in w[1:]): return True
    if not i: return False
    t = "".join(map(str, w[2:])); return any(t == ("20" * n)[:len(t) - len(e)] + e and len(t) > len(e) for e in ("", "1", "0", "10", "100"))
req = []; W = []
while len(W) < N:
    w = rword()
    if not missed(w): W.append(w)
for w in W:
    _, par, sp = tree(w); c = colours(par); x = sp[-1]
    for q in range(c.count(c[x])): req.append((par, {x: q}, w))
R = solve([r[:2] for r in req], 400000); made = 0
for (par, f, w), r in zip(req, R):
    if isinstance(r, str): print("NOT FOUND", r, "".join(map(str, w)), f); continue
    assert is_places(par, r); x, q = next(iter(f.items())); c = colours(par); s = c.count(c[x]); d = s - 1 - q; b = 2 * s
    E, h = join(edges(par), numbers(par, r, c[x]), x, random_graceful(b, rng), list(range(b)), b - 1 - d, s); assert is_graceful(n + b, E, h); made += 1
print(f"n={n}: {len(W)} words, {len(req)} (word, place), joined with |B|=2s {made}: all right")
