import random, sys
from cons import *
def vectors(J, lo, hi):
    from itertools import combinations_with_replacement as cwr
    return cwr(range(hi, lo - 1, -1), J)
tot = 0; hyp = 0; bad = 0
for J, H in [(5, 9), (7, 6), (9, 5), (11, 4), (13, 3), (15, 3)]:
    for sz in vectors(J, 2, H):
        r = build_U5(J, list(sz))
        if r is None: continue
        hyp += 1
        core, dealt = r
        got = sizes_of(core, dealt)
        assert sorted(got) == sorted(sz)
        err = full_check(J, list(sz), core, dealt)
        if err: bad += 1; print("U5 FAIL", J, sz, err)
    print("J", J, "H", H, "cumulative built", hyp, "fails", bad)
# random large J
rnd = random.Random(7); nr = 0
for _ in range(300):
    J = rnd.choice(range(5, 260, 2))
    r = rnd.randint(1, 6)
    vals = sorted(rnd.sample(range(2, 40), r), reverse=True)
    # random multiplicities: n_1 odd, others even, sum J
    ns = [0] * r
    ok = False
    for _t in range(100):
        ns = [1 + 2 * rnd.randint(0, J) for _ in range(1)] + [2 * rnd.randint(1, J) for _ in range(r - 1)]
        if sum(ns) == J: ok = True; break
    if not ok:
        # construct directly
        ns = [1] + [0] * (r - 1); rem = J - 1
        if rem % 2: continue
        # spread pairs
        pairs = rem // 2
        for _ in range(pairs): ns[rnd.randrange(r)] += 2 if False else 0
        cuts = sorted(rnd.randint(0, pairs) for _ in range(r - 1)); prev = 0; parts = []
        for c in cuts + [pairs]: parts.append(c - prev); prev = c
        ns = [1 + 2 * parts[0]] + [2 * x for x in parts[1:]]
    if any(n == 0 for n in ns[1:]) : 
        vv = [v for v, n in zip(vals, ns) if n > 0]; nn = [n for n in ns if n > 0]
    else: vv, nn = vals, ns
    sz = []
    for v, n in zip(vv, nn): sz += [v] * n
    assert len(sz) == J
    rr = build_U5(J, sz)
    assert rr is not None
    err = full_check(J, sz, *rr)
    nr += 1
    if err: bad += 1; print("U5 rand FAIL", J, err)
print("U5 exhaustive built:", hyp, " random large:", nr, " fails:", bad)
