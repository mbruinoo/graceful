"""Theorem 3, words 1...1: a on 0, b at depth d = the note's bound, and at G-6 (README 43.1), then B inside and O outside. usage: t3.py seed count"""
import sys, random
from own import *
rng = random.Random(int(sys.argv[1])); N = int(sys.argv[2]); O = [w for n in (16, 17, 18) for w in words(n) if good(w)]
made = near = odd = 0; lo = hi = 0; miss = []
for it in range(N):
    n = 27 if it % 3 == 0 else rng.randint(27, 36)
    while True:
        if it % 4 == 0:                          # one marked node only, next to an end or anywhere
            L = rng.randint(14, 19); w = [1] * L; w[rng.choice([1, L - 2, rng.randint(1, L - 2)])] = 0
        else:
            w = [1]; 
            while sum(w) + len(w) < n - 2: c = int(rng.random() < rng.choice([.4, .6, .8])); w.append(1 if w[-2:] == [0, 0] else c)
            w.append(1)
        m = len(w) + sum(w)
        if m >= 27 and 0 in w: break
    _, par, sp = tree(w); c = colours(par); a, b = sp[0], sp[-1]; G = c.count(c[b])
    onlyend = all(i in (1, len(w) - 2) for i, z in enumerate(w) if z == 0)
    for d in {G + 2 - 26 * m // 100, G - 6}:
        r = solve([(par, {a: 0, b: G - 1 - d})], 400000)[0]
        if isinstance(r, str): miss.append((r, w, d, G)); continue
        bb = 2 * d + 1 + rng.randint(0, 5)       # y at distance exactly d
        EB = random_graceful(bb, rng); E, f = join(edges(par), numbers(par, r, c[b]), b, EB, list(range(bb)), bb - 1 - d, G)
        assert is_graceful(m + bb, E, f) and f[a] in (0, m + bb - 1)
        if f[a] == 0: f = [m + bb - 1 - v for v in f]
        w2 = rng.choice(O); p2 = tree(w2)[1]; c2 = colours(p2); dg = degs(p2); x = next((i for i in range(len(c2)) if dg[i] == 2 and dg.count(2) == 1), rng.randrange(len(c2)))
        odd += dg.count(2) == 1; s = c2.count(c2[x]); q = solve([(p2, {x: s - 1})])[0]; assert not isinstance(q, str)
        E, h = join(edges(p2), numbers(p2, q, c2[x]), x, E, f, a, s); assert is_graceful(m + bb + len(c2), E, h)
        made += 1; near += onlyend; lo += d == G + 2 - 26 * m // 100; hi += d == G - 6
print(f"made {made}: at the note's bound {lo}, at G-6 {hi}; every marked node next to an end {near}; O by its odd node {odd}; not found {miss}")
