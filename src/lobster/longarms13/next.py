# LONG_ARMS_14.md section 4: which partner M under the NEXT junction fills both gaps?  Page ten's exact sets (pos.py):
# N = (S, B) is given Pos = [8W, |N| - 8W] minus windows of half width 8W at |B| - |S| and |B| (W = 4 w, so wider than
# the two gaps proved); M is one end stretch of |N| + D nodes; the next parent stretch is w/4.  D scanned in S/20.
import sys
sys.path.insert(0, '../longarms10')
import pos as P
W = 10**12; S = 1000*W; h = 8*W
old = P.pos
def places(N, m, mu, memo, mirror):
    if getattr(N, 'lop', None):
        B, s = N.lop; out = [(h, N.size - h)]
        for mid in (B - s, B): out = P.inter(out, [(0, mid - h), (mid + h, N.size)])
        return out
    if N.h == 0: return [(m, N.size - m), (N.size, N.size)]
    return old(N, m, mu, memo, mirror)
P.pos = places

def hole_free(B, size, order):
    N = P.J(P.Leaf(S), P.Leaf(B), W//4); N.lop = (B, S); M = P.Leaf(size)
    T = P.J(N, M, W//16) if order else P.J(M, N, W//16)
    a = P.pos(T, W//64, W//320, {}, False)
    return not [1 for l, r in P.gaps(a, T.size) if r > 40*W and l < T.size - 40*W]

for ratio in (13, 20, 50, 200):
    B = ratio*S; size = B + S + W//4
    for order in (0, 1):
        xs = [k/20 for k in range(-20*(ratio - 2), 241)]
        ok = [hole_free(B, size + int(x*S) + W//7, order) for x in xs]
        iv = []; i = 0
        while i < len(xs):
            if ok[i]:
                j = i
                while j + 1 < len(xs) and ok[j+1]: j += 1
                iv.append((xs[i], xs[j])); i = j + 1
            else: i += 1
        print('|B|/S = %d, order %d: no interior hole for D/S in %s (scanned %g to 12)' % (ratio, order, iv, xs[0]), flush=True)
