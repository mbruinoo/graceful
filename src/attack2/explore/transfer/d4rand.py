"""E8: diameter-4 chains with RANDOM kept pairs (any symmetric choice), random arm orders allowed
(not only odd-first): is every labelling the chain produces buildable?
usage: python3 d4rand.py NTREES KMAX SMAX SEED"""
import sys, random
from collections import Counter
from tlib import d4_chain, peel_batch, graceful
N, KM, SM, seed = map(int, sys.argv[1:5]); rng = random.Random(seed)
items = []; meta = []; c = Counter()
while len(items) < N:
    k = rng.randint(2, KM); beta = rng.randint(0, 6)
    if (k + beta) % 2 == 0: beta += 1
    sv = [rng.randint(1, SM) for _ in range(k)]
    if rng.random() < 0.5:
        sv.sort(key=lambda s: (s % 2 == 0, rng.random()))   # H-H order: odd first
    for attempt in range(30):
        r = d4_chain(sv, ['random'] * k, beta)
        if r: break
    if not r: c['nochain'] += 1; continue
    n, E, S = r; assert graceful(n, E)
    items.append((n, E)); meta.append((beta, sv))
res = peel_batch(items, 2, 1000)
for (n, E), mt, r in zip(items, meta, res):
    c[r.split()[0]] += 1
    if not r.startswith('B'): print('NOT', mt, r, sorted(E))
print('vertices', min(n for n, e in items) + 1, '-', max(n for n, e in items) + 1, dict(c))
