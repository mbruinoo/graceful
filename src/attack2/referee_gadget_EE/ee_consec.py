# ee_consec.py -- a3bool §3.4 first bullet, solver part: TB cores (A=3,q=2,s=J) with {u_1}=[0,J-1]
# (equivalently, by §3.3, every bottom pair consecutive, lb = b_2 + 1).  Own CP-SAT model from Lemma 22.1.
import sys
from ortools.sat.python import cp_model
def solve(J, secs, force_consec):
    md = cp_model.CpModel(); T = 3 * J
    u = [md.NewIntVar(0, T - 1, "u%d" % i) for i in range(J)]
    h = [md.NewIntVar(0, T - 1, "h%d" % i) for i in range(J)]
    lt = [md.NewIntVar(0, T - 1, "t%d" % i) for i in range(J)]
    b = [md.NewIntVar(1, 2 * J, "b%d" % i) for i in range(J)]
    lb = [md.NewIntVar(1, 2 * J, "l%d" % i) for i in range(J)]
    md.AddAllDifferent(u + h + lt); md.AddAllDifferent(b + lb)
    for i in range(J): md.Add(u[i] <= J - 1)
    if force_consec:
        for i in range(J): md.Add(lb[i] == b[i] + 1)
    S = []
    for i in range(J):
        a = md.NewIntVar(1, J, "s%d" % i); md.AddAbsEquality(a, h[i] - lt[i]); S.append(a)
    md.AddAllDifferent(S)
    cv = []
    for i in range(J):
        for e in (u[i], u[i] + b[i], b[i] + h[i], h[i] + lb[i]):
            v = md.NewIntVar(0, 4 * J - 1, ""); md.Add(v == e); cv.append(v)
        md.Add(h[i] > u[i]); md.Add(b[i] < lb[i])
        md.Add(h[i] + J + 1 + i >= 3 * J); md.Add(h[i] + J + 1 + i <= 4 * J - 1)
    md.AddAllDifferent(cv); md.AddAllDifferent([h[i] + J + 1 + i for i in range(J)])
    sv = cp_model.CpSolver(); sv.parameters.max_time_in_seconds = secs; sv.parameters.num_workers = 4
    r = sv.Solve(md)
    return {cp_model.OPTIMAL: "SAT", cp_model.FEASIBLE: "SAT", cp_model.INFEASIBLE: "INF"}.get(r, "TO")
for J in [int(x) for x in sys.argv[1].split(',')]:
    print(J, "u1=[0,J-1] only:", solve(J, float(sys.argv[2]), False), " with lb=b+1 added:", solve(J, float(sys.argv[2]), True), flush=True)
