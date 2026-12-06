"""Scan spiders S(L,T) (T = all partitions of t into >= 2 parts, t <= TMAX, L >= max T) for missing valid deals,
with the repository solver spiderzig (FREE=1).  Only m = L + t <= 250 (spiderzig uses a 256-label array).
Usage: python3 scanT.py TMAX LMAX"""
import sys, subprocess
def parts(n, mx):
    if n == 0: yield []; return
    for x in range(min(n, mx), 0, -1):
        for p in parts(n - x, x): yield [x] + p
TMAX, LMAX = int(sys.argv[1]), int(sys.argv[2])
import os
env = dict(os.environ, FREE='1', ZLIMIT='200000000')
for t in range(1, TMAX + 1):
    for T in parts(t, t):
        if len(T) < 2: continue
        bad = []
        for L in range(T[0], LMAX + 1):
            if L + t > 250: break
            r = subprocess.run(['/tmp/claude-0/spiderzig', '0', str(L)] + list(map(str, T)), capture_output=True, text=True, env=env).stdout.split('\n')[0]
            if r != 'found': bad.append((L, r))
        print("T=%s  n=L+%d+1 ; no valid deal for L in %s" % (T, t, bad)); sys.stdout.flush()
