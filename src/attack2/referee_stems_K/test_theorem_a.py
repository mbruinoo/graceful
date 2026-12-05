"""Theorem A: build from the report text + README formulas and check every result
against the definition. Also: nesting <=> parity condition, and the 878 count."""
import sys, random
from itertools import combinations_with_replacement as cwr
from collections import Counter
from core import *


def run(J, sizes, seamcheck=True):
    P = theorem_a(J, sizes)
    if P is None:
        return None
    err = check(P, sizes)
    assert err is None, (J, sizes, err)
    # the offset-J seam survives
    if seamcheck:
        p, tau = base(J, min(sizes))[1]
        assert (p, tau) in seams(P)
    return P


def nest_ok(J, sizes):
    cnt = Counter(sizes)
    v = sorted(cnt, reverse=True)
    N = [sum(cnt[x] for x in v[:j + 1]) for j in range(len(v))]
    U = [set(interval(x)) for x in N]
    return all(U[j] <= U[j + 1] for j in range(len(U) - 1))


ranges = {3: 9, 4: 8, 5: 7, 6: 6, 7: 6, 8: 5, 9: 4, 11: 3, 12: 3, 13: 3}
tot = 0
for J, S in ranges.items():
    c = 0
    for sz in cwr(range(1, S + 1), J):
        e = eligible(J, sz)
        if e:
            assert run(J, list(sz)) is not None
            c += 1
        # parity condition <=> nesting (when a base exists for min size)
        par = sum(1 for v in Counter(sz).values() if v % 2) == (J % 2)
        assert par == nest_ok(J, sz), (J, sz)
    tot += c
    print("J=%d sizes<=%d: %d eligible, all pass" % (J, S, c))
print("total eligible in the report's ranges:", tot)

# bigger exhaustive ranges
big = {3: 25, 4: 14, 5: 11, 6: 10, 7: 8, 8: 7, 9: 6, 12: 4, 13: 4, 16: 3, 17: 3}
for J, S in big.items():
    c = 0
    for sz in cwr(range(1, S + 1), J):
        if eligible(J, sz):
            run(J, list(sz)); c += 1
    print("J=%d sizes<=%d: %d eligible, all pass" % (J, S, c))

# random large
rng = random.Random(7)
Js = [J for J in range(3, 62) if J % 4 != 2 or J == 6]
c = 0
while c < 3000:
    J = rng.choice(Js)
    r = rng.randint(1, min(J, 6))
    vals = rng.sample(range(1, 41), r)
    sz = [rng.choice(vals) for _ in range(J)]
    if not eligible(J, sz):
        continue
    run(J, sz, False); c += 1
print("random: 3000 eligible vectors, J<=61, sizes<=40, all pass")
