"""Exact two-leaf rule (blocks form): leaves with lengths d1<d2 at slots x, y peel together iff
brackets shorter than d1 pass over neither slot, brackets longer than d2 over both, and the brackets of
lengths d1+1..d2-1, in increasing length, have crossing counts forming a word of blocks '1' and '02'.
Also checks e1 = -(t + [d2 misses x1]) and e2 = t + [d1 over x2], t = (#middle '1' over the long leaf's slot) + (#'02' blocks)."""
import sys, re
from lines import *
from excess import leafinfo
for m in range(4, int(sys.argv[1])+1):
    dis = 0; tot = 0; ebad = 0
    for br in lines(m):
        E = {i[0]: i for i in leafinfo(br, m)}
        Lv = sorted(E)
        for i in range(len(Lv)):
            for j in range(i+1, len(Lv)):
                p, q = Lv[i], Lv[j]
                own = [k for k,(a,b) in enumerate(br) if a in (p,q) or b in (p,q)]
                if len(own) < 2: continue
                # x1 = slot of shorter-bracket leaf
                x1, x2 = (p, q) if E[p][1] < E[q][1] else (q, p)
                d1, d2 = E[x1][1], E[x2][1]
                cnt = lambda k: (br[k][0] < x1 < br[k][1]) + (br[k][0] < x2 < br[k][1])
                ok = all(cnt(k) == 0 for k in range(d1-1)) and all(cnt(k) == 2 for k in range(d2, m-1))
                word = ''.join(str(cnt(k)) for k in range(d1, d2-1))
                ok = ok and re.fullmatch(r'(1|02)*', word) is not None
                real = graceful(remove(br, m, [x1, x2]), m-2)
                tot += 1; dis += (ok != real)
                if real:
                    t = sum(1 for k in range(d1, d2-1) if cnt(k)==1 and br[k][0] < x2 < br[k][1]) + word.count('02')
                    a,b = br[d2-1]; c,d = br[d1-1]
                    if E[x1][3] != -(t + (not a < x1 < b)) or E[x2][3] != t + (c < x2 < d): ebad += 1
    print(m, "pairs", tot, "rule disagreements", dis, "excess-formula failures", ebad)
