"""python3 law.py N : walks through all sets of arcs of lengths n-1, ..., n-j with every number used at most twice (pieces may close up), for n = N and all j.
Checks: pieces <= isqrt(j); places for the next arc (both ends used at most once so far) <= 1 + isqrt(j).  Largest values are printed."""
import sys
from math import isqrt
n = int(sys.argv[1]); cur = {(0,) * n}
for j in range(1, n - 1):
    l = n - j; nx = set()
    for d in cur:
        for x in range(j):
            if d[x] < 2 and d[x + l] < 2: e = list(d); e[x] += 1; e[x + l] += 1; nx.add(tuple(e))
    cur = nx; d1 = l - 1
    if not cur: break
    m = max(sum(d[x] < 2 and d[x + d1] < 2 for x in range(j + 1)) for d in cur); k = max(sum(y > 0 for y in d) - j for d in cur)
    assert m <= 1 + isqrt(j) and k <= isqrt(j); print(f"j={j}: places {m} <= {1+isqrt(j)}, nodes minus arcs {k} <= {isqrt(j)}")
