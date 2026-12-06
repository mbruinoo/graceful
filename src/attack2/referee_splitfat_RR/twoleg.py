#!/usr/bin/env python3
"""Independent brute force: two-leg spiders {a,b} (a path with the centre inside) with no valid deal.
All labelings of the path by 0..a+b with centre 0, checked from the definition."""
import itertools
from core import check
def has_deal(a, b):
    M = a + b
    for perm in itertools.permutations(range(1, M + 1)):
        deal = [list(perm[:a]), list(perm[a:])]
        if check(deal)[0]: return True
    return False
for M in range(2, 10):
    print(M, [(a, M - a) for a in range(M // 2, M) if M - a >= 1 and a >= M - a and not has_deal(a, M - a)])
