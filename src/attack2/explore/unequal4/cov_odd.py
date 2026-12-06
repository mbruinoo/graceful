# cov_odd.py -- exact Deal-Lemma coverage for the Theorem 22.8 core: size vectors (all >= 2) up to a bound.
# Prints the vectors NOT covered, and whether each has a symmetric arrangement (all multiplicities even but one).
import sys
from itertools import combinations_with_replacement as cwr
from collections import Counter
from coverage import deal_cover
from lib import core_odd
J, hi = int(sys.argv[1]), int(sys.argv[2])
C = core_odd(J)
tot = cov = 0; miss = []
for sz in cwr(range(hi, 1, -1), J):
    tot += 1
    r, d = deal_cover(C, list(sz))
    if r: cov += 1
    else: miss.append((sz, r))
print("J=%d sizes 2..%d: %d vectors, %d covered by the Deal Lemma with the 22.8 core" % (J, hi, tot, cov))
for sz, r in miss:
    odd = [v for v, c in Counter(sz).items() if c % 2]
    print("  not covered", sz, "" if r is False else "UNKNOWN", "symmetric-arrangeable" if len(odd) == 1 else "")
