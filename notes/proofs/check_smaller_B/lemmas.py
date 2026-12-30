#!/usr/bin/env python3
"""Reader B: the trees with few inner nodes (section 5 of smaller_B_30dec.md), and
the counts behind them.  Standard library only.  Control: one +/- pair broken."""
import random, sys, itertools

def add(a, b, d): return tuple((x + y) % q for x, y, q in zip(a, b, d))
def neg(a, d): return tuple((-x) % q for x, q in zip(a, d))

def tree(n, i, rng):
    """inner nodes 0..i-1 (parent smaller), leaves i..n-1"""
    par = [-1] * n
    mode = rng.randrange(3)
    for v in range(1, i):
        par[v] = v - 1 if mode == 0 else (0 if mode == 1 else rng.randrange(v))
    haskid = [False] * i
    for v in range(1, i): haskid[par[v]] = True
    need = [v for v in range(i) if not haskid[v]]
    if i > 1 and sum(1 for v in range(1, i) if par[v] == 0) == 1 and 0 not in need: need.append(0)
    w = i
    for v in need:
        par[w] = v; w += 1
    heavy = rng.randrange(i)
    while w < n:
        par[w] = heavy if rng.random() < 0.5 else rng.randrange(i); w += 1
    deg = [0] * n
    for v in range(1, n): deg[v] += 1; deg[par[v]] += 1
    assert sum(1 for v in range(n) if deg[v] > 1) == i or n <= 2
    return par, deg

def run(d, diff, n, i, rng, broken=False):
    G = list(itertools.product(*[range(q) for q in d])); k = len(G)
    zero = G[0]
    par, deg = tree(n, i, rng)
    col = [0] * n
    for v in range(1, n): col[v] = 1 - col[par[v]]
    N = {a: n // k for a in G}
    for a in G[:n % k]: N[a] += 1
    x = [None] * n
    for v in range(i): x[v] = zero
    top = 0
    left = dict(N); left[zero] -= i
    assert left[zero] >= 0
    leaves = list(range(i, n))
    if not diff or k == 2:
        pool = [a for a in G for _ in range(left[a])]
        rng.shuffle(pool)
        for v, a in zip(leaves, pool): x[v] = a
    else:
        top = max((0, 1), key=lambda c: sum(1 for v in leaves if col[v] == c))
        bot = [v for v in leaves if col[v] != top]
        s = n // k
        B = []
        if len(bot) % 2: B.append(zero)
        seen = set()
        for y in G[1:]:
            if y in seen: continue
            my = neg(y, d); seen |= {y, my}
            if y != my:
                t = min(s, (len(bot) - len(B)) // 2)
                B += [y, my] * t
            else:
                t = min(s - s % 2, len(bot) - len(B))
                B += [y] * t
        assert len(B) == len(bot), "not enough symmetric numbers"
        if broken and len(B) < 2: return None
        if broken:
            j = next(j for j, y in enumerate(B) if y != zero and y != neg(y, d))
            B[j] = neg(B[j], d)
        for v, a in zip(bot, B): x[v] = a; left[a] -= 1
        if not broken: assert min(left.values()) >= 0
        pool = [a for a in G for _ in range(max(left[a], 0))]
        rest = [v for v in leaves if col[v] == top]
        if len(pool) != len(rest): return False
        for v, a in zip(rest, pool): x[v] = a
    # recount from the definition
    nc = {a: 0 for a in G}; ec = {a: 0 for a in G}
    for v in range(n): nc[x[v]] += 1
    for v in range(1, n):
        p = par[v]
        if diff:
            a, b = (x[v], x[p]) if col[v] == top else (x[p], x[v])
            ec[add(a, neg(b, d), d)] += 1
        else:
            ec[add(x[v], x[p], d)] += 1
    if diff:
        m = n - 1
        wn = {a: 0 for a in G}; we = {a: 0 for a in G}
        for t in range(m + 1):
            wn[(t % k,)] += 1
            if t: we[(t % k,)] += 1
        return nc == wn and ec == we
    return max(nc.values()) - min(nc.values()) <= 1 and max(ec.values()) - min(ec.values()) <= 1

rng = random.Random(7)
bad = 0; cnt = 0
for d in [(2,), (3,), (4,), (5,), (6,), (7,), (8,), (13,), (16,), (2, 2), (2, 4), (3, 3), (2, 2, 2), (4, 4)]:
    k = 1
    for q in d: k *= q
    for diff in ([False, True] if len(d) == 1 else [False]):
        for it in range(150):
            n = rng.randrange(6 * k, 6 * k + 40 * k)
            imax = n // k - 3
            i = imax if it % 2 == 0 else rng.randrange(1, imax + 1)
            if i < 2: i = 2
            cnt += 1
            bad += not run(d, diff, n, i, rng)
print(f"lemmas: {cnt} trees, {bad} wrong")
ok = bad == 0
fails = tot = 0
for k in (3, 4, 5, 8, 13):
    for it in range(60):
        n = rng.randrange(6 * k, 30 * k)
        r = run((k,), True, n, max(2, n // k - 3), rng, broken=True)
        if r is None: continue   # no pair of bottom leaves to turn
        tot += 1
        fails += not r
print(f"control, one +/- pair turned: {fails} of {tot} fail")
ok &= fails == tot > 0
# the room for symmetric numbers on the bottom leaves, every k <= 300 and n from 6k
short = 0
for k in range(3, 301):
    for n in range(6 * k, 14 * k):
        s = n // k
        cap = 2 * s * ((k - 1) // 2) + (s - s % 2 if k % 2 == 0 else 0)
        half = n // 2
        short += cap < half - half % 2
print(f"room on bottom leaves, k <= 300: short in {short} cases")
sys.exit(0 if ok and short == 0 else 1)
