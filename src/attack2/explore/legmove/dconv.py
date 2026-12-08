# dconv.py M : "can the two legs just grown be grown again?"  For every tree placement with m <= M edges
# and every double-leaf move D (new points X, Y hung on old t1 != t2), test whether the new placement
# admits a D move whose two receivers are exactly X and Y (both new leaves lengthened at once).
# Reports counts separately for same-gap D (g1 = g2) and two-gap D.
import sys, collections
sys.path.insert(0, '.')
from brute import placements, graceful, sh
def dmoves(E, m):
    out = []
    for g1 in range(m + 2):
        for g2 in range(g1, m + 2):
            gs = [g1, g2]; X, Y = g1, g2 + 1
            base = [(sh(p, gs), sh(q, gs)) for p, q in E]
            L = [abs(p - q) for p, q in base]
            if len(set(L)) != m: continue
            holes = sorted(set(range(1, m + 3)) - set(L))
            for hx, hy in ((holes[0], holes[1]), (holes[1], holes[0])):
                for TX in (X - hx, X + hx):
                    for TY in (Y - hy, Y + hy):
                        if TX in (X, Y) or TY in (X, Y) or not (0 <= TX <= m + 2 and 0 <= TY <= m + 2): continue
                        out.append((g1, g2, TX, TY, base + [(TX, X), (TY, Y)]))
    return out
M = int(sys.argv[1])
for m in range(1, M + 1):
    C = collections.Counter()
    for pl in placements(m):
        E = list(pl.values())
        for g1, g2, TX, TY, E2 in dmoves(E, m):
            if TX == TY: continue
            X, Y = g1, g2 + 1
            ok = any({tx, ty} == {X, Y} for _, _, tx, ty, _ in dmoves(E2, m + 2))
            kind = 'same' if g1 == g2 else 'two'
            C[kind] += 1; C[kind + '_again'] += ok
    print(f'm={m}', dict(C), flush=True)
