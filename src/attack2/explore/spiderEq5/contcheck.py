#!/usr/bin/env python3
"""Check continuum fat deals (JSON lines on stdin) from the definition: density tiling of both lines
(each unit cell covered by one step-1 item or exactly two step-2 items on the same interval), walk of
doubled centres, step triples, decrease.  Prints the number valid / invalid."""
import sys, json
good = bad = 0
for line in sys.stdin:
    if not line.startswith("["):
        continue
    s = json.loads(line)
    G = len(s); L = len(s[0]); M = G * L
    ok = True
    for idx in (0, 3):
        cov = {}
        for g in range(G):
            for x in s[g]:
                lo, hi, d = x[idx], x[idx + 1], x[idx + 2]
                if hi - lo != d:
                    ok = False
                cov.setdefault((lo, hi, d), []).append(g)
        cells = [0] * M
        for (lo, hi, d), gs in cov.items():
            if len(gs) != d:
                ok = False
            for t in range(lo, hi):
                if 0 <= t < M:
                    cells[t] += 1
                else:
                    ok = False
        if cells != [1] * M:
            ok = False
    for g in range(G):
        for j, x in enumerate(s[g]):
            cN = x[0] + x[1]; cP = x[3] + x[4]
            if j == 0:
                ok &= (cN == cP and x[2] == x[5])
                continue
            y = s[g][j - 1]
            cP0 = y[3] + y[4]
            ok &= (cP == cP0 + cN or cP == cP0 - cN)
            a, b, c = y[5], x[2], x[5]
            ok &= (c == a + b or c == abs(a - b) or a == b == c)
            ok &= x[1] <= y[0]
    good += ok; bad += (not ok)
print("valid", good, "invalid", bad)
