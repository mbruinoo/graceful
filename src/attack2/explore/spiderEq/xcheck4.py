#!/usr/bin/env python3
"""Cross-check the L=4 rules with the repository's own check_deal (src/rules/equal/rule_equal.py),
which recomputes labels from numbers and directions.  Directions come from the stated labels."""
import sys
sys.path.insert(0, "../../../rules/equal")
from rule_equal import check_deal
import rule4even, rule4odd
def conv(nums, labs):
    out, prev = [], 0
    for w, y in zip(nums, labs):
        out.append((w, 1 if y > prev else -1)); prev = y
    return out
N = int(sys.argv[1]) if len(sys.argv) > 1 else 500
bad = []
for a in range(N + 1):
    e = [conv(n, l) for n, l in zip(rule4even.deal(a), rule4even.labels(a))]
    o = [conv(n, l) for n, l in rule4odd.legs(a)]
    for K, d in ((2*a+4, e), (2*a+5, o)):
        r = check_deal(d)
        if r: bad.append((K, r))
print("K = 4..%d:" % (2*N+5), "all valid (repo check_deal)" if not bad else bad[:5])
