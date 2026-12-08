"""E3: buildability of every intermediate of the diameter-4 transfer chain (and of every single
pair sub-step, transferring pairs one at a time in random order)."""
import sys, random
from tlib import alt_seq, choose_keep, peel_batch, graceful, d4_search
rng = random.Random(int(sys.argv[2]) if len(sys.argv) > 2 else 1)
N = int(sys.argv[1])
items = []; tags = []
for t in range(N):
    k = rng.randint(2, 10); beta = rng.randint(0, 5)
    sv = [rng.randint(1, 8) for _ in range(k)]
    if (k + beta) % 2 == 0: beta += 1
    r = d4_search(sv, beta, rng=rng)
    if r is None: continue
    n, E, S, order = r
    # recover kept sets per arm vertex
    kept = {a: [x for (p, x) in E if p == a] for a in S}
    # replay: pool at vertex holder, transferring pair by pair
    holder = 0; pool = set(range(1, n + 1)) - set(S)
    base = {(0, x) for x in S}
    done = set()
    for i, a in enumerate(order):
        A = S[i]
        # transfer pool from holder to A, pair by pair (pairs sum holder + A)
        sig = holder + A
        P = sorted(pool); rng.shuffle(P); moved = set(); cur_hold = set(pool)
        pairs = []
        for x in sorted(pool):
            y = sig - x
            if x < y and y in pool: pairs.append((x, y))
            elif x == y: pairs.append((x,))
        assert sum(len(p) for p in pairs) == len(pool), (pool, sig)
        rng.shuffle(pairs)
        for p in pairs:
            for x in p: cur_hold.discard(x); moved.add(x)
            Ecur = list(base) + list(done) + [(holder, x) for x in cur_hold] + [(A, x) for x in moved]
            assert graceful(n, Ecur)
            items.append((n, Ecur)); tags.append((t, i, 'sub'))
        holder = A
        for x in kept[A]: done.add((A, x))
        pool = pool - set(kept[A])
res = peel_batch(items, 3, 1000)
from collections import Counter
c = Counter(r.split()[0] for r in res)
print('intermediates', len(items), c)
for (it, tg, r) in zip(items, tags, res):
    if not r.startswith('B'):
        print('NOT', tg, r, sorted(it[1])); break
