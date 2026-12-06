# ex1.py -- upper remainder (mirrored) for even k with Family-I/II lower half (A, B, C fixed).
# I = [1,k-2]-{m+2} + {k,k}; J = {0}+[2,k-1]; sums {1} + odd[5,k+1] + even[k+2,2k-2]. m = k/2.
# Template (Family II style): i<=m+1: d=-1; i in [m+3, m+2x]: d=-2; i>m+2x: even d=-2, odd d=+2.
# Minimise the number of hub copies not on the template, for each x.
import sys
from ortools.sat.python import cp_model
def data(k):
    m = k//2
    I = [i for i in range(1, k-1) if i != m+2] + [k]
    need = {i: 1 for i in I}; need[k] = 2
    J = [0] + list(range(2, k))
    S = [1] + list(range(5, k+2, 2)) + list(range(k+2, 2*k-1, 2))
    return I, need, J, S
def tmpl(k, x, i):
    m = k//2
    if i <= m+1: return -1
    if i <= m+2*x: return -2
    return -2 if i % 2 == 0 else 2
def solve(k, x, secs=60, maxexc=None, extra=None):
    I, need, J, S = data(k); Ss = set(S); Js = set(J)
    md = cp_model.CpModel()
    X = {(i, j): md.NewBoolVar("") for i in I for j in J if i+j in Ss}
    for i in I: md.Add(sum(X[i, j] for j in J if (i, j) in X) == need[i])
    for j in J: md.AddExactlyOne(X[i, j] for i in I if (i, j) in X)
    for s in S: md.AddExactlyOne(X[i, s-i] for i in I if (i, s-i) in X)
    exc = []
    for i in I:
        j = i + tmpl(k, x, i)
        t = X.get((i, j), 0)
        exc.append(need[i] - t)
    obj = sum(exc)
    if maxexc is not None: md.Add(obj <= maxexc)
    md.Minimize(obj)
    s = cp_model.CpSolver(); s.parameters.max_time_in_seconds = secs; s.parameters.num_workers = 8
    st = s.Solve(md)
    if st not in (cp_model.OPTIMAL, cp_model.FEASIBLE): return s.StatusName(st), None, None
    P = sorted(e for e in X if s.Value(X[e]))
    ex = [(i, j, j-i, i+j) for (i, j) in P if j - i != tmpl(k, x, i) or (i == k and False)]
    return s.StatusName(st), int(s.ObjectiveValue()), P
if __name__ == "__main__":
    k = int(sys.argv[1]); m = k//2
    for x in range(0, (m-3)//2+1):
        st, ob, P = solve(k, x, secs=float(sys.argv[2]) if len(sys.argv) > 2 else 20)
        if P is None: print(k, x, st); continue
        ex = [(i, j, j-i, i+j) for (i, j) in P if j-i != tmpl(k, x, i)]
        print(k, 'x=%d' % x, st, ob, 'exc (i,j,d,s) rel m:', [(i-m, j-m, j-i, i+j) for i, j, _, _ in ex], flush=True)
