#!/usr/bin/env python3
"""For blocks (tbl -p) of all multisets at offset m, k legs, N range: longest run of consecutive lengths
(anywhere in m+1..m+N) using at most j distinct legs, j = 1..k-1.  Prints max over all blocks per j."""
import sys, subprocess, re
sys.dont_write_bytecode = True
def parts(n, k, lo):
    if k == 0:
        if n == 0: yield ()
        return
    for a in range(lo, n // k + 1):
        for r in parts(n - a, k - 1, a): yield (a,) + r
m, k, N0, N1 = map(int, sys.argv[1:5]); cap = int(sys.argv[5])
best = [0] * k; ex = [None] * k
for N in range(N0, N1 + 1):
    for ls in parts(N, k, 2):
        try: out = subprocess.run(['./tbl', str(m)] + list(map(str, ls)) + ['-p'], capture_output=True, text=True, timeout=20).stdout
        except subprocess.TimeoutExpired: continue
        for line in out.splitlines()[:cap]:
            legs = [tuple(map(int, g.split(','))) for g in re.findall(r'\(([\d,]+)\)', line)]
            if not legs: continue
            own = {}
            for i, leg in enumerate(legs):
                for a, b in zip((0,) + leg, leg): own[abs(b - a)] = i
            seq = [own[L] for L in range(m + 1, m + N + 1)]
            for j in range(1, k):
                # longest window with <= j distinct
                lo = 0; cnt = {}
                for hi, x in enumerate(seq):
                    cnt[x] = cnt.get(x, 0) + 1
                    while len(cnt) > j:
                        y = seq[lo]; cnt[y] -= 1
                        if cnt[y] == 0: del cnt[y]
                        lo += 1
                    if hi - lo + 1 > best[j]: best[j] = hi - lo + 1; ex[j] = (N, line.strip())
print(m, k, N0, N1, 'longest run with <= j legs:', best[1:])
for j in range(1, k): print(' j=%d' % j, ex[j])
