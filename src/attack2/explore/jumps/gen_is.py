# Enumerate every zero-free, zero-sum multiset X with supp X = [-m,-1] u [1,M]
# (interval support), of size L, for L in [Lmin, Lmax].  Prints "L x1 ... xL".
# Adding zeros (fixed points) to a JM keeps it a JM, so these are the hardest
# cases of the interval-support conjecture.
import sys
from functools import lru_cache
Lmin, Lmax = int(sys.argv[1]), int(sys.argv[2])

def parts(M, size, total):
    """multisets of `size` values from [1,M], each value at least once, given sum"""
    out = []
    def rec(v, left, s, acc):
        if v == 0:
            if left == 0 and s == 0: out.append(acc[:])
            return
        for c in range(1, left + 1):
            if c * v > s: break
            acc.extend([v] * c)
            rec(v - 1, left - c, s - c * v, acc)
            del acc[len(acc) - c:]
    rec(M, size, total, [])
    return out

for L in range(Lmin, Lmax + 1):
    for M in range(1, L):
        for m in range(1, L - M + 1):
            for a in range(M, L - m + 1):
                b = L - a
                if b < m: continue
                lo = max(M * (M + 1) // 2 + (a - M), m * (m + 1) // 2 + (b - m))
                hi = min(M * (M + 1) // 2 + (a - M) * M, m * (m + 1) // 2 + (b - m) * m)
                for s in range(lo, hi + 1):
                    P = parts(M, a, s)
                    if not P: continue
                    N = parts(m, b, s)
                    for p in P:
                        for n in N:
                            print(L, *p, *[-x for x in n])
