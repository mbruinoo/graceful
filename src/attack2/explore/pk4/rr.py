# rr.py -- reduced problem R(u): k = 4u-2, m = 2u-1, N = 3u.
# hubs [1,N]; leaves {0} u [2,N+1] - {m}; sums {1} u odd [5,2N-1] u {2m+6}.  (top block d=+1 forced, P -> k/2 forced)
import sys
from ortools.sat.python import cp_model
def data(u):
    m, N = 2*u-1, 3*u
    I = list(range(1, N+1)); J = [0] + [j for j in range(2, N+2) if j != m]
    S = [1] + list(range(5, 2*N, 2)) + [2*m+6]
    return I, J, S
def solve(u, secs, workers=4, fix=(), forbid_d=None):
    I, J, S = data(u)
    md = cp_model.CpModel(); Ss = set(S)
    x = {(i, j): md.NewBoolVar("") for i in I for j in J if i+j in Ss}
    for i in I: md.AddExactlyOne(x[i, j] for j in J if (i, j) in x)
    for j in J: md.AddExactlyOne(x[i, j] for i in I if (i, j) in x)
    for s in S: md.AddExactlyOne(x[i, s-i] for i in I if (i, s-i) in x)
    for e in fix: md.Add(x[e] == 1)
    R = []
    for (i, j) in x:
        if (i+1, j+1) in x:
            b = md.NewBoolVar(""); md.AddImplication(b, x[i, j]); md.AddImplication(b, x[i+1, j+1]); R.append(b)
    md.Maximize(sum(R))
    s = cp_model.CpSolver(); s.parameters.max_time_in_seconds = secs; s.parameters.num_workers = workers
    st = s.Solve(md)
    if st not in (cp_model.OPTIMAL, cp_model.FEASIBLE): return s.StatusName(st), None, 0, 0
    P = sorted(e for e in x if s.Value(x[e]))
    return s.StatusName(st), P, s.ObjectiveValue(), s.BestObjectiveBound()
def blocks(P):
    out = []
    for i, j in sorted(P):
        if out and out[-1][1] == i-1 and out[-1][2] == j-i: out[-1][1] = i
        else: out.append([i, i, j-i])
    return out
if __name__ == "__main__":
    secs = float(sys.argv[1])
    for u in map(int, sys.argv[2:]):
        st, P, ob, bd = solve(u, secs)
        m, N = 2*u-1, 3*u
        print('u=%d k=%d m=%d N=%d %s obj=%d bound=%d' % (u, 4*u-2, m, N, st, ob, bd))
        if P:
            for a, b, d in blocks(P): print('   [%d,%d] d=%d  j %d..%d sums %d..%d   (a-m=%d b-m=%d)' % (a, b, d, a+d, b+d, 2*a+d, 2*b+d, a-m, b-m))
        sys.stdout.flush()
