# hb sets with the cross edges fixed (lower odd hubs h: 2h+2; upper odd hubs h: 2h-2J); residual with max regularity
import sys
import hbreg
def extra(md, x, J):
    for h in range(J+1, 2*J-2, 2): md.Add(x[h, 2*h+2] == 1)
    for h in range(2*J+5, 3*J, 2): md.Add(x[h, 2*h-2*J] == 1)
secs = float(sys.argv[1])
for J in map(int, sys.argv[2:]):
    out = hbreg.run(J, secs, DS=(-2,), extra=extra, quiet=True)
    k = J//2
    for h in sorted(out):
        rest = [f for f in out[h] if not ((J < h < 2*J-2 and f == 2*h+2) or (h > 2*J+4 and h % 2 and f == 2*h-2*J))]
        if h % 2: t = (h+1)//2; desc = 'odd t-k=%3d' % (t-k)
        else: desc = 'even cell-2J=%d' % (h-2*J)
        print('   hub %3d %-16s rest %s  (t-k: %s)  len %s' % (h, desc, rest, [((f+1)//2 - k) if f % 2 else 'E%d' % (f-2*J) for f in rest], [f-h for f in rest]))
