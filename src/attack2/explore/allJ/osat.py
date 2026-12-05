# CP-SAT search for oriented Skolem sequences of order J, maximising regularity
# (number of i whose hub and orientation continue an arithmetic pattern with step 2 in i).
# usage: python3 osat.py J [seconds]
import sys
from ortools.sat.python import cp_model
def solve(J, secs=60, step=2, extra=None):
    md = cp_model.CpModel()
    h = {i: md.NewIntVar(1, 2*J, f"h{i}") for i in range(1, J+1)}
    U = {i: md.NewBoolVar(f"U{i}") for i in range(1, J+1)}
    f = {i: md.NewIntVar(1, 2*J, f"f{i}") for i in range(1, J+1)}
    for i in range(1, J+1):
        md.Add(h[i] + i >= J+1); md.Add(h[i] + i <= 2*J)
        md.Add(f[i] == h[i] - i).OnlyEnforceIf(U[i]); md.Add(f[i] == h[i] + i).OnlyEnforceIf(U[i].Not())
    md.AddAllDifferent([h[i] + i for i in range(1, J+1)])
    md.AddAllDifferent(list(h.values()) + list(f.values()))
    reg = []
    for i in range(1+step, J+1-step):
        b = md.NewBoolVar("")
        md.Add(h[i+step] - h[i] == h[i] - h[i-step]).OnlyEnforceIf(b)
        md.Add(U[i+step] == U[i]).OnlyEnforceIf(b); md.Add(U[i-step] == U[i]).OnlyEnforceIf(b)
        reg.append(b)
    if extra: extra(md, h, U, f)
    md.Maximize(sum(reg))
    s = cp_model.CpSolver(); s.parameters.max_time_in_seconds = secs; s.parameters.num_workers = 4
    r = s.Solve(md)
    if r not in (cp_model.OPTIMAL, cp_model.FEASIBLE): return None
    return {i: (s.Value(h[i]), 'U' if s.Value(U[i]) else 'L') for i in h}, s.ObjectiveValue(), r == cp_model.OPTIMAL
if __name__ == "__main__":
    J = int(sys.argv[1]); secs = float(sys.argv[2]) if len(sys.argv) > 2 else 60
    res = solve(J, secs)
    if not res: print("none"); sys.exit()
    sol, obj, opt = res
    print(f"J={J} regular={obj} opt={opt}")
    for i in range(1, J+1):
        hh, o = sol[i]; print(f"{i}:{hh}{o}", end=" ")
    print()
