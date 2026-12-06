# compare_star.py -- coverage of U.5 (windows), U.6, U.6* (explicit, built and checked) vs exact Deal coverage.
import sys
from itertools import combinations_with_replacement as cwr
from collections import Counter
from coverage import deal_cover
from rules import *
from lib import *
J, hi = int(sys.argv[1]), int(sys.argv[2]); C = core_odd(J); k = (J - 1) // 2
c = Counter(); gap = []
for sz in cwr(range(hi, 1, -1), J):
    sz = list(sz)
    if sum(1 for v, n in Counter(sz).items() if n % 2) != 1: continue
    c["symmetric"] += 1
    c["U5"] += odd_window_rule(sz); c["U6"] += odd_rule(sz, 2, k) is not None
    r = star_rule(sz, 2, k)
    if r:
        m, E, _ = deal(C, assign=interleave(C, *r)); res = check(J, 4, sz, m, E)
        assert res is True, (sz, res)
        c["U6*"] += 1
    else:
        ex, _ = deal_cover(C, sz); c["exact-only"] += bool(ex)
        if ex: gap.append(sz)
print("J=%d sizes 2..%d" % (J, hi), dict(c)); print("  exact but not U6*:", gap[:40])
