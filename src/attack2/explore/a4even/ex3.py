import sys, time
sys.path.insert(0, '../a4family')
import lay1
from check import hyp, tree
odd = '-odd' in sys.argv
for J in [int(a) for a in sys.argv[1:] if a[0] != '-']:
    t = time.time()
    md, R, W, Bs, Hs, Lf, Y = lay1.model(J, set(range(1, 2*J, 2)) if odd else None)
    s, st = lay1.solve(md, 120)
    print(J, s.StatusName(st), round(time.time()-t, 1))
    if s.StatusName(st) in ('OPTIMAL', 'FEASIBLE'):
        r, w, lv = lay1.extract(s, J, R, W, Y); c = lay1.core_from(J, r, w, lv)
        print(' hyp', hyp(J, c), 'tree', [tree(J, c, M) for M in (2, 3, 5)])
        print(' B2', sorted(x[0][1] for x in c)); print(' H ', sorted(x[0][3] for x in c))
        print(' pairs', sorted((h, f) for h, f in lv.items()))
