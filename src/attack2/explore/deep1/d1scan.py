"""d1scan.py: D with mu = 1 (two points straddling one old vertex z).  Classify the gaps on both sides of z."""
import sys, collections, pl, re
from comb import comb_type

def prof(lo, g):
    m = len(lo) - 1; C = set(pl.crossing(lo, g))
    return ''.join('1' if d in C else '0' for d in range(1, m + 1))

M = int(sys.argv[1])
cnt = collections.Counter(); ex = {}
for m in range(1, M + 1):
    for lo in pl.placements(m):
        for g in range(1, m):   # z at old label g, gaps g and g+1, both interior
            fr = pl.D_free(lo, g, g + 1)
            if fr is None: continue
            z = g
            E = pl.edges(lo)
            zl = sorted(abs(a - b) for a, b in E if z in (a, b) and min(a, b) < z)
            zr = sorted(abs(a - b) for a, b in E if z in (a, b) and max(a, b) > z)
            p, q = comb_type(lo, g), comb_type(lo, g + 1)
            w = pl.word(lo, g, g + 1)
            mid = re.match(r'^(0*)(.*?)(2*)$', w).group(2)
            tiles = ''.join('a' if t == '1' else 'B' for t in re.findall(r'1|20', mid))
            key = (len(zl), len(zr), 'p=comb' if p else 'p=-', 'q=comb' if q else 'q=-', tiles)
            cnt[key] += 1
            ex.setdefault(key, (lo, g, prof(lo, g), prof(lo, g + 1), w, p, q))
for k, v in sorted(cnt.items(), key=lambda x: -x[1]): print(v, k, ex[k][2:])
