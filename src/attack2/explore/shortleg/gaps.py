#!/usr/bin/env python3
"""For every block (tbl -p) of each allowed multiset at offset m with k legs, N in range:
max gap between consecutive lengths of one leg (top: m+N+1 - x1 ; bottom: last length - m)."""
import sys, subprocess, re, collections
sys.dont_write_bytecode = True
def parts(n, k, lo):
    if k == 0:
        if n == 0: yield ()
        return
    for a in range(lo, n // k + 1):
        for r in parts(n - a, k - 1, a): yield (a,) + r
m, k, N0, N1 = map(int, sys.argv[1:5]); cap = int(sys.argv[5]) if len(sys.argv) > 5 else 2000
stat = collections.Counter(); worst = {}
for N in range(N0, N1 + 1):
    for ls in parts(N, k, 2):
        try: out = subprocess.run(['./tbl', str(m)] + list(map(str, ls)) + ['-p'], capture_output=True, text=True, timeout=20).stdout
        except subprocess.TimeoutExpired: continue
        for line in out.splitlines()[:cap]:
            legs = [tuple(map(int, g.split(','))) for g in re.findall(r'\(([\d,]+)\)', line)]
            if not legs: continue
            g_int = g_top = g_bot = 0
            for leg in legs:
                L = [abs(b - a) for a, b in zip((0,) + leg, leg)]
                g_top = max(g_top, m + N + 1 - L[0]); g_bot = max(g_bot, L[-1] - m)
                for a, b in zip(L, L[1:]): g_int = max(g_int, a - b)
            key = (g_top, g_int, g_bot)
            stat[key] += 1
            if key not in worst: worst[key] = line.strip()
for key in sorted(stat): print(key, stat[key], worst[key])
