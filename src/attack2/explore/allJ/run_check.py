import sys, random
from allj import *
from checkall import check
Jmax = int(sys.argv[1]); Mmax = int(sys.argv[2])
for J in range(4, Jmax+1):
    if J in (6, 7 - 4): continue
    M0 = 1 if J % 4 in (0, 1) else 2
    bad = [(M, r) for M in range(M0, Mmax+1) for r in [check(J, M, placement(J, M))] if r != "ok"]
    print(f"J={J:3d} (J mod 4 = {J%4}) M={M0}..{Mmax}: " + ("all pass" if not bad else f"FAIL {bad[:3]}"))
# self-test: random label swaps must be rejected
random.seed(7); rej = tot = 0
for _ in range(2000):
    J = random.choice([5, 8, 9, 10, 11, 12, 13, 14, 15, 16, 18, 19, 20]); M = random.randint(2, 7)
    st = [[a, b, list(l)] for a, b, l in placement(J, M)]
    slots = [(i, j, q) for i in range(J) for j in range(3) for q in (range(M) if j == 2 else [None])]
    p, q = random.sample(slots, 2)
    if p[0] == q[0] and p[1] == q[1] == 2: continue
    get = lambda s: st[s[0]][s[1]] if s[2] is None else st[s[0]][2][s[2]]
    def put(s, v):
        if s[2] is None: st[s[0]][s[1]] = v
        else: st[s[0]][2][s[2]] = v
    a, b = get(p), get(q); put(p, b); put(q, a)
    tot += 1; rej += check(J, M, st) != "ok"
print(f"self-test: {rej}/{tot} random label swaps rejected")
