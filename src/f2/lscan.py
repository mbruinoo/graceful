#!/usr/bin/env python3
"""lscan.py J KIND NMIN NMAX: stars / hooks with J spares on NMIN..NMAX dots (<= 24), any stem L >= 1; prints those where some leaf kind is never last (class A) and counts those with no universal line. Uses out/lfam (src/laststep/fam.cpp)."""
import sys, subprocess
from names import tree
J, K, lo, hi = int(sys.argv[1]), sys.argv[2], int(sys.argv[3]), int(sys.argv[4]); e = 3 if K == "star" else 5; D = {}
for n in range(lo, hi+1):
    for L in range(1, 12):
        for a in range(1, 4):
            b = n-J-L-e-a if K == "star" else n-J-L-e-a
            if b < 1 or (K == "star" and b < a): continue
            D[tree(K, J, a, b, L)] = (n, L, a, b)
out = subprocess.run(["out/lfam"], input="\n".join(D), capture_output=True, text=True).stdout; bad = []; nou = []
for l in out.splitlines():
    w = l.split()
    if "CAPPED" in l: print("capped", D[w[0]]); continue
    n, L, a, b = D[w[0]]; f = dict(zip(w[1::2], w[2::2])); orb = int(l.split(" LASTorbits ")[0].split()[-1]); la = int(l.split("LASTorbits ")[1].split()[0]); tot = orb - (J > 0)
    if la < tot: bad.append((n, L, a, b, "lines " + w[4], "%d of %d" % (la, tot)))
    if " orb 0 " in l: nou.append((n, L, a, b))
print("%s j=%d n=%d..%d: %d trees; some leaf kind never last: %d %s\n   no universal line: %d %s" % (K, J, lo, hi, len(D), len(bad), sorted(bad), len(nou), sorted(nou)))
