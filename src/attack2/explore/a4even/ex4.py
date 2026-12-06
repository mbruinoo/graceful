# layered both-bottom model with H fixed = {J+1, 3J-1} + evens[J+2,3J-2] - {2J}
import sys, time
sys.path.insert(0, '../a4family')
from lay import *
from check import hyp
for J in map(int, sys.argv[1:]):
    t=time.time(); md, R, W, Bs, Hs, Lf, Y = model(J)
    H = {J+1, 3*J-1} | set(range(J+2, 3*J-1, 2)) - {2*J}
    for x in range(1, 4*J+1): md.Add(Hs[x] == (1 if x in H else 0))
    s, st = solve(md, 120)
    print(J, s.StatusName(st), round(time.time()-t,1))
    if s.StatusName(st) in ('OPTIMAL','FEASIBLE'):
        r, w, lv = extract(s, J, R, W, Y); c = core_from(J, r, w, lv)
        print(' hyp', hyp(J, c))
        print(' B2', sorted(x[0][1] for x in c));
        for h in sorted(lv): print('   ', h, lv[h], [f-h for f in lv[h]])
