#!/usr/bin/env python3
"""Driver: continuum solution -> discrete attempts.  try.py L ws a cs p [time]"""
import sys, itertools, json
import cont, disc
from disc import expand, check

L = int(sys.argv[1]); ws = [int(x) for x in sys.argv[2].split(",")]
a = int(sys.argv[3]); cs = [int(x) for x in sys.argv[4].split(",")]
p = int(sys.argv[5]); tl = float(sys.argv[6]) if len(sys.argv) > 6 else 60
st, c = cont.solve(L, ws, 1, (1, 2), 30)
print("cont", st); cont.show(L, ws, c)
ks = [w * a + x for w, x in zip(ws, cs)]
st, groups = disc.solve(L, c, ks, p, tl)
print("disc ks", ks, "p", p, st)
if groups:
    legs = expand(groups)
    print(check(legs) or "valid deal")
    for g in groups: print(g)
    from collections import Counter
    for i in (0, 1):
        cnt = Counter(x[i] for l in legs for x in l)
        m = sum(len(l) for l in legs)
        print("dups", [x for x in cnt if cnt[x] > 1], "missing", [x for x in range(1, m + 1) if x not in cnt])
    for l in legs:
        if any(not (1 <= x[0] <= m) for x in l): print("bad", l)
