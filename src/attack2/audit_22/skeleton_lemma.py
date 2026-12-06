import sys
from even import *
sys.setrecursionlimit(10000)
def solutions(k, limit):
    hubs, leaves, lens = pk_spec(k)
    hubs = sorted(hubs)
    out = []
    L = sorted(leaves)
    def rec(i, usedL, usedD, cur):
        if len(out) >= limit: return
        if i == len(hubs):
            out.append(list(cur)); return
        h = hubs[i]
        for x in L:
            if x in usedL: continue
            d = abs(h - x)
            if d not in lens or d in usedD: continue
            # hub 2k+1 twice: allow same hub twice (non-decreasing leaf order for duplicates)
            if i > 0 and hubs[i-1] == h and x < cur[-1][1]: continue
            usedL.add(x); usedD.add(d); cur.append((h, x))
            rec(i + 1, usedL, usedD, cur)
            cur.pop(); usedL.discard(x); usedD.discard(d)
    rec(0, set(), set(), [])
    return out
for k in range(4, 13):
    sols = solutions(k, 400)
    bad = [s for s in sols if full(k, s)]
    print("k=%d J=%d: P(k) solutions found (cap 400): %d; failing core check: %d %s" % (k, 2*k, len(sols), len(bad), full(k, bad[0]) if bad else ""))
