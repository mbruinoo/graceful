# Plan-only check (counts, no simulation) for beta = 1 over all multisets k <= K, sizes <= S.
import sys, itertools
from recipe import plan
K, S = int(sys.argv[1]), int(sys.argv[2]); n = bad = 0
for k in range(1, K + 1):
    for s in itertools.combinations_with_replacement(range(1, S + 1), k):
        n += 1
        if plan(list(s), 1) is None:
            bad += 1
            if bad <= 10: print('no plan:', s)
print('beta=1, k<=%d, sizes<=%d: %d multisets, %d without plan' % (K, S, n, bad))
