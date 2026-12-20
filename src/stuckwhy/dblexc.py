"""Classify two-leaf peels that break the monotone rule: list (length, crossings, wanted) for deviating brackets,
lengths written relative to d1<d2, plus whether the two leaves are adjacent slots."""
import sys
from collections import Counter
from lines import *
for m in range(6, int(sys.argv[1])+1):
    C = Counter()
    for br in lines(m):
        deg = degrees(br, m); Lv = [x for x in range(m) if deg[x]==1]
        for i in range(len(Lv)):
            for j in range(i+1, len(Lv)):
                x, y = Lv[i], Lv[j]
                own = [k for k,(a,b) in enumerate(br) if a in (x,y) or b in (x,y)]
                if len(own) < 2: continue
                if not graceful(remove(br, m, [x,y]), m-2): continue
                lo, hi = sorted(k+1 for k in own); dev = []
                for k,(a,b) in enumerate(br):
                    if k in own: continue
                    n = (a<x<b)+(a<y<b); d = k+1
                    want = 2 if d > hi else (1 if d > lo else 0)
                    if n != want:
                        rel = ("d1%+d" % (d-lo)) if d < hi else ("d2%+d" % (d-hi))
                        dev.append((rel, n, want))
                if dev:
                    C[(tuple(dev), "adjacent" if y==x+1 else "apart", "d2-d1=%d"%(hi-lo) if hi-lo<3 else "d2-d1>=3")] += 1
    print(m); [print("   ", k, v) for k, v in C.most_common()]
