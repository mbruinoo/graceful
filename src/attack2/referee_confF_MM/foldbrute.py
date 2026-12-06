"""Brute force of the Folding Lemma, the converse ('every centrally symmetric rho arises'),
the Block Lemma, and the dead-end claim 'the identity is the only all-A design'."""
from itertools import permutations, product
from collections import Counter

def fold(tau, mark):
    n = len(tau); N = 2*n; rho = [0]*(N+1)
    for x in range(1, n+1):
        rho[x] = tau[x-1] if mark[x-1] == "D" else N + 1 - tau[x-1]
        rho[N+1-x] = N + 1 - rho[x]
    return rho

# 1. Folding Lemma, all marked tau for n <= 6
tot = 0; bad = 0
for n in range(1, 7):
    N = 2*n
    for tau in permutations(range(1, n+1)):
        for mark in product("DA", repeat=n):
            tot += 1
            rho = fold(tau, mark)
            v = [tau[x-1] - x if mark[x-1] == "D" else N + 1 - tau[x-1] - x for x in range(1, n+1)]
            ok = sorted(rho[1:]) == list(range(1, N+1))
            ok &= Counter(rho[y] - y for y in range(1, N+1)) == Counter(v + [-a for a in v])
            ok &= all(rho[N+1-x] - (N+1-x) == -(rho[x] - x) for x in range(1, n+1))
            bad += not ok
print(f"Folding Lemma: {tot} marked tau (n<=6), failures {bad}")

# 2. converse: every centrally symmetric permutation of [1,2n] is fold(tau,mark), n <= 5,
#    by enumerating ALL permutations of [1,2n] and filtering the symmetric ones.
for n in range(1, 6):
    N = 2*n
    image = set(tuple(fold(t, m)[1:]) for t in permutations(range(1, n+1)) for m in product("DA", repeat=n))
    sym = 0; missing = 0
    for r in permutations(range(1, N+1)):
        if all(r[N-x] == N + 1 - r[x-1] for x in range(1, N+1)):
            sym += 1; missing += r not in image
    print(f"converse n={n}: {sym} centrally symmetric perms of [1,{N}], image size {len(image)}, not in image {missing}")

# 3. Block Lemma: random-free exhaustive check of the formulas for small n
badB = 0; cntB = 0
for n in range(1, 9):
    for u in range(1, n+1):
        for w in range(1, n+1):
            for L in range(1, n+2-max(u, w)):
                cntB += 1
                rev = [(w + L - 1 - t) - (u + t) for t in range(L)]
                tr = [2*n + 1 - (w + t) - (u + t) for t in range(L)]
                badB += rev != [(w-u) + (L-1) - 2*t for t in range(L)]
                badB += tr != [2*n + 1 - (u+w) - 2*t for t in range(L)]
print(f"Block Lemma: {cntB} (n,u,w,l) checked, failures {badB}")

# 4. all-A designs: tau with every cell A whose |v| set is {odds 1..2q-1} u {evens 2..2p}
for n in range(1, 10):
    found = Counter()
    for tau in permutations(range(1, n+1)):
        v = sorted(2*n + 1 - tau[x-1] - x for x in range(1, n+1))
        for p in range(0, n+1):
            q = n - p
            if v == sorted(list(range(1, 2*q, 2)) + list(range(2, 2*p+1, 2))):
                found[(p, q, tau == tuple(range(1, n+1)))] += 1
    print(f"all-A designs n={n}: {dict(found)}")
