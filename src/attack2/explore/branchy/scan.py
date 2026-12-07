#!/usr/bin/env python3
"""Least number of leaves a for k arms of one shape to form a branchy block at offset m.

Usage: scan.py SHAPE MMAX KMAX [TLIMIT]
For each m <= MMAX and k <= KMAX: try a = 0, 1, 2, ... with CP-SAT until SAT.  Every a below the answer is
solved too (UNSAT is CP-SAT's proof of infeasibility), so each line also shows whether the charge bound of
Theorem Q already excludes it.  Line format:
  m k a_min bound_a_min  [statuses for a=0..a_min: S sat, U unsat, X unknown]  solution
More leaves are always possible (put the new leaf on the new top label), so a_min determines the whole row.
"""
import sys
sys.dont_write_bytecode = True
from branchy import SHAPES, solve, charge_bound_ok

shape = sys.argv[1]
MMAX, KMAX = int(sys.argv[2]), int(sys.argv[3])
TL = float(sys.argv[4]) if len(sys.argv) > 4 else 120.0
par = SHAPES[shape]
for m in range(0, MMAX + 1):
    for k in range(1, KMAX + 1):
        ba = 0
        while not charge_bound_ok(m, {shape: k}, ba):
            ba += 1
        a, stats, sol = 0, [], None
        while True:
            st, s = solve(m, [par] * k, a, tlimit=TL)
            stats.append({"SAT": "S", "UNSAT": "U", "UNKNOWN": "X"}[st])
            if st == "SAT":
                sol = s
                break
            if st == "UNKNOWN" and a >= ba:
                break
            a += 1
        amin = a if sol else f">={a}?"
        solstr = " | ".join(",".join(map(str, lab)) for p, lab in sol if len(p) > 1) if sol else ""
        print(f"m={m} k={k} a_min={amin} bound={ba} [{''.join(stats)}] {solstr}", flush=True)
