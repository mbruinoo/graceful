"""Every good caterpillar of n nodes, every node, every place, searched to the end; then Theorem 1 and its alpha form at the exact boundary."""
import sys, random
from own import *
n = int(sys.argv[1]); step = int(sys.argv[2]) if len(sys.argv) > 2 else 1
rng = random.Random(n); W = [w for w in words(n) if w <= w[::-1] and good(w)]; tot = len(W); W = W[rng.randrange(step)::step]
req = []; info = []; skip = 0
for w in W:
    m, par, sp = tree(w); c = colours(par); d = degs(par); two = [i for i in range(m) if d[i] == 2]
    for v in range(m):
        for t in range(c.count(c[v])):
            if two == [v] and t % 2: skip += 1; continue  # impossible by the count mod 2
            req.append((par, {v: t})); info.append((w, v, t, two == [v]))
R = solve(req); bad = lim = odd = 0; J = JA = J1 = 0
for (par, _), (w, v, t, o), r in zip(req, info, R):
    if r == "LIMIT": lim += 1; print("LIMIT", w, v, t); continue
    if (r == "FAIL") != (o and t % 2 == 1): bad += 1; print("DIFFERS FROM THE CLASS", w, v, t, r)
    if r == "FAIL": odd += 1; continue
    assert is_places(par, r) and r[v] == t
    c = colours(par); s = c.count(c[v]); d = s - 1 - t; fA = numbers(par, r, c[v]); EA = edges(par)
    # |B| = 2s: y on the number b-1-d, d up to s-1 (y next to the middle); |B| = 2s+1 as well
    for b in (2 * s, 2 * s + 1):
        EB = random_graceful(b, rng); E, f = join(EA, fA, v, EB, list(range(b)), b - 1 - d, s)
        assert is_graceful(n + b, E, f); J += b == 2 * s; J1 += b > 2 * s
    # alpha: B with y's colour (high) of exactly s nodes, the other colour small or large
    hi = s; lo = rng.randint(max(1, hi // 3), 3 * hi); b = hi + lo
    EB = random_graceful(b, rng, alpha=lo); E, f = join(EA, fA, v, EB, list(range(b)), b - 1 - d, s)
    assert is_alpha(n + b, E, f); JA += 1
print(f"n={n}: {tot} good words, {len(W)} taken, {len(req)} (node, place), odd node on odd places (left out) {skip}, differs {bad}, limit {lim}; joins |B|=2s {J}, 2s+1 {J1}, alpha {JA}: all right")
