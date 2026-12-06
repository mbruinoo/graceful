# balanced structure (2 even hubs, 2 odd b2, one same + one cross leaf per hub) with a regularity objective
import sys, time, json
sys.path.insert(0, '../a4family')
from lay import *
from check import hyp
secs = float(sys.argv[1])
for J in map(int, sys.argv[2:]):
    t=time.time(); md, R, W, Bs, Hs, Lf, Y = model(J)
    md.Add(sum(Hs[x] for x in range(2, 4*J+1, 2)) == 2)
    md.Add(sum(Bs[x] for x in range(1, 4*J+1, 2)) == 2)
    for h in range(J+1, 3*J):
        md.Add(sum(Y[h,f] for f in range(1,4*J+1) if (h,f) in Y and (h-f)%2==0) == Hs[h])
    reg = []
    for (h, f) in Y:
        for d in (-2, 4):
            if (h+2, f+d) in Y:
                b = md.NewBoolVar(""); md.AddImplication(b, Y[h, f]); md.AddImplication(b, Y[h+2, f+d]); reg.append(b)
    # also regularity of B2 / H as arithmetic progressions
    for x in range(1, 4*J-1):
        for S in (Bs, Hs):
            b = md.NewBoolVar(""); md.AddImplication(b, S[x]); md.AddImplication(b, S[x+2]); reg.append(b)
    md.Maximize(sum(reg))
    s, st = solve(md, secs)
    print(J, s.StatusName(st), s.ObjectiveValue(), s.BestObjectiveBound(), round(time.time()-t,1))
    if s.StatusName(st) in ('OPTIMAL','FEASIBLE'):
        r, w, lv = extract(s, J, R, W, Y); c = core_from(J, r, w, lv)
        print(' hyp', hyp(J, c))
        print(' B2', sorted(x[0][1] for x in c)); print(' H ', sorted(x[0][3] for x in c))
        for h in sorted(lv): print('   ', h, lv[h], [f-h for f in lv[h]])
        print(' r', r, ' w', w, flush=True)
