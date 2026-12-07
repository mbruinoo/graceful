#!/usr/bin/env python3
"""Coordinator's check of family O (top3b/REPORT.md), typed from the table in the report, not from families3b.py.
k = 2m+1+2t legs of length 3 at offset m. Checked from the definition, and as a graceful spider on the base leg 0,m,1,...
Also L4 (k = 2m+4) from its formulas. Usage: own_famO.py M T"""
import sys
sys.dont_write_bytecode = True
def O(m, t):
    L = []
    for i in range(1, m + 1): L.append((6*m+3+5*t-i, m+t+i, 4*m+2+3*t-i))
    for i in range(1, m + t): L.append((7*m+2+6*t-i, 2*m+2+2*t+i, 5*m+1+4*t-i))
    for j in range(1, t + 1): L.append((5*m+4*t+1+j, 2*m+2*t+2-j, m+j))
    L.append((7*m+6*t+2, 2*m+2*t+2, 5*m+4*t+1)); L.append((7*m+6*t+3, 2*m+t+1, 5*m+5*t+2))
    return L
def L4(m):
    L = []
    for i in range(1, m + 1): L += [(5*m+9+2*i, m+2+i, 4*m+7-i), (5*m+8+2*i, 2*m+4+i, 5*m+8-i)]
    return L + [(7*m+11, 4*m+7, 3*m+6), (5*m+9, m+2, 5*m+8), (7*m+10, 3*m+5, 2*m+3), (7*m+12, 2*m+4, m+1)]
def check(m, legs, k):
    assert len(legs) == k and all(len(l) == 3 for l in legs)
    N = 3 * k; want = list(range(m + 1, m + N + 1)); ln = []
    for l in legs:
        prev = 0; last = 10**9
        for x in l:
            e = abs(x - prev); assert e < last, (m, l); last = e; ln.append(e); prev = x
    lab = sorted(x for l in legs for x in l); assert lab == want and sorted(ln) == want, (m, k)
    path = [0]; lo, hi = 1, m
    for j in range(m):
        if j % 2 == 0: path.append(hi); hi -= 1
        else: path.append(lo); lo += 1
    edges = ln + [abs(a - b) for a, b in zip(path, path[1:])]
    assert sorted(path + lab) == list(range(m + N + 1)) and sorted(edges) == list(range(1, m + N + 1))
M, T = int(sys.argv[1]), int(sys.argv[2]); c = 0
for m in range(0, M + 1):
    for t in range(1, T + 1): check(m, O(m, t), 2*m+1+2*t); c += 1
    check(m, L4(m), 2*m+4)
print(f"family O: {c} blocks, 0 <= m <= {M}, 1 <= t <= {T}; L4: {M+1} blocks; all valid top blocks and graceful spiders on the base leg")
