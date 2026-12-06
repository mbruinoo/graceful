import random
from itertools import combinations_with_replacement as cwr
from collections import Counter
from cons import *
certs = load_even_certs("../explore/a4even/certs_A4even.jsonl")
bad = 0; built = 0; nohyp = 0
for J, H in [(8, 6), (14, 4), (16, 4)]:
    core = certs[J]
    b0 = built; n0 = nohyp
    for sz in cwr(range(H, 1, -1), J):
        sz = list(sz)
        r = build_U7(J, sz, core)
        if r is None: nohyp += 1; continue
        built += 1
        err = full_check(J, sz, *r)
        if err: bad += 1; print("U7 FAIL", J, sz, err)
    print("J", J, "H", H, "built", built - b0, "outside hypothesis", nohyp - n0)
# all certs, random vectors satisfying hypothesis
rnd = random.Random(5); nr = 0
def rand_vec(J, H):
    # random partial sums: first in {1} or even>=4, later even steps
    N = []; cur = 0
    while cur < J:
        if cur == 0: step = rnd.choice([1] + list(range(4, J + 1, 2)))
        else: step = rnd.choice(list(range(2, J - cur + 1, 2))) if cur + 1 < J + 0 else J - cur
        if (J - cur - step) % 2: step = J - cur
        cur += step; N.append(cur)
        if cur == 1: pass
    return N
for J, core in list(certs.items()):
    for _ in range(12):
        # build multiplicities such that every partial sum is 1 or even>=4
        cur = 0; ns = []
        while cur < J:
            if cur == 0: opts = [1] + [x for x in range(4, J + 1, 2)]
            elif cur == 1: opts = [x for x in range(3, J, 2)] if False else [x - 1 for x in range(4, J + 1, 2)]
            else: opts = [x - cur for x in range(cur + 2, J + 1, 2)]
            if cur == 1: opts = [x - 1 for x in range(4, J + 1, 2)]
            n = rnd.choice(opts); ns.append(n); cur += n
        r_ = len(ns); vals = sorted(rnd.sample(range(2, 30), r_), reverse=True)
        sz = []
        for v, n in zip(vals, ns): sz += [v] * n
        r = build_U7(J, sz, core)
        assert r not in (None, "NEED_V2"), (J, ns)
        err = full_check(J, sz, *r); nr += 1
        if err: bad += 1; print("U7 rand FAIL", J, sz, err)
print("random on stored cores", nr)
for k in range(8, 161, 4):
    J, core = even_skeleton_familyI(k)
    for _ in range(4):
        cur = 0; ns = []
        while cur < J:
            if cur == 0: opts = [1] + [x for x in range(4, J + 1, 2)]
            elif cur == 1: opts = [x - 1 for x in range(4, J + 1, 2)]
            else: opts = [x - cur for x in range(cur + 2, J + 1, 2)]
            n = rnd.choice(opts); ns.append(n); cur += n
        vals = sorted(rnd.sample(range(2, 30), len(ns)), reverse=True)
        sz = []
        for v, n in zip(vals, ns): sz += [v] * n
        r = build_U7(J, sz, core)
        err = full_check(J, sz, *r); nr += 1
        if err: bad += 1; print("U7 familyI FAIL", J, sz, err)
print("total random", nr, "bad", bad)
