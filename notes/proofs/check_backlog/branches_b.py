"""Item 2, from the statement in ../backlog_23dec.md. Every labelled tree is a list of edges on slots 0..n-1.
Host: alpha, r with t nodes of its side between it and the gap. Branch: s nodes, root on label t. A pair: alpha, same number of low labels. Odd one: graceful only.
The big labelling is built from the windows, then judged by the definition alone: numbers 0..N-1 once, lengths 1..N-1 once, and the abstract tree is the host with the branches hung on r."""
import random, sys, itertools
from collections import defaultdict
def istree(n, E):
    p = list(range(n))
    def f(x):
        while p[x] != x: x = p[x]
        return x
    for a, b in E:
        a, b = f(a), f(b)
        if a == b: return False
        p[a] = b
    return len(E) == n - 1
def allgraceful(n):
    return [E for c in itertools.product(*[range(n - k) for k in range(1, n)]) for E in [[(i, i + k) for k, i in enumerate(c, 1)]] if istree(n, E)]
def lam(n, E):
    """number of low labels if alpha, else None (one node: 1 low, or 0 low; both allowed, see lows)"""
    lo = max(a for a, b in E) + 1; return lo if lo <= min(b for a, b in E) else None
def lows(n, E): return [0, 1] if n == 1 else [l for l in [lam(n, E)] if l is not None]
def build(h, HE, hl, r, s, pairs, mid):
    """hl low labels in the host. r on either side."""
    m = 2 * len(pairs) + (mid is not None); W = m * s; N = h + W
    if r < hl:                                                   # turn the picture over so that r is high
        HE = [(h - 1 - b, h - 1 - a) for a, b in HE]; r = h - 1 - r; hl = h - hl
    up = lambda v: v if v < hl else v + W
    names = {("H", v): up(v) for v in range(h)}; T = [(("H", a), ("H", b)) for a, b in HE]; t = r - hl
    for i, (G, G2, l) in enumerate(pairs):
        lo, hi = hl + i * s, hl + (m - 1 - i) * s; rootlow = t < l
        for tag, E, own, other in (((i, 0), G, lo, hi), ((i, 1), G2, hi, lo)):
            for v in range(s): names[(tag, v)] = (own if (v < l) == rootlow else other) + v
            T += [((tag, a), (tag, b)) for a, b in E] + [(("H", r), (tag, t))]
    if mid is not None:
        for v in range(s): names[("M", v)] = hl + (m // 2) * s + v
        T += [(("M", a), ("M", b)) for a, b in mid] + [(("H", r), ("M", t))]
    ok = sorted(names.values()) == list(range(N)) and sorted(abs(names[a] - names[b]) for a, b in T) == list(range(1, N))
    ix = {k: i for i, k in enumerate(names)}
    assert istree(N, [(ix[a], ix[b]) for a, b in T]); return ok, N
def rand(n, l=None):
    """random graceful tree on slots; with l low labels if l is given"""
    while True:
        p = list(range(n)); E = []
        def f(x):
            while p[x] != x: x = p[x]
            return x
        for k in range(n - 1, 0, -1):
            c = [i for i in range(n - k) if (l is None or i < l <= i + k) and f(i) != f(i + k)]
            if not c: break
            i = random.choice(c); p[f(i)] = f(i + k); E.append((i, i + k))
        else: return E
random.seed(23)
G = {n: allgraceful(n) for n in range(1, 7)}
# 1. exhaustive: hosts to 5 nodes, one or two branches (m = 1, 2) of up to 5 nodes, m = 3 with branches of up to 4
cnt = bad = 0; mm = defaultdict(int); ctrl = ctrlok = 0
hosts = [(h, E, l, r) for h in range(1, 6) for E in G[h] for l in lows(h, E) for r in range(h)]
hosts1 = []; seen = set()
for h, E, l, r in hosts:
    if (h, l, r) not in seen: seen.add((h, l, r)); hosts1.append((h, E, l, r))
for s in range(1, 6):
    P = [(A, B, l) for A in G[s] for B in G[s] for l in lows(s, A) if l in lows(s, B)]
    for h, E, l, r in (hosts if s < 5 else hosts1):
        t = (l - 1 - r) if r < l else r - l
        if t >= s: continue
        for M in G[s]: ok, N = build(h, E, l, r, s, [], M); cnt += 1; bad += not ok; mm[1] += 1
        for p in P:
            ok, N = build(h, E, l, r, s, [p], None); cnt += 1; bad += not ok; mm[2] += 1
            if s < 5 and h < 5:
                for M in G[s][:6]: ok, N = build(h, E, l, r, s, [p], M); cnt += 1; bad += not ok; mm[3] += 1
        if s < 5:
            for A in G[s]:
                for B in G[s]:                                   # control: different numbers of low labels, forced into the same windows
                    for la in lows(s, A):
                        if lows(s, B) and la not in lows(s, B): ctrl += 1; ctrlok += build(h, E, l, r, s, [(A, B, la)], None)[0]
print(f"small cases, all: {cnt} {dict(mm)}, wrong {bad}; control outside the hypothesis: {ctrlok} of {ctrl} graceful")
# 2. random, large
big = 0; bad = 0; off = 0; unl = 0; orig = 0
for _ in range(int(sys.argv[1])):
    s = random.randint(1, 14); t = random.randrange(s); h = t + 1 + random.randint(1 if t else 0, 8)
    hl = random.choice([h - f for f in range(t + 1, h + (h == 1))]); HE = rand(h, hl) if h > 1 else []
    r = hl + t
    if random.random() < .5: HE = [(h - 1 - b, h - 1 - a) for a, b in HE]; r = h - 1 - r; hl = h - hl
    m = random.randint(1, 9); pr = []
    for _ in range(m // 2):
        l = random.randint(1, s - 1) if s > 1 else random.randint(0, 1)
        A, B = (rand(s, l), rand(s, l)) if s > 1 else ([], []); pr.append((A, B, l)); unl += A != B
        x = l if t < l else s - l; pl = t if t < l else t - l; off += 2 * pl != x - 1
    ok, N = build(h, HE, hl, r, s, pr, rand(s) if m % 2 else None); bad += not ok; big = max(big, N)
print(f"random: {sys.argv[1]} cases, largest {big} nodes, unlike pairs {unl}, pairs with roots off the middle {off}, wrong {bad}")
for n, E in ((7, "60 05 51 63 32 24"), (9, "08 07 82 26 61 85 53 34")):
    E = [tuple(sorted(map(int, e))) for e in E.split()]; print("printed example", n, istree(n, E) and sorted(b - a for a, b in E) == list(range(1, n)))
