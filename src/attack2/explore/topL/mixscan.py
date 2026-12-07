#!/usr/bin/env python3
"""Scan multisets of leg lengths (each >= 2) with k legs at offset m, N <= NMAX, using ./tbl.
Prints SAT/UNSAT/TIMEOUT per multiset.  Usage: mixscan.py m k NMAX [timeout_s]"""
import sys, subprocess, itertools
sys.dont_write_bytecode = True
from greedy_bound import mbound

def parts(N, k, lo):
    # nonincreasing tuples of k parts >= lo summing to N
    if k == 0:
        if N == 0: yield ()
        return
    for first in range(min(N - lo * (k - 1), 10**9), lo - 1, -1):
        for rest in parts(N - first, k - 1, lo):
            if not rest or rest[0] <= first:
                yield (first,) + rest

m, k, NMAX = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
TO = float(sys.argv[4]) if len(sys.argv) > 4 else 60
for N in range(2 * k, NMAX + 1):
    for ls in parts(N, k, 2):
        if mbound(ls) < m:
            continue  # excluded by the weight bound
        try:
            out = subprocess.run(['./tbl', str(m)] + [str(x) for x in ls], capture_output=True, text=True, timeout=TO).stdout.strip()
        except subprocess.TimeoutExpired:
            out = 'TIMEOUT'
        print(m, k, N, ls, 'bound=%s' % mbound(ls), out, flush=True)
