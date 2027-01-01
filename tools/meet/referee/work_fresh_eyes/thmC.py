"""Theorem C: every graceful tree on n <= 10 nodes, every T' sitting on an interval as the statement says; and the converse."""
from common import *
stats = dict(cases=0, allv=0, i0=0)
for n in range(2, 11):
    for E in graceful_trees(n):
        for m in range(2, n + 1):
            s = n - m
            if not s < m: continue
            for i in range(s + 1):
                In = [(a, b) for a, b in E if i <= a <= i+m-1 and i <= b <= i+m-1]
                if len(In) != m-1 or sorted(abs(a-b) for a, b in In) != list(range(1, m)): continue
                new = [e for e in E if e not in In]; stats["cases"] += 1
                att = set()
                for a, b in new:
                    for x in (a, b):
                        if i <= x <= i+m-1: att.add(x - i)
                assert all(g <= s-1 or g >= m-s for g in att), (E, m, i)          # (1)
                if att <= {0}:                                                   # (2), all new edges at v = g^-1(0)
                    stats["allv"] += 1
                    low = lambda x: x if x <= i else x - (m-1)
                    P = [tuple(sorted((low(a), low(b)))) for a, b in new]
                    assert is_graceful(P, list(range(s+1))), (E, m, i, P)
                    assert all(a <= i < b for a, b in P), (E, m, i, P)
                    if i == 0:                                                   # (3)
                        stats["i0"] += 1; assert all(a == 0 for a, b in P)
print("forward:", stats)
conv = 0
for s in range(1, 7):
    for P in graceful_trees(s+1):
        for i in range(s):
            if not all(a <= i < b for a, b in P): continue
            for m in range(2, 8):
                for G in graceful_trees(m):
                    f = lambda p: p - i if p <= i else p - i + m - 1
                    T = [(a+i, b+i) for a, b in G] + [tuple(sorted((f(a)+i, f(b)+i))) for a, b in P]
                    assert is_graceful(T, list(range(m+s))), (P, i, G); conv += 1
print("converse ok", conv)
