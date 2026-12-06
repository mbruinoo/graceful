import sys, k1tmpl
from ortools.sat.python import cp_model
def run(k, T, E, secs=60):
    P0 = k1tmpl.template(k, T, E)
    lo = k1tmpl.leftover(k, P0)
    I, J, S = lo
    md = cp_model.CpModel()
    x = {(i, j): md.NewBoolVar("") for i in set(I) for j in J if i+j in S}
    for i in set(I): md.Add(sum(v for (a, b), v in x.items() if a == i) == I.count(i))
    for j in J: md.AddExactlyOne(v for (a, b), v in x.items() if b == j)
    for s in S: md.AddExactlyOne(v for (a, b), v in x.items() if a+b == s)
    s_ = cp_model.CpSolver(); s_.parameters.max_time_in_seconds = secs; s_.parameters.num_workers = 4
    st = s_.Solve(md)
    if st not in (cp_model.OPTIMAL, cp_model.FEASIBLE): return s_.StatusName(st)
    return sorted((i-k, j-k, i-j) for (i, j), v in x.items() if s_.Value(v))
for k in map(int, sys.argv[1:]):
    for T, E in ((k-30, (3*k+1)//4 + 4*((k-30-(3*k+1)//4)//4)),):
        print(k, k % 16, T-k, E-k, run(k, T, E), flush=True)
