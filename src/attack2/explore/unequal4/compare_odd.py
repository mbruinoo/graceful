# compare_odd.py -- for the 22.8 core: windows rule (U.5) vs rule U.6 vs exact Deal-Lemma coverage
# vs symmetric-arrangeable, over all size vectors with sizes in [2, hi].
import sys
from itertools import combinations_with_replacement as cwr
from collections import Counter
from coverage import deal_cover
from rules import odd_rule, odd_window_rule
from lib import core_odd
J, hi = int(sys.argv[1]), int(sys.argv[2]); C = core_odd(J); k = (J - 1) // 2
c = Counter(); exc = []
for sz in cwr(range(hi, 1, -1), J):
    sz = list(sz); sym = sum(1 for v, n in Counter(sz).items() if n % 2) == 1
    u5 = odd_window_rule(sz); u6 = odd_rule(sz, 2, k) is not None
    ex, _ = deal_cover(C, sz)
    c["all"] += 1; c["U5"] += u5; c["U6"] += u6; c["exact"] += bool(ex); c["sym"] += sym
    c["exact&sym"] += bool(ex) and sym; c["exact&asym"] += bool(ex) and not sym
    assert ex or not u6
    if sym and not ex: exc.append(sz)
print("J=%d sizes 2..%d:" % (J, hi), dict(c))
print("  symmetric-arrangeable but not covered:", exc)
