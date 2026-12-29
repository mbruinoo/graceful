# LONG_ARMS_12.md section 4: page ten's exact sets with end stretches allowed their three-piece places (no middle hole).
# Complete trees with ALL subtrees of a height identical (equal branches everywhere), end stretches L, parent w at every
# height ratio 4 going down.  usage: python3 full.py
import sys, random
sys.path.insert(0, '../longarms10')
import pos as P
U = 10**12
def fullpos(N, m, mu, memo, mirror):
    if N.h == 0: return [(m, N.size - m)]
    return old(N, m, mu, memo, mirror)
old = P.pos
def lost(N, mu):
    a = P.pos(N, mu, mu, {}, False); g = P.gaps(a, N.size)
    return 1 - sum(r - l for l, r in a)/N.size, len(g)
def tree(H, w1, ratio, rng=None):
    N = P.Leaf(U) if rng is None else None
    ws = [None] + [w1//ratio**(H - h) for h in range(1, H+1)]
    ws = [None] + [int(w1*U)//ratio**(h-1) for h in range(1, H+1)]      # lowest junctions have w1, shrinking upward
    for h in range(1, H+1): N = P.J(N, N, ws[h])
    return N, ws
if __name__ == '__main__':
    for w1, ratio in ((0.002, 4), (0.01, 4), (0.002, 8), (0.01, 8)):
        for name, f in (('two pieces', old), ('three pieces', fullpos)):
            P.pos = f; out = []
            for H in range(1, 9):
                N, ws = tree(H, w1, ratio)
                out.append('%.3f' % lost(N, ws[H]//20)[0])
            print('w=%g, parents %d times shorter going up, %s: share lost at heights 1-8: %s' % (w1, ratio, name, ' '.join(out)))
