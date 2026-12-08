import sys, collections, replay, pl
from comb import comb_type
c = collections.Counter()
for f in sys.argv[1:]:
    for line in open(f):
        r = replay.run(line)
        if not r: continue
        prevnew = set()
        for lo, mv in r:
            if mv is None: break
            k, g1, g2, ee = mv
            if k == 'D' and g2 == g1 + 1:
                z = g1
                c[('z fresh' if z in prevnew else 'z old', 'pcomb' if comb_type(lo, g1) else '-', 'qcomb' if comb_type(lo, g1 + 1) else '-')] += 1
            prevnew = {g1} if k == 'L' else {g1, g2 + 1}
for k, v in sorted(c.items(), key=lambda x: -x[1]): print(v, k)
