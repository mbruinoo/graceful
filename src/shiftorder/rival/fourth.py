"""python3 fourth.py <dir> : for each number w, 2*(labellings of D with w next to the branch node) against labellings of the path with w on the 4th node from an end (both ends counted)."""
import sys, os
from collections import Counter
from classes import load
from cherry_keys import attach
for n in range(7, 18):
    f = "l" if n < 16 else "d"; P, D = [], []
    a, b = Counter(), Counter()
    for l in open(f"{sys.argv[1]}/{f}{n}"):
        v = list(map(int, l.split()))
        if v[1] > 1: continue
        X = [(x, x + n - 1 - i) for i, x in enumerate(v[3:])]
        for w in attach(X, v[1] == 1): (b if v[1] else a)[w] += 2 if v[1] else 1
    print(n, "path", [a[w] for w in range((n + 1) // 2)], "D", [b[w] for w in range((n + 1) // 2)], "behind at", [w for w in range((n + 1) // 2) if a[w] > b[w]], flush=True)
