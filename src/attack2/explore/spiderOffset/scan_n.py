"""For each n in [NMIN, NMAX]: every spider on n vertices (>= 3 legs) whose legs other than one longest leg have at
most TMAX edges in total; report those with no valid deal (repository solver spiderzig, FREE=1).
Usage: python3 scan_n.py NMIN NMAX TMAX"""
import sys, subprocess, os
def parts(n, mx):
    if n == 0: yield []; return
    for x in range(min(n, mx), 0, -1):
        for p in parts(n - x, x): yield [x] + p
NMIN, NMAX, TMAX = map(int, sys.argv[1:4])
env = dict(os.environ, FREE='1', ZLIMIT='200000000')
for n in range(NMIN, NMAX + 1):
    m = n - 1; cnt = 0; bad = []
    for t in range(2, TMAX + 1):
        L = m - t
        for T in parts(t, min(t, L)):
            if len(T) < 2: continue
            cnt += 1
            r = subprocess.run(['/tmp/claude-0/spiderzig', '0', str(L)] + list(map(str, T)), capture_output=True, text=True, env=env).stdout.split('\n')[0]
            if r != 'found': bad.append(([L] + T, r))
    print("n=%d spiders checked=%d without valid deal: %s" % (n, cnt, bad)); sys.stdout.flush()
