# B2 = odd [1,2J-1]; H = 2*([k+1,3k-1] - {e}) + {o1, o2}, o1+o2 = 2J+2e, odd, in [2J+1, 3J-1]
import sys
sys.path.insert(0, '../a4family')
from ortools.sat.python import cp_model
from leafpair import pair
def ddp(D, J, secs=10):
    md = cp_model.CpModel()
    x = {(i, d): md.NewBoolVar("") for i in range(J) for d in D if 0 <= i + d < J}
    for i in range(J): md.AddExactlyOne(x[k] for k in x if k[0] == i)
    for d in D: md.AddExactlyOne(x[k] for k in x if k[1] == d)
    for t in range(J): md.AddExactlyOne(x[k] for k in x if k[0] + k[1] == t)
    s = cp_model.CpSolver(); s.parameters.max_time_in_seconds = secs; s.parameters.num_workers = 4
    return s.StatusName(s.Solve(md))
for J in map(int, sys.argv[1:]):
    k = J // 2; res = []
    for e in range(k + 1, 3 * k):
        for o1 in range(2 * J + 1, 3 * J, 2):
            o2 = 2 * J + 2 * e - o1
            if o2 <= o1 or o2 > 3 * J - 1: continue
            H = sorted([2 * h for h in range(k + 1, 3 * k) if h != e] + [o1, o2])
            D = [h - 2 * J for h in H]
            if ddp(D, J) != 'OPTIMAL': res.append((e, o1, o2, 'noDDP')); continue
            F = sorted(set(range(1, 4 * J + 1)) - set(H) - set(range(1, 2 * J, 2)))
            r = pair(H, F, 2, secs=20)
            res.append((e, o1, o2, r if isinstance(r, str) else 'ok'))
    print(J, [(e - k, o1 - 2 * J, o2 - 2 * J, st) for e, o1, o2, st in res], flush=True)
