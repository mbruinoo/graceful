# J = 2 mod 4: odd hubs = odd-class copy of Family 1 for J' = J-1 (shifted by one index), minus one hub tau.
# odd index t <-> cell 2t-1; F1 hub h (on [1,2J']) -> index h+1 -> cell 2h+1; leaf f -> cell 2f+1.
import sys, time
sys.path.insert(0, '../a4family')
from lay import *
from check import hyp
from family_q2 import family1_leaf
def build(J, tau, extra=None):
    F = family1_leaf(J - 1)
    md, R, W, Bs, Hs, Lf, Y = model(J)
    hubs = {2*h + 1: 2*F[h][0] + 1 for h in F if h + 1 != tau}
    for x in range(1, 4*J+1, 2): md.Add(Hs[x] == (1 if x in hubs else 0))
    for h, f in hubs.items(): md.Add(Y[h, f] == 1)
    md.Add(sum(Hs[x] for x in range(2, 4*J+1, 2)) == 2)
    for h in range(J+1, 3*J):
        md.Add(sum(Y[h,f] for f in range(1,4*J+1) if (h,f) in Y and (h-f)%2==0) == Hs[h])
    if extra: extra(md, R, W, Bs, Hs, Lf, Y)
    return md, R, W, Bs, Hs, Lf, Y
if __name__ == "__main__":
    secs = float(sys.argv[1])
    for J in map(int, sys.argv[2:]):
        k = J//2; ok = []
        for tau in range(k+1, 3*k):
            md, R, W, Bs, Hs, Lf, Y = build(J, tau)
            s, st = solve(md, secs)
            ok.append((tau - k, s.StatusName(st)[:3]))
        print(J, ok, flush=True)
