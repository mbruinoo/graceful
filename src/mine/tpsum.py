#!/usr/bin/env python3
"""tpsum.py FILE..: per type, how far the second path gets while the first has >= K, the largest min(a,b) below K, etc."""
import sys, re
from collections import defaultdict
for f in sys.argv[1:]:
    h = open(f).readline().split(); K = int(h[h.index("K") + 1]); D = defaultdict(lambda: defaultdict(int))
    for l in open(f).read().split("\n")[1:]:
        if not l: continue
        ty = l[:13].strip(); c = int(l[13:].split()[0]); P = [tuple(map(int, p)) for p in re.findall(r"\((\d+),(\d+)\)", l)]
        D[ty]["max a", max(a for a, b in P)] += c; D[ty]["max b", max(b for a, b in P)] += c; D[ty]["max min(a,b)", max(min(p) for p in P)] += c; D[ty]["max a+b", max(a + b for a, b in P)] += c
    print(" ".join(h))
    for ty in sorted(D):
        for w in ("max a", "max b", "max min(a,b)", "max a+b"): print("  %-12s %-13s %s" % (ty, w, "  ".join("%d:%d" % (k[1], v) for k, v in sorted(D[ty].items()) if k[0] == w)))
