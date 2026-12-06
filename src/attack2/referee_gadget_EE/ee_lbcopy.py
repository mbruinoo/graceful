# ee_lbcopy.py -- a3bool §3.4, third bullet: TB cores (A=3, q=2, s=J, every stem one top and one bottom leaf)
# with delta_i = J+1+i and bottom leaves lb_i = g+i (i = 0..J-1).  Claim: possible only for g = J+1.
# Own CP-SAT model written from Lemma 22.1; no g is skipped.
import sys
from ortools.sat.python import cp_model
def solve(J, g, secs):
    md = cp_model.CpModel(); T = 3 * J
    u = [md.NewIntVar(0, T - 1, "u%d" % i) for i in range(J)]
    h = [md.NewIntVar(0, T - 1, "h%d" % i) for i in range(J)]
    lt = [md.NewIntVar(0, T - 1, "t%d" % i) for i in range(J)]
    lb = [g + i for i in range(J)]
    if lb[-1] > 2 * J: return "impossible(range)"
    b = [md.NewIntVarFromDomain(cp_model.Domain.FromValues([v for v in range(1, 2 * J + 1) if v not in lb]), "b%d" % i) for i in range(J)]
    md.AddAllDifferent(u + h + lt); md.AddAllDifferent(b)
    S = []
    for i in range(J):
        a = md.NewIntVar(1, J, "s%d" % i); md.AddAbsEquality(a, h[i] - lt[i]); S.append(a)
    md.AddAllDifferent(S)
    co = []
    for i in range(J):
        co += [u[i], u[i] + b[i], b[i] + h[i], h[i] + lb[i]]
        md.Add(h[i] > u[i]); md.Add(b[i] < lb[i])
        md.Add(h[i] + J + 1 + i >= 3 * J); md.Add(h[i] + J + 1 + i <= 4 * J - 1)
    cv = []
    for i, e in enumerate(co):
        v = md.NewIntVar(0, 4 * J - 1, "c%d" % i); md.Add(v == e); cv.append(v)
    md.AddAllDifferent(cv)
    md.AddAllDifferent([h[i] + J + 1 + i for i in range(J)])
    sv = cp_model.CpSolver(); sv.parameters.max_time_in_seconds = secs; sv.parameters.num_workers = 4
    r = sv.Solve(md)
    return {cp_model.OPTIMAL: "SAT", cp_model.FEASIBLE: "SAT", cp_model.INFEASIBLE: "INF"}.get(r, "TO")
for J in range(int(sys.argv[1]), int(sys.argv[2]) + 1):
    print(J, [(g, solve(J, g, float(sys.argv[3]))) for g in range(1, J + 2)], flush=True)
