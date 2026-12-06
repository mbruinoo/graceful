# uev.py -- upper subproblem of the one-swap design for even k: lower [k+1, 3k/2] -> 2k (i=j), [3k/2+1, 2k-2] -> 2k-1
# (j=i+1), u=(5k-2)/2 -> k/2-1. Upper mirrored: I=[1,k-2]-{k/2+2} + {k,k}; J={0}+[2,k-1]; sums odd {1,5..k+1} + even [k+2,2k-2]
import sys
from ortools.sat.python import cp_model
from usub import diag
def data(k):
    I = [i for i in range(1, k-1) if i != k//2+2] + [k]
    need = {i: 1 for i in I}; need[k] = 2
    J = [0] + list(range(2, k))
    S = [1] + list(range(5, k+2, 2)) + list(range(k+2, 2*k-1, 2))
    return I, need, J, S
def solve(k, secs=30, fix=(), workers=4):
    I, need, J, S = data(k)
    md = cp_model.CpModel(); Ss = set(S)
    x = {(i, j): md.NewBoolVar("") for i in I for j in J if i+j in Ss}
    for i in I: md.Add(sum(x[i, j] for j in J if (i, j) in x) == need[i])
    for j in J: md.AddExactlyOne(x[i, j] for i in I if (i, j) in x)
    for s in S: md.AddExactlyOne(x[i, s-i] for i in I if (i, s-i) in x)
    for e in fix: md.Add(x[e] == 1)
    reg = []
    for (i, j) in x:
        for d, w in ((1, 2), (2, 1)):
            if (i+d, j+d) in x:
                b = md.NewBoolVar(""); md.AddImplication(b, x[i, j]); md.AddImplication(b, x[i+d, j+d]); reg.append(w*b)
    md.Maximize(sum(reg))
    s = cp_model.CpSolver(); s.parameters.max_time_in_seconds = secs; s.parameters.num_workers = workers
    st = s.Solve(md)
    if st not in (cp_model.OPTIMAL, cp_model.FEASIBLE): return s.StatusName(st), None
    return s.StatusName(st), sorted(e for e in x if s.Value(x[e]))
if __name__ == "__main__":
    for k in map(int, sys.argv[1:]):
        st, P = solve(k)
        if P is None: print('k=%d %s' % (k, st), flush=True); continue
        print('k=%d k%%12=%d %s blocks=%d' % (k, k % 12, st, len(diag(P, 0))))
        h = k//2
        for a, b, s, d in diag(P, 0):
            print('   i [h%+d..k%+d]/%d d=%d  j h%+d..k%+d sums %d..%d' % (a-h, b-k, s, d, a+d-h, b+d-k, 2*a+d, 2*b+d), flush=True)
