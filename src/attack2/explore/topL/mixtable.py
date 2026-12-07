#!/usr/bin/env python3
"""Every multiset of k legs (each length >= 2), total N in [2k, NMAX], at offset m:
exhaustive DFS (./tbl, timeout) then CP-SAT if needed.  Prints the failures and a summary.
Usage: mixtable.py m k NMAX"""
import sys, subprocess
sys.dont_write_bytecode = True
from sat import solve
from mixscan_parts import parts
m, k, NMAX = map(int, sys.argv[1:4])
tot = sat = 0; fails = []; unk = []
for N in range(2 * k, NMAX + 1):
    for ls in parts(N, k, 2):
        tot += 1
        try:
            out = subprocess.run(['./tbl', str(m)] + list(map(str, ls)), capture_output=True, text=True, timeout=20).stdout
            st = out.split()[0]
        except subprocess.TimeoutExpired:
            st, _ = solve(m, list(ls), 200, 8)
        if st == 'SAT': sat += 1
        elif st == 'UNSAT': fails.append(ls)
        else: unk.append(ls)
print(f"m={m} k={k} N<={NMAX}: multisets={tot} blocks={sat} none={len(fails)} unknown={len(unk)}")
print(" no block:", fails)
if unk: print(" unknown:", unk)
