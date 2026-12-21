#!/usr/bin/env python3
"""rndtree.py COUNT NLO NHI SEED: random trees, one per line, sizes spread over NLO..NHI; kinds in turn: uniform (Pruefer),
random recursive, spider, lobster/caterpillar-like, double/triple star with long handles, preferential (hubs)."""
import sys, random
c, lo, hi, sd = map(int, sys.argv[1:]); R = random.Random(sd)
def pr(n):
    s = [R.randrange(n) for _ in range(n - 2)]; d = [1] * n
    for x in s: d[x] += 1
    E = []
    for x in s:
        l = min(i for i in range(n) if d[i] == 1); E.append((l, x)); d[l] = 0; d[x] -= 1
    a = [i for i in range(n) if d[i] == 1]; return E + [tuple(a)]
def gen(k, n):
    if k == 0: return pr(n)
    if k == 1: return [(R.randrange(i), i) for i in range(1, n)]
    if k == 2:
        L = R.randint(3, 5); tip = [0] * L; E = []
        for i in range(1, n): j = R.randrange(L); E.append((tip[j], i)); tip[j] = i
        return E
    if k == 3:
        sp = n // 3; E = [(i, i + 1) for i in range(sp - 1)]
        return E + [((R.randrange(sp) if i < 2 * sp or R.random() < .5 else R.randrange(sp, i)), i) for i in range(sp, n)]
    if k == 4:
        L = R.randint(2, 6); h = [0, L, 2 * L][:R.randint(2, 3)]; m = h[-1]; E = [(i, i + 1) for i in range(m)]
        return E + [(R.choice(h), i) for i in range(m + 1, n)]
    E = []; b = [0]
    for i in range(1, n): x = R.choice(b); E.append((x, i)); b += [x, i]
    return E
for t in range(c):
    n = lo + t * 7 % (hi - lo + 1); print(" ".join("%d-%d" % e for e in gen(t % 6, n)))
