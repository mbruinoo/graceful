# Root, hubs under the root (any number), each hub with any number of pieces of exactly g >= 2 nodes (any shapes).
# Checks the numbering of BELOW_SQRT.md: one-to-one, hub edges = the top lengths, largest |e| <= g + 8.
# usage: python3 below.py
import math, random
def piece(g, shape, rng):
    par = [-1] + [0 if shape == "star" else i-1 if shape == "path" else rng.randrange(i) for i in range(1, g)]
    col = [0]*g
    for i in range(1, g): col[i] = col[par[i]] ^ 1
    return par, col
def run(degs, g, shape, rng):
    sigma = len(degs); k = sum(degs); n = 1 + sigma + k*g
    x = {("root",): n-1}
    edges = []
    for j in range(sigma):
        x["hub", j] = sigma-1-j; edges.append((("root",), ("hub", j)))
    lo, hi, nlow, i = sigma, n-2, 0, 0
    for j, d in enumerate(degs):
        for _ in range(d):
            par, col = piece(g, shape, rng)          # node 0 is joined to the hub
            P = lo - sigma
            rootlow = nlow*g < P + j                 # the rule
            nlow += rootlow
            for v in range(g):
                if (col[v] == 0) == rootlow: x[i, v] = lo; lo += 1
                else: x[i, v] = hi; hi -= 1
            edges.append((("hub", j), (i, 0)))
            edges += [((i, v), (i, par[v])) for v in range(1, g)]
            i += 1
    assert sorted(x.values()) == list(range(n)) and len(edges) == n-1
    c = [0]*(n+1)
    for u, v in edges: c[abs(x[u]-x[v])] += 1
    assert all(c[t] >= 1 for t in range(n-sigma, n))
    s = m = 0
    for t in range(n-2, -1, -1):
        s += c[t+1]; m = max(m, abs(s - (n-1-t)))
    return n, m
rng = random.Random(1)
for g in (2, 3, 5, 12, 50):
    worst = 0; cases = 0
    for trial in range(400):
        sigma = rng.choice((1, 2, 3, 10, 30, 100))
        kind = rng.choice(("equal", "random", "onebig", "halves"))
        D = rng.choice((1, 3, 20, 100))
        degs = {"equal": [D]*sigma, "random": [rng.randint(1, D) for _ in range(sigma)],
                "onebig": [1]*(sigma-1) + [50*D], "halves": [1]*(sigma//2) + [D]*(sigma - sigma//2)}[kind]
        if rng.random() < .5: degs.reverse()
        if sum(degs)*g > 200000: continue
        n, m = run(degs, g, rng.choice(("path", "star", "random")), rng)
        worst = max(worst, m); cases += 1
        assert m <= g + 8, (g, degs, m)
    print(f"pieces of {g:2d} nodes: {cases} trees, largest |e| = {worst} (proved bound {g+8})")
for r in (100, 1000):
    n, m = run([r]*r, 2, "path", rng)
    print(f"{r} hubs with {r} legs of 2 each, n = {n}: largest |e| = {m}  (sqrt n = {math.isqrt(n)})")
