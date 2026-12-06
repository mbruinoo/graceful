# k = 5 mod 8, option X' upper problem: fix D1, ((k-3)/2,0), ((3k-3)/2,(k+3)/2); maximise pairs on i-j=-3; print deviations.
import sys, k1tmpl
from ortools.sat.python import cp_model
def run(k, secs):
    I, J, S = k1tmpl.upper_data(k)
    a = (k-9)//4
    fix = [(i, i+1) for i in range(1, a+1)] + [((k-3)//2, 0), ((3*k-3)//2, (k+3)//2)]
    md = cp_model.CpModel()
    x = {(i, j): md.NewBoolVar("") for i in I for j in J if i+j in S}
    for i in I: md.AddExactlyOne(v for (p, q), v in x.items() if p == i)
    for j in J: md.AddExactlyOne(v for (p, q), v in x.items() if q == j)
    for s in S: md.AddExactlyOne(v for (p, q), v in x.items() if p+q == s)
    for e in fix: md.Add(x[e] == 1)
    md.Maximize(sum(v for (i, j), v in x.items() if j - i == 3) * 4 + sum(v for (i, j), v in x.items() if j - i in (-5, 7, -1)))
    s = cp_model.CpSolver(); s.parameters.max_time_in_seconds = secs; s.parameters.num_workers = 4
    st = s.Solve(md)
    if st not in (cp_model.OPTIMAL, cp_model.FEASIBLE): return s.StatusName(st)
    P = sorted(e for e, v in x.items() if s.Value(v))
    c0 = (3*k+1)//4
    return s.StatusName(st), [(i-c0, j-c0, i-j) for i, j in P if j - i != 3 and (i, j) not in fix]
for k in map(int, sys.argv[2:]):
    print(k, k % 16, run(k, float(sys.argv[1])), flush=True)
