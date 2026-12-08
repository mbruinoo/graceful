# hered2.py DATA mmax : every-member statements for U = {LD placements with every vertex an L-or-D receiver}.
#  H4 : for every P in U and every vertex v, some L move at v or D move with v as a receiver has its child in U.
#  H4L: for every P in U and every L receiver v of P, some L move at v has its child in U.
#  Also: fraction of all children (L and D moves) of U-placements that are in U.
import sys; sys.path.insert(0, '.'); import atlasq, numpy as np
A = atlasq.Atlas(sys.argv[1]); mmax = int(sys.argv[2]); top = A.max_m()
def keyof(E):
    k = 0
    for a, b in E: a, b = min(a, b), max(a, b); k |= a << (4 * (b - a - 1))
    return k
U = {}
for m in range(1, top + 1):
    R = A.records(m); full = (1 << (m + 1)) - 1
    U[m] = set(int(k) for k in R['key'][(R['flags'] & 4 > 0) & (((R['Lr'] | R['Dr']) & full) == full)])
for m in range(1, mmax + 1):
    if m + 2 > top: break
    R = A.records(m); full = (1 << (m + 1)) - 1; T = A.trees(m)
    sel = (R['flags'] & 4 > 0) & (((R['Lr'] | R['Dr']) & full) == full)
    nP = badP = badPL = 0; kidsU = kids = 0; ex = exL = None
    for r in R[sel]:
        P = atlasq.Placement(A, m, r, T[int(r['tree'])]); nP += 1
        good = set(); goodL = set()
        for g, rr, u in P.Lmoves:
            sh = lambda z: z + (z >= g)
            E = [(sh(a), sh(b)) for a, b in P.edges] + [(g, sh(u))]
            k = keyof(E) in U[m + 1]; kids += 1; kidsU += k
            if k: good.add(u); goodL.add(u)
        for g1, g2, u, v in P.Dmoves:
            sh = lambda z: z + (z >= g1) + (z >= g2)
            E = [(sh(a), sh(b)) for a, b in P.edges] + [(g1, sh(u)), (g2 + 1, sh(v))]
            k = keyof(E) in U[m + 2]; kids += 1; kidsU += k
            if k: good.add(u); good.add(v)
        if len(good) < m + 1:
            badP += 1; ex = ex or (P, sorted(set(range(m + 1)) - good))
        if not set(P.receivers) <= goodL:
            badPL += 1; exL = exL or (P, sorted(set(P.receivers) - goodL))
    print('m=%2d |U|=%d  H4 fails in %d  H4L fails in %d  children in U: %.3f  first H4: %s  first H4L: %s' % (
        m, nP, badP, badPL, kidsU / max(kids, 1), ex and '%s v=%s' % ex, exL and '%s v=%s' % exL), flush=True)
