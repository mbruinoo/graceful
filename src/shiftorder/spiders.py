"""Does splitting one leg of a spider into two legs ever lower the count?  All spiders (path included) to n = top.
python3 spiders.py <pathmin binary> top [seconds]"""
import sys, subprocess, time
from trees import *

def partitions(s, mx=None):
    if s == 0:
        yield (); return
    for a in range(min(s, mx or s), 0, -1):
        for r in partitions(s - a, a):
            yield (a,) + r

def spider(legs):
    E = []; k = 1
    for L in legs:
        p = 0
        for _ in range(L):
            E.append((p, k)); p = k; k += 1
    return adj_of(k, E)

b = sys.argv[1]; top = int(sys.argv[2]); t0 = time.time()
for n in range(7, top + 1):
    S = [p for p in partitions(n - 1) if len(p) >= 2]
    N = {}
    for p in S:
        key = p if len(p) > 2 else "path"
        if key not in N:
            N[key] = int(subprocess.run([b, "0"], input=line(canon(spider(p))) + "\n", capture_output=True, text=True, check=True).stdout.split()[0])
        if time.time() - t0 > float(sys.argv[3] if len(sys.argv) > 3 else 1e9):
            sys.exit("stopped inside n=%d" % n)
    low = []; cnt = 0; least = 1e18
    for p in S:
        if len(p) < 3:
            continue
        for i, a in enumerate(p):
            for j, c in enumerate(p):
                if i < j:   # merging legs i and j of p undoes a split
                    q = tuple(sorted([x for k, x in enumerate(p) if k not in (i, j)] + [a + c], reverse=True))
                    r = N[q if len(q) > 2 else "path"]; cnt += 1
                    least = min(least, N[p] / r)
                    if N[p] < r:
                        low.append((q, p))
    print("n=%d spiders %d splits %d lowering %d least ratio %.3f %s (%.0fs)" % (n, len(S), cnt, len(low), least, low[:2], time.time() - t0), flush=True)
