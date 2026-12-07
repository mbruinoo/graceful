#!/usr/bin/env python3
"""Grow a line family in t (k = 2m+2t): keep the two translation pieces (values may move by
alpha*dt, lengths by 0..2*dt), let all gadget legs be free (count G + dt).  Prints the gadgets.
Usage: grow.py m t0 dt  (base: L6 or L8 from families3b, chosen by t0 = 3 or 4)"""
import sys
sys.dont_write_bytecode = True
import os
from extend import solve, legs_from
m, t0, dt = map(int, sys.argv[1:4])
tl = float(sys.argv[4]) if len(sys.argv) > 4 else 200
if t0 == 3:
    base = dict(pieces=[dict(l=m, B=m+2, E=3*m+6, F=4*m+12, sb=1, sp=-2, sq=1),
                        dict(l=m+1, B=2*m+4, E=3*m+9, F=3*m+9, sb=1, sp=-2, sq=1)], gadgets=[])
else:
    base = dict(pieces=[dict(l=m, B=2*m+6, E=3*m+9, F=3*m+13, sb=1, sp=-2, sq=1),
                        dict(l=m+2, B=m+2, E=3*m+8, F=4*m+14, sb=1, sp=-2, sq=1)], gadgets=[])
k = 2*m + 2*(t0 + dt)
G = k - sum(p["l"] for p in base["pieces"]) - dt  # pieces may grow; let lengths choose: G guessed
for extra in range(0, 2*dt + 1):
    Gt = k - sum(p["l"] for p in base["pieces"]) - extra
    st, sol = solve(m, k, 2, Gt, tl, 0, hint=base, dm=1)
    print("pieces grow by", extra, "gadgets", Gt, st, flush=True)
    if sol:
        for p in sol["pieces"]: print("  piece", p)
        for g in sorted(sol["gadgets"]): print("  leg", g, "L2", abs(g[0]-g[1]), "L3", abs(g[1]-g[2]))
        break
