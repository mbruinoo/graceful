import random
from itertools import combinations_with_replacement as cwr
from collections import Counter
from cons import *
bad = 0; built = 0; nohyp = 0; total1odd = 0
for J, H in [(5, 9), (7, 6), (9, 5), (11, 4), (13, 4)]:
    for sz in cwr(range(H, 1, -1), J):
        sz = list(sz)
        c = Counter(sz)
        if sum(1 for v in c if c[v] % 2) != 1: continue
        total1odd += 1
        r = build_U6(J, sz)
        if r is None: nohyp += 1; continue
        if r == "BALANCE_FAIL": print("BALANCE_FAIL", J, sz); bad += 1; continue
        built += 1
        err = full_check(J, sz, *r)
        if err: bad += 1; print("U6 FAIL", J, sz, err)
    print("J", J, "H", H, "1-odd vectors so far", total1odd, "built", built, "hyp fails (not built)", nohyp, "bad", bad)
rnd = random.Random(11)
nr = 0; nn = 0
for _ in range(400):
    J = rnd.choice(range(5, 303, 2)); k = (J - 1) // 2
    H = rnd.choice([4, 6, 10, 20, 60])
    pairs = sorted((rnd.randint(2, H) for _ in range(k)), reverse=True)
    c = rnd.randint(2, H)
    sz = []
    for p in pairs: sz += [p, p]
    sz.append(c)
    r = build_U6(J, sz)
    if r is None: nn += 1; continue
    if r == "BALANCE_FAIL": bad += 1; print("BAL", J); continue
    err = full_check(J, sz, *r); nr += 1
    if err: bad += 1; print("U6 rand FAIL", J, err)
print("random built", nr, "hyp not satisfied", nn, "bad", bad)
