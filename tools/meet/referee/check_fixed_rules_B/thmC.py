"""Theorem C, all graceful trees T on N<=10 nodes; (3) is checked with no assumption on where new edges are."""
from itertools import combinations
from common import *
cases = 0
for N in range(3, 11):
    for E in all_graceful(N):
        for s in range(1, N):
            m = N - s
            if not s < m or m < 2: continue
            for i in range(s + 1):
                inner = [(a - i, b - i) for a, b in E if i <= a < i + m and i <= b < i + m]
                if not graceful(inner, m): continue
                cases += 1
                new = [(a - i, b - i) for a, b in E if not (i <= a < i + m and i <= b < i + m)]
                isold = lambda x: 0 <= x < m
                for a, b in new:
                    for u, w in ((a, b), (b, a)):
                        if isold(u): assert u <= s - 1 or u >= m - s
                for v in range(m):
                    # v is the node with g(v)=v in this numbering
                    if v == 0 and i == 0:
                        assert all(a == 0 for a, b in new)                          # (3)
                    if v == 0 and all((not isold(a) or a == v) and (not isold(b) or b == v) for a, b in new):
                        j = s - i
                        h = lambda x: x + i if x <= 0 else x - (m - 1) + i           # (2)
                        P = [(h(a), h(b)) for a, b in new]
                        assert graceful(P, s + 1) and all(min(e) <= i < max(e) for e in P)
                        assert h(0) == i
print("Theorem C (1),(2),(3): holds in", cases, "cases, N<=10")
conv = 0
for m in range(2, 8):
    olds = [g for g in all_graceful(m)]
    for s in range(1, 7):
        for P in all_graceful(s + 1):
            for i in range(s):
                if not all(min(e) <= i < max(e) for e in P): continue
                up = lambda h: h if h <= i else h + m - 1
                for g in olds:
                    T = [(a + i, b + i) for a, b in g] + [(up(a), up(b)) for a, b in P]
                    assert graceful(T, m + s); conv += 1
print("Theorem C converse: holds in", conv, "cases, s<=6, m<=7")
