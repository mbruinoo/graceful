# up.py -- the upper remainder for the "all-diagonal" lower half (k = 2 mod 4):
# lower hubs k+a -> leaf k-a for a in [1,k-2] minus ap = k/2+3; hub 2k+1 -> leaves 1 and k/2-3; hub ap goes up.
# Mirrored: hubs i in [1,k-2] u {P = 3k/2-2}; leaves j in {0} u [2,k-1]; sums odd [1,2k-3] - {3, 3k/2+4} u {k+6, 2k-2}.
import sys
from ortools.sat.python import cp_model
sys.path.insert(0, '../pk2'); from usub import diag
def data(k):
    I = list(range(1, k-1)) + [3*k//2-2]
    J = [0] + list(range(2, k))
    S = [s for s in range(1, 2*k-2, 2) if s not in (3, 3*k//2+4)] + [k+6, 2*k-2]
    return I, J, S
def solve(k, secs=30, fix=(), extra=None, reg=True, workers=4):
    I, J, S = data(k)
    md = cp_model.CpModel(); Ss = set(S)
    x = {(i, j): md.NewBoolVar("") for i in I for j in J if i+j in Ss}
    for i in I: md.AddExactlyOne(x[i, j] for j in J if (i, j) in x)
    for j in J: md.AddExactlyOne(x[i, j] for i in I if (i, j) in x)
    for s in S: md.AddExactlyOne(x[i, s-i] for i in I if (i, s-i) in x)
    for e in fix: md.Add(x[e] == 1)
    if extra: extra(md, x)
    if reg:
        R = []
        for (i, j) in x:
            for d, w in ((1, 1), (2, 2)):
                if (i+d, j+d) in x:
                    b = md.NewBoolVar(""); md.AddImplication(b, x[i, j]); md.AddImplication(b, x[i+d, j+d]); R.append(w*b)
        md.Maximize(sum(R))
    s = cp_model.CpSolver(); s.parameters.max_time_in_seconds = secs; s.parameters.num_workers = workers
    st = s.Solve(md)
    if st not in (cp_model.OPTIMAL, cp_model.FEASIBLE): return s.StatusName(st), None
    return s.StatusName(st), sorted(e for e in x if s.Value(x[e]))
if __name__ == "__main__":
    secs = 60
    for k in map(int, sys.argv[1:]):
        st, P = solve(k, secs)
        print('k=%d %s' % (k, st))
        if P:
            for a, b, s, d in diag(P, 0): print('   i %d..%d /%d  d=%d   (sums %d..%d)' % (a, b, s, d, 2*a+d, 2*b+d))
