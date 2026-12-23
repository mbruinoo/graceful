"""Item 5c. Degree data: a class is (n1, n2, n3), the numbers of nodes with 1, 2, 3 edges. Both classes not empty, both degree sums a+b-1. Values of (sum of degree x position) reachable in a class:
grown place by place, all of them. Then: is (n-1)(n-2)/2 a sum of one value from each class?  Against the parity property read from its definition."""
import sys
from functools import lru_cache
from collections import defaultdict
N = int(sys.argv[1])
@lru_cache(None)
def reach(n1, n2, n3):                                           # bit v set: value v reachable
    a = n1 + n2 + n3
    if a == 0: return 1
    r = 0
    for d, c in ((1, (n1 - 1, n2, n3)), (2, (n1, n2 - 1, n3)), (3, (n1, n2, n3 - 1))):
        if min(c) >= 0: r |= reach(*c) << (d * (a - 1))
    return r
cl = defaultdict(list)
for a in range(1, N + 1):
    for n2 in range(a + 1):
        for n3 in range(a - n2 + 1): cl[a, a + n2 + 2 * n3].append((a - n2 - n3, n2, n3))
def par(c): return 1 if c[1] == 0 else 0 if c[0] == c[2] == 0 else None
tot = defaultdict(int); bad = pp = 0
for a in range(1, N + 1):
    for b in range(a, N + 1):
        n = a + b; g = (n - 1) * (n - 2) // 2
        for A in cl[a, n - 1]:
            for B in cl[b, n - 1]:
                if a == b and A > B: continue
                rb = reach(*B); hit = any(rb >> (g - v) & 1 for v in range(g + 1) if reach(*A) >> v & 1)
                prop = any(par(U) == 1 and par(W) == 0 and (m * (m - 1) // 2 - n * (n - 1) // 2) % 2 for U, W, m in ((A, B, a), (B, A, b)))
                for M in {13, 16, N}: tot[M] += b <= M
                pp += prop; bad += hit == prop
print("pairs of degree data, sides to M:", dict(sorted(tot.items())), "; with the parity property", pp, "; disagreements", bad)
