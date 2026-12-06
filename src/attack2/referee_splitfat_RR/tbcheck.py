#!/usr/bin/env python3
"""Independent spot check of the Conjecture TB pattern: leaf-free multisets with >= 2m+2 legs are top blocks
at offset m; and the 2m+1-leg failures, for small N."""
import sys
from core import one_deal, check
from thmA import int_partitions
for m in (1, 2):
    Nmax = int(sys.argv[1]) if len(sys.argv) > 1 else 14
    fail_hi, fail_eq, tot = [], [], 0
    for N in range(4, Nmax + 1):
        for legs in int_partitions(N):
            if min(legs) < 2 or len(legs) < 2 * m + 1: continue
            X = one_deal(legs, base=m); tot += 1
            if X is not None: assert check(X, base=m)[0]
            elif len(legs) >= 2 * m + 2: fail_hi.append(legs)
            else: fail_eq.append(legs)
    print('m=%d N<=%d: tested %d; failures with >=2m+2 legs: %s; with 2m+1 legs: %s' % (m, Nmax, tot, fail_hi, fail_eq))
