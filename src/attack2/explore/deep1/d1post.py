"""d1post.py: for every D1 move (points on both sides of old vertex z) on placements m <= M, are the four gaps
next to the new points comb gaps?  And, when both gaps around z are combs, what is the rule?"""
import sys, collections, pl
from comb import comb_type
M = int(sys.argv[1])
post = collections.Counter(); rule = collections.Counter(); legal_vs = collections.Counter()
for m in range(1, M + 1):
    for lo in pl.placements(m):
        E = pl.edges(lo)
        for g in range(1, m):
            z = g
            p, q = comb_type(lo, g), comb_type(lo, g + 1)
            zl = sorted(abs(a - b) for a, b in E if z in (a, b) and min(a, b) < z)
            zr = sorted(abs(a - b) for a, b in E if z in (a, b) and max(a, b) > z)
            fr = pl.D_free(lo, g, g + 1)
            if p and q:
                legal_vs[(fr is not None, len(zl), len(zr))] += 1
            if fr is None: continue
            # post
            for g1, g2, tx, ty, nlo in pl.D_moves(lo, maxmu=1):
                if (g1, g2) != (g, g + 1): continue
                X, Z, Y = g, g + 1, g + 2
                ts = tuple('C' if comb_type(nlo, h) else '-' for h in (X, X + 1, Y, Y + 1))
                post[('pq' + ('C' if p else '-') + ('C' if q else '-'), ts)] += 1
                if p and q:
                    rule[(p[0] == p[1], q[0] == q[1], len(zl), len(zr), tuple(zl), tuple(zr), 'p-r=%s' % (tuple(x - p[0] for x in p),), 'q-r=%s' % (tuple(x - p[0] for x in q),), 'free-r=%s' % (tuple(x - p[0] for x in fr),))] += 1
print('== legality of D1 when both gaps beside z are combs: (legal, #z-edges left, right) -> count')
for k, v in sorted(legal_vs.items()): print('  ', v, k)
print('== post gap types (left of X, X|z, z|Y, right of Y):')
for k, v in sorted(post.items(), key=lambda x: -x[1]): print('  ', v, k)
