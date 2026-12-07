#!/usr/bin/env python3
"""Threshold scan: for L, m, k in ranges, CP-SAT search; every SAT block re-checked from the definition.
Usage: scan.py L mmin mmax extra tl   (k = 2m+1 .. 2m+1+extra; also k=1..2m for m=0 only trivially)"""
import sys
sys.dont_write_bytecode = True
from cpsat import solve, check
L, m0, m1, extra, tl = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]), float(sys.argv[5])
for m in range(m0, m1 + 1):
    for k in range(max(1, 2 * m + 1) if m else 1, 2 * m + 2 + extra):
        st, legs = solve(L, m, k, tl, workers=1)
        if legs: assert check(L, m, legs)
        print(f"L={L} m={m} k={k} {st} {legs if legs else ''}", flush=True)
