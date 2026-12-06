# ex4.py -- like ex1 but other templates. name: T1 = (1->0, [2,m] d=+1, band [m+1, m+2x] d=-2, then even -2 / odd +2)
#                                            T2 = same low part, top: even +2 / odd -2 after band (band d=+2)
import sys
from ortools.sat.python import cp_model
from ex1 import data
def T(name, k, x, i):
    m = k//2
    if i == 1: return -1
    if i <= m: return 1
    if name == 'T1':
        if i <= m+2*x: return -2
        return -2 if i % 2 == 0 else 2
    if name == 'T2':
        if i == k: return -2
        if i <= m+2*x: return 2
        return 2 if i % 2 == 0 else -2
    if name == 'T3':   # band d=-2 then even +2 / odd -2
        if i == k: return -2
        if i <= m+2*x: return -2
        return 2 if i % 2 == 0 else -2
def solve(k, f, secs=30):
    I, need, J, S = data(k); Ss = set(S)
    md = cp_model.CpModel()
    X = {(i, j): md.NewBoolVar("") for i in I for j in J if i+j in Ss}
    for i in I: md.Add(sum(X[i, j] for j in J if (i, j) in X) == need[i])
    for j in J: md.AddExactlyOne(X[i, j] for i in I if (i, j) in X)
    for s in S: md.AddExactlyOne(X[i, s-i] for i in I if (i, s-i) in X)
    md.Minimize(sum(need[i] - X.get((i, i+f(i)), 0) for i in I))
    s = cp_model.CpSolver(); s.parameters.max_time_in_seconds = secs; s.parameters.num_workers = 8
    st = s.Solve(md)
    P = sorted(e for e in X if s.Value(X[e]))
    return s.StatusName(st), int(s.ObjectiveValue()), P
if __name__ == "__main__":
    name = sys.argv[1]
    for k in map(int, sys.argv[2:]):
        out = []
        for x in range(0, k//4 - 1):
            f = lambda i: T(name, k, x, i)
            st, ob, P = solve(k, f, 10)
            out.append((ob, x, st[0], [(i, j) for i, j in P if j-i != f(i)]))
        out.sort(key=lambda t: t[0])
        print(k, name, [(o, x, s) for o, x, s, _ in out[:6]]); print('   best', out[0][3], flush=True)
