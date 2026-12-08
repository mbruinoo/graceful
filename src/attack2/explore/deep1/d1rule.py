"""d1rule.py: D1 (points on both sides of z) when both gaps beside z are comb gaps: legality and free lengths
against the comb parameters (rp, sp) left of z and (rq, sq) right of z."""
import sys, collections, pl
from comb import comb_type
M = int(sys.argv[1])
tab = collections.defaultdict(collections.Counter)
for m in range(1, M + 1):
    for lo in pl.placements(m):
        E = pl.edges(lo)
        for g in range(1, m):
            z = g; p, q = comb_type(lo, g), comb_type(lo, g + 1)
            if not (p and q): continue
            Zl = sorted(abs(a - b) for a, b in E if z in (a, b) and min(a, b) < z)
            Zr = sorted(abs(a - b) for a, b in E if z in (a, b) and max(a, b) > z)
            fr = pl.D_free(lo, g, g + 1)
            b0 = min(p[0], q[0])
            key = ('p=(%d,%d)' % (p[0] - b0, p[1] - b0), 'q=(%d,%d)' % (q[0] - b0, q[1] - b0),
                   'Zl=' + ','.join(str(x - b0) for x in Zl), 'Zr=' + ','.join(str(x - b0) for x in Zr))
            tab[key][('legal free=' + ','.join(str(x - b0) for x in fr)) if fr else 'illegal'] += 1
for k in sorted(tab, key=lambda k: -sum(tab[k].values()))[:45]:
    print(sum(tab[k].values()), k, dict(tab[k]))
