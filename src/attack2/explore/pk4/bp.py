# bp.py -- minimise the number of breakpoints of d(i) = j - i along i (upper remainder of up.py)
import sys
from ortools.sat.python import cp_model
from up import data
def solve(k, secs, workers=2, hint=None):
    I, J, S = data(k)
    md = cp_model.CpModel(); Ss = set(S)
    x = {(i, j): md.NewBoolVar("") for i in I for j in J if i+j in Ss}
    for i in I: md.AddExactlyOne(x[i, j] for j in J if (i, j) in x)
    for j in J: md.AddExactlyOne(x[i, j] for i in I if (i, j) in x)
    for s in S: md.AddExactlyOne(x[i, s-i] for i in I if (i, s-i) in x)
    R = []
    for (i, j) in x:
        if (i+1, j+1) in x:
            b = md.NewBoolVar(""); md.AddImplication(b, x[i, j]); md.AddImplication(b, x[i+1, j+1]); R.append(b)
    md.Maximize(sum(R))
    s = cp_model.CpSolver(); s.parameters.max_time_in_seconds = secs; s.parameters.num_workers = workers
    st = s.Solve(md)
    P = sorted(e for e in x if s.Value(x[e]))
    return s.StatusName(st), P, s.ObjectiveValue(), s.BestObjectiveBound()
def blocks(P):
    out = []; P = sorted(P)
    for i, j in P:
        if out and out[-1][1] == i-1 and out[-1][2] == j-i: out[-1][1] = i
        else: out.append([i, i, j-i])
    return out
if __name__ == "__main__":
    secs = float(sys.argv[1])
    for k in map(int, sys.argv[2:]):
        st, P, ob, bd = solve(k, secs)
        print('k=%d %s obj=%d bound=%d nblocks=%d' % (k, st, ob, bd, len(blocks(P))))
        for a, b, d in blocks(P): print('   [%d,%d] d=%d  len=%d  j %d..%d sums %d..%d' % (a, b, d, b-a+1, a+d, b+d, 2*a+d, 2*b+d))
        sys.stdout.flush()
