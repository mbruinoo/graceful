"""zero.py : from the exact slot sets (scratch store slots/all.txt.gz, all rooted trees to 16 nodes): caterpillars of diameter >= 5 and nodes v that have no alpha-labelling with v on place 0."""
import gzip
from collections import Counter
from table import parse
bad = Counter(); tot = Counter(); ex = {}
for l in gzip.open("out/all.gz", "rt"):
    t = l.split(); ad = parse(t[0]); n = len(ad); I = [x for x in range(n) if len(ad[x]) > 1]
    if len(I) < 4: continue
    k = {x: [y for y in ad[x] if len(ad[y]) > 1] for x in I}
    if any(len(q) > 2 for q in k.values()): continue
    tot[n] += 1
    if not int(t[2]) & 1:
        s = next(x for x in I if len(k[x]) == 1); S = [s]; p = -1
        while True:
            q = [y for y in k[S[-1]] if y != p]
            if not q: break
            p = S[-1]; S.append(q[0])
        w = [("[%d]" if x == 0 else "(%d)" if 0 in ad[x] and len(ad[0]) == 1 else "%d") % sum(len(ad[y]) == 1 for y in ad[x]) for x in S]; bad[n] += 1; ex.setdefault(n, set()).add(min(" ".join(w), " ".join(w[::-1])))
for n in sorted(tot): print("n=%d pairs %d without place 0: %d %s" % (n, tot[n], bad[n], sorted(ex.get(n, []))[:12]))
