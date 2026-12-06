# J even, q=2 set-level: B2 = odd [1,2J-1]; H = 2J + D2, D2 = even[-(J-2), J-4] + {o1, o2}
import sys
from leafpair import pair
from ortools.sat.python import cp_model
def realizable(D, J):
    md = cp_model.CpModel()
    x = {(i, d): md.NewBoolVar("") for i in range(J) for d in D if 0 <= i + d < J}
    for i in range(J): md.Add(sum(x[k] for k in x if k[0] == i) == 1)
    for d in D: md.Add(sum(x[k] for k in x if k[1] == d) == 1)
    for t in range(J): md.Add(sum(x[k] for k in x if k[0] + k[1] == t) == 1)
    s = cp_model.CpSolver(); s.parameters.max_time_in_seconds = 10
    r = s.Solve(md)
    return s.StatusName(r)
for J in range(6, int(sys.argv[1]) + 1, 2):
    for (o1, o2) in [(1, J - 3), (3, J - 5)]:
        if o1 >= o2: continue
        D = list(range(-(J - 2), J - 3, 2)) + [o1, o2]
        H = [2 * J + d for d in D]
        F = sorted(set(range(1, 4 * J + 1)) - set(H) - set(range(1, 2 * J, 2)))
        r = pair(H, F, 2, secs=20)
        print(J, (o1, o2), realizable(D, J), r if isinstance(r, str) else 'ok', flush=True)
