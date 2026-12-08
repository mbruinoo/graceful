"""E4: in the diameter-4 chain, for each single pair (or single leaf) sub-transfer h -> A:
(a) are the moved leaves removable before AND after (condition C1)?
(b) can the whole set T of moved-so-far leaves be removed (only removing T-leaves) before and after?"""
import sys, random
from collections import Counter
from tlib import alt_seq, d4_search, graceful
from tstep import removable_set
rng = random.Random(int(sys.argv[2]) if len(sys.argv) > 2 else 1)
N = int(sys.argv[1])

def remove_set_ok(m, E, T):
    """Remove leaves of T greedily (only T-leaves); exact by the diamond lemma."""
    E = frozenset((min(a, b), max(a, b)) for a, b in E); T = set(T)
    while T:
        R = removable_set(m, E) & T
        if not R: return False
        g = min(R); f = lambda x: x - 1 if x > g else x
        E = frozenset((f(a), f(b)) for a, b in E if g not in (a, b)); T = {f(x) for x in T if x != g}; m -= 1
    return True

c = Counter()
for t in range(N):
    k = rng.randint(2, 8); beta = rng.randint(0, 4)
    sv = [rng.randint(1, 7) for _ in range(k)]
    if (k + beta) % 2 == 0: beta += 1
    r = d4_search(sv, beta, rng=rng)
    if r is None: continue
    n, E, S, order = r
    kept = {a: [x for (p, x) in E if p == a] for a in S}
    holder = 0; pool = set(range(1, n + 1)) - set(S); base = {(0, x) for x in S}; done = set()
    for i, a in enumerate(order):
        A = S[i]; sig = holder + A
        pairs = [(x, sig - x) for x in sorted(pool) if x < sig - x and sig - x in pool] + [(x,) for x in pool if 2 * x == sig]
        rng.shuffle(pairs); moved = set(); hold = set(pool)
        for p in pairs:
            before = list(base) + list(done) + [(holder, x) for x in hold] + [(A, x) for x in moved]
            for x in p: hold.discard(x); moved.add(x)
            after = list(base) + list(done) + [(holder, x) for x in hold] + [(A, x) for x in moved]
            Rb = removable_set(n, frozenset((min(a, b), max(a, b)) for a, b in before))
            Ra = removable_set(n, frozenset((min(a, b), max(a, b)) for a, b in after))
            c1 = all(x in Rb for x in p) and all(x in Ra for x in p)
            c['pairs'] += 1; c['C1'] += c1
            c['before_rem'] += all(x in Rb for x in p); c['after_rem'] += all(x in Ra for x in p)
            if len(p) == 2:
                c['setT_before_after'] += remove_set_ok(n, before, p) and remove_set_ok(n, after, p)
        holder = A
        for x in kept[A]: done.add((A, x))
        pool = pool - set(kept[A])
print(dict(c))
