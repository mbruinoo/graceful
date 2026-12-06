# stemreg with b2 fixed: r(0)=J-1, r(1)=0, r(j)=J-j (j>=2)  =>  B2 = {2J-1, J-1} + {2J-2j : j>=2}
import sys, time
from ortools.sat.python import cp_model
import stemreg
def fix(md, J, r, w, b2, b4, f1, f2):
    md.Add(r[0] == J-1); md.Add(r[1] == 0)
    for j in range(2, J): md.Add(r[j] == J - j)
secs = float(sys.argv[1])
for J in map(int, sys.argv[2:]):
    t = time.time(); md, V, reg = stemreg.build(J, fix)
    s = cp_model.CpSolver(); s.parameters.max_time_in_seconds = secs; s.parameters.num_workers = 4
    st = s.Solve(md)
    print(J, s.StatusName(st), s.ObjectiveValue(), s.BestObjectiveBound(), 'of', len(reg), round(time.time()-t, 1), flush=True)
    if st in (cp_model.OPTIMAL, cp_model.FEASIBLE): stemreg.show(J, s, V)
