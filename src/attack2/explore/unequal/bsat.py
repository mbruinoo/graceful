"""CP-SAT: centre-0 growth placement of the banana tree B(M_1..M_J).
Usage: python3 bsat.py SECS M1 M2 ... MJ
Returns stems (mid, hub, leaves) or None (INFEASIBLE proved) or 'UNKNOWN'."""
import sys
from ortools.sat.python import cp_model
from check import check_banana

def solve(Ms, secs=60, workers=4, extra=None):
    J = len(Ms); m = 2 * J + sum(Ms)
    md = cp_model.CpModel()
    x = [md.NewIntVar(1, m, "x%d" % i) for i in range(J)]
    h = [md.NewIntVar(1, m, "h%d" % i) for i in range(J)]
    lf = [[md.NewIntVar(1, m, "l%d_%d" % (i, k)) for k in range(Ms[i])] for i in range(J)]
    a = [md.NewIntVar(1, m, "") for i in range(J)]           # |x-h|
    b = [[md.NewIntVar(1, m, "") for k in range(Ms[i])] for i in range(J)]  # |h-l|
    for i in range(J):
        md.AddAbsEquality(a[i], x[i] - h[i]); md.Add(x[i] > a[i])
        for k in range(Ms[i]):
            md.AddAbsEquality(b[i][k], h[i] - lf[i][k]); md.Add(a[i] > b[i][k])
        for k in range(Ms[i] - 1):
            md.Add(lf[i][k] < lf[i][k + 1])
    for i in range(J - 1):
        if Ms[i] == Ms[i + 1]:
            md.Add(x[i] > x[i + 1])
    md.AddAllDifferent(x + h + [v for r in lf for v in r])
    md.AddAllDifferent(x + a + [v for r in b for v in r])
    if extra: extra(md, x, h, lf, a, b, m)
    s = cp_model.CpSolver(); s.parameters.max_time_in_seconds = secs
    s.parameters.num_workers = workers
    r = s.Solve(md)
    if r == cp_model.INFEASIBLE: return None
    if r not in (cp_model.OPTIMAL, cp_model.FEASIBLE): return "UNKNOWN"
    st = [(s.Value(x[i]), s.Value(h[i]), [s.Value(v) for v in lf[i]]) for i in range(J)]
    err = check_banana(Ms, st)
    assert err is None, err
    return st

if __name__ == "__main__":
    secs = float(sys.argv[1]); Ms = list(map(int, sys.argv[2:]))
    print(Ms, solve(Ms, secs))
