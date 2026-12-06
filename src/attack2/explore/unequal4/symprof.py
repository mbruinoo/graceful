# symprof.py -- 22.8 core, symmetric profiles: centre increment e0, pair increments f (multiset).
# For which (e0, f) is some arrangement a displacement multiset?  Lists the failures.
import sys
from itertools import combinations_with_replacement as cwr
from coverage import is_dm, distinct_perms, deal_cover
from lib import core_odd
J, emax = int(sys.argv[1]), int(sys.argv[2]); k = (J - 1) // 2
tot = 0; fails = []
for e0 in range(0, emax + 1):
    for f in cwr(range(emax, -1, -1), k):
        tot += 1; ok = None
        for arr in distinct_perms(f):
            vals = [0] * e0
            for j, x in enumerate(arr, 1): vals += [2 * j] * x + [-2 * j] * x
            r = is_dm(tuple(sorted(vals)))
            if r: ok = True; break
            if r is None: ok = "?"
        if ok is not True:
            sizes = sorted([2 + e0] + [2 + x for x in f for _ in (0, 1)], reverse=True)
            r2, _ = deal_cover(core_odd(J), sizes)     # any (asymmetric) assignment
            fails.append((e0, f, ok, r2))
print("J=%d e<=%d: %d symmetric profiles; no symmetric arrangement for %d:" % (J, emax, tot, len(fails)))
for e0, f, ok, r2 in fails: print("   e0=%d f=%s  any-assignment:%s%s" % (e0, f, r2, "" if ok is None else " (unknown)"))
