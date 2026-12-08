"""Is removal of ANY removable leaf from a buildable placement again buildable?  (all m <= M)"""
import sys
from tstep import build_levels, removable_set
M = int(sys.argv[1]); L = build_levels(M)
for m in range(2, M + 1):
    bad = 0; tot = 0; ex = None
    for E in L[m]:
        for g in removable_set(m, E):
            f = lambda x: x - 1 if x > g else x
            F = frozenset((f(a), f(b)) for a, b in E if g not in (a, b))
            tot += 1
            if F not in L[m - 1]:
                bad += 1; ex = ex or (sorted(E), g)
    print('m', m, 'removals', tot, 'leading to non-buildable', bad, ex, flush=True)
