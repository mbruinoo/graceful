#!/usr/bin/env python3
"""Which offsets m get an improved even-k threshold from fattened solver ladders, and how good.
For base (m0,h0) and m with (2m0+1) | (2m+1): threshold (2m+1)(2m0+7h0+1)/(2m0+1).  Old: 16m+8.
usage: coverage.py M"""
import sys, json, os
sys.dont_write_bytecode = True
M = int(sys.argv[1])
bases = {}
for fn in ("../top3c/ladders.json", "bases.json"):
    if os.path.exists(fn):
        for key in json.load(open(fn)): m0, h0 = map(int, key.split(",")); bases[m0] = h0
best = {}
for m in range(1, M + 1):
    for m0, h0 in bases.items():
        if (2*m + 1) % (2*m0 + 1) == 0:
            th = (2*m + 1) // (2*m0 + 1) * (2*m0 + 7*h0 + 1)
            if th < best.get(m, (16*m + 8, None))[0]: best[m] = (th, m0)
imp = len(best)
print(f"bases m0 = {sorted(bases)}")
print(f"m <= {M}: improved for {imp} offsets ({100*imp/M:.1f}%)")
for m in range(1, 41): print(m, best.get(m, (16*m+8, '-')), 16*m+8)
