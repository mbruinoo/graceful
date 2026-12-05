# CP-SAT: centre-0 growth placement of S(J,2,1) (spider with J legs of length 3): labels 0..3J,
# leg j = (mid y_j, hub h_j, leaf f_j), lengths y > |y-h| > |h-f|, all 3J lengths distinct.
import sys
from ortools.sat.python import cp_model
def solve(J, secs):
    m = 3*J; md = cp_model.CpModel()
    y = [md.NewIntVar(1, m, "") for _ in range(J)]; h = [md.NewIntVar(1, m, "") for _ in range(J)]
    f = [md.NewIntVar(1, m, "") for _ in range(J)]
    b = [md.NewIntVar(1, m, "") for _ in range(J)]; c = [md.NewIntVar(1, m, "") for _ in range(J)]
    for j in range(J):
        md.AddAbsEquality(b[j], y[j]-h[j]); md.AddAbsEquality(c[j], h[j]-f[j])
        md.Add(y[j] > b[j]); md.Add(b[j] > c[j])
    md.AddAllDifferent(y+h+f); md.AddAllDifferent(y+b+c)
    for j in range(J-1): md.Add(y[j] > y[j+1])
    s = cp_model.CpSolver(); s.parameters.max_time_in_seconds = secs; s.parameters.num_workers = 4
    r = s.Solve(md)
    if r not in (cp_model.OPTIMAL, cp_model.FEASIBLE): return None
    return [(s.Value(y[j]), s.Value(h[j]), s.Value(f[j])) for j in range(J)]
for J in map(int, sys.argv[2:]):
    st = solve(J, float(sys.argv[1]))
    print(J, st, flush=True)
