# layered both-bottom model; H has exactly NE even hubs, B2 exactly NO odd values; one same + one cross leaf per hub
import sys, time
sys.path.insert(0, '../a4family')
from lay import *
from check import hyp
NE, NO = int(sys.argv[1]), int(sys.argv[2])
for J in map(int, sys.argv[3:]):
    t=time.time(); md, R, W, Bs, Hs, Lf, Y = model(J)
    md.Add(sum(Hs[x] for x in range(2, 4*J+1, 2)) == NE)
    md.Add(sum(Bs[x] for x in range(1, 4*J+1, 2)) == NO)
    for h in range(J+1, 3*J):
        md.Add(sum(Y[h,f] for f in range(1,4*J+1) if (h,f) in Y and (h-f)%2==0) == Hs[h])
    s, st = solve(md, 120)
    print(J, s.StatusName(st), round(time.time()-t,1))
    if s.StatusName(st) in ('OPTIMAL','FEASIBLE'):
        r, w, lv = extract(s, J, R, W, Y); c = core_from(J, r, w, lv)
        print(' hyp', hyp(J, c))
        print(' B2', sorted(x[0][1] for x in c)); print(' H ', sorted(x[0][3] for x in c))
        for h in sorted(lv): print('   ', h, lv[h], [f-h for f in lv[h]])
