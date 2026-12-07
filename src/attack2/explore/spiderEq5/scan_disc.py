#!/usr/bin/env python3
"""scan_disc.py CONTFILE a tl  : disc.py over width offsets in {0,1} and thin counts 2..6."""
import sys, json, itertools
import disc
from disc import expand, check
cont = json.loads(open(sys.argv[1]).readline())
a = int(sys.argv[2]); tl = float(sys.argv[3])
L = len(cont[0]); G = len(cont)
for p in range(2, 7):
    for cs in itertools.product((0, 1), repeat=G):
        if min(cs) != 0:
            continue
        ks = [a + x for x in cs]
        st, groups = disc.solve(L, cont, ks, p, tl)
        r = check(expand(groups)) if groups else ""
        print(p, cs, st, r, flush=True)
        if groups and not r:
            print("GROUPS", json.dumps([(k, [(str(x[0]), x[1], str(x[2]), x[3]) for x in lev]) for k, lev in groups]), flush=True)
