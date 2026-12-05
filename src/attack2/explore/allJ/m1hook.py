# M = 1, J = 2,3 mod 4: is there a centre-0 growth placement of S(J,2,1) whose mids are the hooked top
# {3J, 3J-1, ..., 2J+2} u {2J}?  (feasibility only)
import sys
from ortools.sat.python import cp_model
def solve(J, secs):
    m = 3*J; md = cp_model.CpModel()
    Y = list(range(2*J+2, 3*J+1)) + [2*J]
    h = [md.NewIntVar(1, m, "") for _ in range(J)]; f = [md.NewIntVar(1, m, "") for _ in range(J)]
    b = [md.NewIntVar(1, m, "") for _ in range(J)]; c = [md.NewIntVar(1, m, "") for _ in range(J)]
    for j in range(J):
        md.AddAbsEquality(b[j], Y[j]-h[j]); md.AddAbsEquality(c[j], h[j]-f[j]); md.Add(b[j] < Y[j]); md.Add(c[j] < b[j])
    md.AddAllDifferent([md.NewConstant(y) for y in Y] + h + f); md.AddAllDifferent([md.NewConstant(y) for y in Y] + b + c)
    s = cp_model.CpSolver(); s.parameters.max_time_in_seconds = secs; s.parameters.num_workers = 4
    r = s.Solve(md)
    return {cp_model.OPTIMAL: "found", cp_model.FEASIBLE: "found", cp_model.INFEASIBLE: "none"}.get(r, "unknown"), \
        ([(Y[j], s.Value(h[j]), s.Value(f[j])) for j in range(J)] if r in (cp_model.OPTIMAL, cp_model.FEASIBLE) else None)
for J in map(int, sys.argv[2:]): print(J, *solve(J, float(sys.argv[1])), flush=True)
