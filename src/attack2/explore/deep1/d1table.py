"""d1table.py: D1 between two comb gaps.  Claim (D1C): legal iff z's bracket lengths are an interval [r, r+j-1]
(j = deg z) and the brackets crossing both gaps are exactly [r+j, m]; free lengths r and r+j+1.
Then: receivers (in stack depths around z: A_i = label z-i, B_i = label z+i) and the comb types of the four new gaps."""
import sys, collections, pl
from comb import comb_type
M = int(sys.argv[1]); bad = 0
rec = collections.Counter()
for m in range(1, M + 1):
    for lo in pl.placements(m):
        E = pl.edges(lo)
        for g in range(1, m):
            z = g; p, q = comb_type(lo, g), comb_type(lo, g + 1)
            if not (p and q): continue
            Z = sorted(abs(a - b) for a, b in E if z in (a, b)); j = len(Z)
            C = sorted(set(pl.crossing(lo, g)) & set(pl.crossing(lo, g + 1)))
            r = Z[0]
            claim = Z == list(range(r, r + j)) and C == list(range(r + j, m + 1))
            fr = pl.D_free(lo, g, g + 1)
            if claim != (fr is not None): bad += 1; print('FAIL legality', lo, g)
            if fr and fr != (r, r + j + 1): bad += 1; print('FAIL free', lo, g, fr)
            if not fr: continue
            zl = sum(1 for a, b in E if z in (a, b) and min(a, b) < z)
            for g1, g2, tx, ty, nlo in pl.D_moves(lo, maxmu=1):
                if (g1, g2) != (g, g + 1): continue
                def nm(t, pt):
                    if t == z: return pt + ':z'
                    d = z - t if t < z else t - z
                    side = 'A' if t < z else 'B'
                    for base, bn in ((r, 'r'), (r + j, 'r+j')):
                        if abs(d - base) <= 1: return '%s:%s[%s%s]' % (pt, side, bn, {-1: '-1', 0: '', 1: '+1'}[d - base])
                    return '%s:%s%d?' % (pt, side, d)
                X, Y = g, g + 2
                ts = []
                for h in (X, X + 1, Y, Y + 1):
                    t = comb_type(nlo, h)
                    ts.append('(%+d,%+d)' % (t[0] - r, t[1] - r) if t else '-')
                rec[('zleft=%d/%d' % (zl, j) if j <= 2 else 'zleft=%s' % ('all' if zl == j else ('none' if zl == 0 else 'mixed')), nm(tx, 'X'), nm(ty, 'Y'), tuple(ts))] += 1
print('bad', bad)
for k, v in sorted(rec.items(), key=lambda x: (x[0][0], -x[1])): print(v, k)
