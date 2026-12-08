import random, sys
sys.path.insert(0, '.')
import ref
from ref import *
rng = random.Random(7)
# Lemma 0 on random placements: every non-adjacent leaf pair whose peel is graceful is a brute D step
cnt = 0
for trial in range(300):
    m = rng.randint(2, 16); Es = random_graceful_tree(m, rng)
    A = adj(Es); lv = sorted(x for x in A if len(A[x]) == 1)
    for i in range(len(lv)):
        for j in range(i+1, len(lv)):
            X, Y = lv[i], lv[j]
            if Y in A[X]: continue
            r = peel(m, Es, X, Y)
            if graceful(*r):
                cnt += 1
                chk(is_D_step_brute(r[0], r[1], m, Es), 'L0 brute', m, X, Y)
                chk(is_D_step_witness(r[0], r[1], m, Es, X, Y), 'L0 wit', m, X, Y)
print('lemma0 pairs', cnt, 'fails', len(FAIL))
# mutation sanity: wrong complement rule / wrong tips must be caught
m, Es = L(3, 2, 3)[:2]
try:
    peel(m, Es, 1, 5); print('mutant NOT caught')
except AssertionError: print('mutant tips (1,5) caught: not a leaf pair')
# 7d leftover list
def covered(l):
    import itertools
    for x, y in itertools.combinations(sorted(l), 2):
        if y == x+1 or (y == x and x % 2 == 1) or (y == x+2 and x % 2 == 0): return True
    return False
for n in range(4, 16):
    sp = [(p, q, r) for p in range(1, n) for q in range(p, n) for r in range(q, n) if p+q+r == n-1]
    left = [s for s in sp if not covered(s)]
    print(n, len(sp), left)
# not-graceful claim: L(a,b,b) b even and L(a,b,b+2) b odd
bad = [(a,b) for a in range(1,10) for b in range(1,10) if (b%2==0 and graceful(*L(a,b,b)[:2])) or (b%2==1 and graceful(*L(a,b,b+2)[:2]))]
print('formula graceful in excluded parity:', bad)
