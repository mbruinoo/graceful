#!/usr/bin/env python3
"""Coordinator's check, unit 43: for every multiset of k legs (each >= 2) with total N <= NMAX at offset m,
compare the coin bound 2m(N-k) <= (k-1)(N-k) + E*O with existence of a top block (exhaustive ../topL/tbl, 20 s cap).
Usage: own_coin.py m k NMAX"""
import sys, subprocess
sys.dont_write_bytecode = True
def parts(n, k, lo):
    if k == 0:
        if n == 0: yield ()
        return
    for a in range(lo, n // k + 1):
        for r in parts(n - a, k - 1, a): yield (a,) + r
m, k, NMAX = map(int, sys.argv[1:4])
res = {}
for N in range(2 * k, NMAX + 1):
    for ls in parts(N, k, 2):
        E = sum(l % 2 == 0 for l in ls); O = k - E
        slack = (k - 1) * (N - k) + E * O - 2 * m * (N - k)
        try:
            st = subprocess.run(['../topL/tbl', str(m)] + list(map(str, ls)), capture_output=True, text=True, timeout=20).stdout.split()[0]
        except subprocess.TimeoutExpired:
            st = 'TIMEOUT'
        key = ('excluded' if slack < 0 else 'tight' if slack == 0 else 'slack', st)
        res.setdefault(key, []).append(ls)
for key in sorted(res):
    v = res[key]; print(f"m={m} k={k} N<={NMAX} {key[0]:8s} {key[1]:7s} {len(v):4d}", v[:6] if key[1] != 'SAT' or key[0] != 'slack' else '')
