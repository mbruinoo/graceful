"""Item 3: explicit final line for Y(k,2) (src/lastleaf/WRITEUP.md §3), every s, k <= KMAX.  Own code."""
import sys, itertools, random
from common import *
KM = int(sys.argv[1]); rng = random.Random(1)
def Y(k):
    E = {frozenset(e) for e in [('c', 'u'), ('u', 'w'), ('w', 'x'), ('c', 'A'), ('c', 'B'), ('B', 'b1'), ('B', 'b2')]}
    for i in range(1, k + 1): E.add(frozenset(('A', 'a%d' % i)))
    return E
tot = bad = 0
for k in range(0, KM + 1):
    n = k + 8; E = Y(k)
    for s in range(3, n - 4):
        tot += 1
        line = [None] * n
        line[0], line[1], line[n - 3], line[n - 2], line[n - 1], line[2], line[s + 1], line[s] = 'c', 'u', 'w', 'A', 'B', 'b1', 'b2', 'x'
        free = [t for t in range(3, n - 3) if line[t] is None]; assert len(free) == k
        for i, t in enumerate(free): line[t] = 'a%d' % (i + 1)
        ok = graceful(line, E)
        before = [v for v in line if v not in ('x', 'b2')]; m = len(before)
        ok &= graceful(before, E)
        sh = shadow(before, E, s); k0 = len(sh); ok &= is_top(sh, m) and k0 == s + 1
        D = m - 1 - k0
        mid = insert(before, s, 'x'); ok &= abs(mid.index('w') - s) == D           # x one short, on w
        L2 = sorted(lengths(mid, E)); want = sorted(list(range(1, m + 1)) + [D]); want.remove(D + 1); ok &= (L2 == want)
        ok &= shadow(mid, E, s + 1) == sorted([D] + list(range(D + 2, m + 1)))      # B1 shadow at the gap beside x
        fin = insert(mid, s + 1, 'b2'); ok &= fin == line and abs(fin.index('B') - (s + 1)) == D + 2
        # T2 part: c-B, A, u, b1, w, then the A-leaves in a random order (all orders for k <= 5)
        orders = list(itertools.permutations(range(1, k + 1))) if k <= 5 else [rng.sample(range(1, k + 1), k) for _ in range(3)]
        for o in orders:
            steps = [('c', 'B'), ('A',), ('u',), ('b1',), ('w',)] + [('a%d' % i,) for i in o]
            okc, msg = check_chain(steps, before, E); ok &= okc
        if not ok: bad += 1; print('FAIL k=%d s=%d' % (k, s))
print('Y(k,2), k = 0..%d, every s in 3..n-5: %d cases, %d failures' % (KM, tot, bad))
