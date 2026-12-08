"""E1: diameter-4 transfer labellings, random large trees, buildability by leaf removal.
usage: python3 d4.py NTREES NMIN NMAX SEED [shape]
shape: mix (default; arm sizes from several distributions), small (sizes 1..4), big (few large arms)
"""
import sys, random
from tlib import d4_search, graft_star_at_zero, graceful, peel_batch

N, lo, hi, seed = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
shape = sys.argv[5] if len(sys.argv) > 5 else 'mix'
rng = random.Random(seed)


def rand_tree():
    target = rng.randint(lo, hi)           # vertices
    while True:
        mode = shape if shape != 'mix' else rng.choice(['small', 'big', 'wide', 'even'])
        beta = rng.choice([0, 0, 1, 2, 3, rng.randint(0, 20)])
        sv = []; tot = 1 + beta
        while tot < target:
            if mode == 'small': s = rng.randint(1, 4)
            elif mode == 'big': s = rng.randint(10, 60)
            elif mode == 'even': s = 2 * rng.randint(1, 8)
            else: s = rng.randint(1, 15)
            sv.append(s); tot += s + 1
        if len(sv) >= 2:
            return beta, sv


stats = {}
items = []; meta = []
for t in range(N):
    beta, sv = rand_tree()
    d = beta + len(sv)
    graft = None
    if d % 2 == 0:
        graft = sv[-1]; base = sv[:-1]
    else:
        base = sv
    r = d4_search(base, beta, rng=rng)
    if r is None:
        stats['nogen'] = stats.get('nogen', 0) + 1
        print('NOGEN', beta, sv, flush=True)
        continue
    n, E, S, order = r
    assert graceful(n, E)
    if graft is not None:
        n, E = graft_star_at_zero(n, E, graft)
        assert graceful(n, E)
    items.append((n, E)); meta.append((beta, sv, d % 2, order))
res = peel_batch(items, restarts=10, budget=20000)
for (n, E), (beta, sv, par, order), rr in zip(items, meta, res):
    key = ('odd' if par else 'even') + ':' + rr.split()[0]
    stats[key] = stats.get(key, 0) + 1
    print(n + 1, 'beta', beta, 'k', len(sv), 'deg', 'odd' if par else 'even', rr, 'order', order, flush=True)
print('SUMMARY', stats)
