"""Check the exact two-leaf rule: leaves at x<y with lengths d1<d2 (sorted by length) peel together
iff every bracket longer than max(d) passes over both slots, every bracket of length strictly between
passes over exactly one, every shorter bracket over neither (own brackets excluded). Compare with direct test."""
import sys
from lines import *
for m in range(4, int(sys.argv[1])+1):
    agree = dis = pos = 0; ex = []
    for br in lines(m):
        deg = degrees(br, m); Lv = [x for x in range(m) if deg[x]==1]
        for i in range(len(Lv)):
            for j in range(i+1, len(Lv)):
                x, y = Lv[i], Lv[j]
                own = [k for k,(a,b) in enumerate(br) if a in (x,y) or b in (x,y)]
                if len(own) < 2: continue  # x-y is an edge: tree is one edge
                ds = sorted(k+1 for k in own); lo, hi = ds
                ok = True
                for k,(a,b) in enumerate(br):
                    if k in own: continue
                    n = (a<x<b) + (a<y<b); d = k+1
                    want = 2 if d > hi else (1 if d > lo else 0)
                    if n != want: ok = False; break
                real = graceful(remove(br, m, [x,y]), m-2)
                pos += real
                if ok == real: agree += 1
                else:
                    dis += 1
                    if len(ex) < 3: ex.append((br, x, y, real))
    print(m, "pairs", agree+dis, "double peels", pos, "rule disagreements", dis, ex)
