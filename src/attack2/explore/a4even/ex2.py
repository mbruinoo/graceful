# full layered model with: every hub has one same-parity leaf and one cross-parity leaf
import sys, time
sys.path.insert(0, '../a4family')
from lay import *
from check import hyp
for J in map(int, sys.argv[1:]):
    t=time.time(); md, R, W, Bs, Hs, Lf, Y = model(J)
    for h in range(J+1, 3*J):
        md.Add(sum(Y[h,f] for f in range(1,4*J+1) if (h,f) in Y and (h-f)%2==0) == Hs[h])
    s, st = solve(md, 120)
    print(J, s.StatusName(st), round(time.time()-t,1))
    if s.StatusName(st) in ('OPTIMAL','FEASIBLE'):
        r, w, lv = extract(s, J, R, W, Y); c = core_from(J, r, w, lv)
        print(' hyp', hyp(J, c))
        print(' B2', sorted(x[0][1] for x in c)); print(' H ', sorted(x[0][3] for x in c))
