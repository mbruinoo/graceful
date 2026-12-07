#!/usr/bin/env python3
"""Referee AJ: run ./blk on every multiset of k>=kmin legs, each >=2, total N, at offset m. Prints one line per multiset
that is not BLOCK, then a summary line.  Usage: tbscan.py m N kmin [nodelimit]"""
import sys, subprocess
sys.dont_write_bytecode = True
m, N, kmin = map(int, sys.argv[1:4]); lim = sys.argv[4] if len(sys.argv) > 4 else None
def parts(n, k, lo):
    if k == 0:
        if n == 0: yield ()
        return
    for a in range(lo, n // k + 1):
        for r in parts(n - a, k - 1, a): yield (a,) + r
tot = blk = 0
for k in range(kmin, N // 2 + 1):
    for ls in parts(N, k, 2):
        tot += 1
        cmd = ['./blk', str(m)] + list(map(str, ls)) + (['-' + lim] if lim else [])
        out = subprocess.run(cmd, capture_output=True, text=True).stdout.strip()
        if out.startswith('BLOCK'): blk += 1
        else: print(m, N, ls, out, flush=True)
print(f'SUMMARY m={m} N={N} k>={kmin}: multisets={tot} blocks={blk} other={tot-blk}', flush=True)
