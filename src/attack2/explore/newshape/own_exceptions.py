#!/usr/bin/env python3
"""Coordinator, unit 44: multisets of k legs (each >= 2) at offset m that the coin bound allows but that have no top block.
Exhaustive via ../topL/tbl (compile: g++ -O2 -o ../topL/tbl ../topL/tbl.cpp), 30 s cap per multiset.
Usage: own_exceptions.py m k NMAX   -> prints (multiset, slack) for every allowed multiset with no block."""
import sys, subprocess
sys.dont_write_bytecode = True
def parts(n, k, lo):
    if k == 0:
        if n == 0: yield ()
        return
    for a in range(lo, n // k + 1):
        for r in parts(n - a, k - 1, a): yield (a,) + r
m, k, NM = map(int, sys.argv[1:4]); bad = []; tot = 0; to = []
for N in range(2 * k, NM + 1):
    for ls in parts(N, k, 2):
        E = sum(l % 2 == 0 for l in ls); O = k - E
        sl = (k - 1) * (N - k) + E * O - 2 * m * (N - k)
        if sl < 0: continue
        tot += 1
        try: st = subprocess.run(['../topL/tbl', str(m)] + list(map(str, ls)), capture_output=True, text=True, timeout=30).stdout.split()[0]
        except subprocess.TimeoutExpired: st = 'T'
        if st == 'UNSAT': bad.append((ls, sl))
        if st == 'T': to.append(ls)
print(f"m={m} k={k} N<={NM}: allowed={tot} no block={len(bad)} timeouts={to}")
print(bad)
