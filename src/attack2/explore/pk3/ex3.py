# ex3.py -- lower split at mp (A: [1,mp] d=0, B: [mp+1,k-2] d=+1, C: upper hub mp+2 -> lower leaf mp+1, length 2k).
# upper remainder with a Family-I-like template; minimise exceptions.
import sys
from ortools.sat.python import cp_model
def data(k, mp):
    I = [i for i in range(1, k-1) if i != mp+2] + [k]
    need = {i: 1 for i in I}; need[k] = 2
    J = [0] + list(range(2, k))
    S = [1] + list(range(5, 2*mp+2, 2)) + list(range(2*mp+2, 2*k-1, 2))
    return I, need, J, S
def tmplI(k, mp, i):
    if i == 1: return -1
    if i <= mp: return 1
    if i == k: return -2
    return 2 if i % 2 == 1 else -2
def solve(k, mp, T, secs=30):
    I, need, J, S = data(k, mp); Ss = set(S)
    assert sum(I) + k + sum(J) == sum(S), (k, mp)
    md = cp_model.CpModel()
    X = {(i, j): md.NewBoolVar("") for i in I for j in J if i+j in Ss}
    for i in I: md.Add(sum(X[i, j] for j in J if (i, j) in X) == need[i])
    for j in J: md.AddExactlyOne(X[i, j] for i in I if (i, j) in X)
    for s in S: md.AddExactlyOne(X[i, s-i] for i in I if (i, s-i) in X)
    md.Minimize(sum(need[i] - X.get((i, i+T(i)), 0) for i in I))
    s = cp_model.CpSolver(); s.parameters.max_time_in_seconds = secs; s.parameters.num_workers = 8
    st = s.Solve(md)
    if st not in (cp_model.OPTIMAL, cp_model.FEASIBLE): return s.StatusName(st), None, None
    P = sorted(e for e in X if s.Value(X[e]))
    return s.StatusName(st), int(s.ObjectiveValue()), P
if __name__ == "__main__":
    for k in map(int, sys.argv[2:]):
        m = k//2
        for mp in [m + int(v) for v in sys.argv[1].split(',')]:
            T = lambda i: tmplI(k, mp, i)
            st, ob, P = solve(k, mp, T)
            if P is None: print(k, mp-m, st); continue
            print(k, 'mp=m%+d' % (mp-m), st, ob, [(i, j, j-i, i+j) for i, j in P if j-i != T(i)], flush=True)
