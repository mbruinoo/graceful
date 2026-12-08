import sys, collections, replay, pl, re
from comb import comb_type
c = collections.Counter(); ex = {}
for f in sys.argv[1:]:
    for line in open(f):
        r = replay.run(line)
        if not r: continue
        prev = None
        for lo, mv in r:
            if mv is None: break
            k, g1, g2, ee = mv
            if k == 'D' and g2 == g1 + 1:
                z = g1; E = pl.edges(lo)
                zl = sorted(abs(a - b) for a, b in E if z in (a, b) and min(a, b) < z)
                zr = sorted(abs(a - b) for a, b in E if z in (a, b) and max(a, b) > z)
                p, q = comb_type(lo, g1), comb_type(lo, g1 + 1)
                w = pl.word(lo, g1, g2)
                mid = re.match(r'^(0*)(.*?)(2*)$', w).group(2)
                tiles = ''.join('a' if t == '1' else 'B' for t in re.findall(r'1|20', mid))
                fresh = prev is not None and z in prev
                key = ('fresh' if fresh else 'nbr', 'p' + ('C' if p else '-'), 'q' + ('C' if q else '-'), len(zl), len(zr), tiles)
                c[key] += 1; ex.setdefault(key, (lo, g1, p, q, zl, zr, w))
            prev = {g1} if k == 'L' else {g1, g2 + 1}
for k, v in sorted(c.items(), key=lambda x: -x[1]): print(v, k, ex[k][2:])
