# sat3.py -- CP-SAT search for centre-0 growth placements of S(J,A,M) with "rows":
# each hub has q free leaves plus an arithmetic progression of M-q leaves with step J whose first
# terms fill a block [Z+1, Z+J] (so the progression terms form full rows of J consecutive cells).
#   python3 sat3.py J A M q [secs]
import sys
from ortools.sat.python import cp_model

def solve(J, A, M, q, secs=60, extra=None, workers=4, seed=0):
    m = J * (A + M); R = M - q
    md = cp_model.CpModel()
    P = [[md.NewIntVar(1, m, "") for _ in range(A)] for i in range(J)]
    F = [[md.NewIntVar(1, m, "") for _ in range(q)] for i in range(J)]
    Z = md.NewIntVar(0, m - J * R, "Z") if R > 0 else None
    p = [md.NewIntVar(1, m, "") for i in range(J)]
    labs = [x for i in range(J) for x in P[i] + F[i]]
    if R > 0:
        for i in range(J):
            md.Add(p[i] >= Z + 1); md.Add(p[i] <= Z + J)
            labs += [p[i] + k * J for k in range(R)]
    md.AddAllDifferent(labs)
    lens = []
    for i in range(J):
        path = [0] + P[i]
        Ls = []
        for a, b in zip(path, path[1:]):
            L = md.NewIntVar(1, m, ""); md.AddAbsEquality(L, a - b); Ls.append(L)
        for a, b in zip(Ls, Ls[1:]): md.Add(a > b)
        hub = P[i][-1]
        leafL = []
        for f in F[i]:
            L = md.NewIntVar(1, m, ""); md.AddAbsEquality(L, hub - f); leafL.append(L)
        if R > 0:
            for k in (0, R - 1):
                L = md.NewIntVar(1, m, ""); md.AddAbsEquality(L, hub - p[i] - k * J); leafL.append(L)
            # all progression lengths: hub on one side of the progression
            up = md.NewBoolVar("")
            md.Add(hub > p[i] + (R - 1) * J).OnlyEnforceIf(up)
            md.Add(hub < p[i]).OnlyEnforceIf(up.Not())
            for k in range(R):
                Lk = md.NewIntVar(1, m, "")
                md.Add(Lk == hub - p[i] - k * J).OnlyEnforceIf(up)
                md.Add(Lk == p[i] + k * J - hub).OnlyEnforceIf(up.Not())
                lens.append(Lk)
        for L in leafL[:q]: lens.append(L)
        for L in leafL: md.Add(Ls[-1] > L)
        lens += Ls
        for a, b in zip(F[i], F[i][1:]): md.Add(a < b)
    for i in range(J - 1): md.Add(P[i][0] > P[i + 1][0])
    md.AddAllDifferent(lens)
    if extra: extra(md, P, F, p, Z)
    s = cp_model.CpSolver(); s.parameters.max_time_in_seconds = secs; s.parameters.num_workers = workers
    s.parameters.random_seed = seed
    r = s.Solve(md)
    if r not in (cp_model.OPTIMAL, cp_model.FEASIBLE): return None
    out = []
    for i in range(J):
        path = [s.Value(x) for x in P[i]]
        leaves = [s.Value(x) for x in F[i]] + [s.Value(p[i]) + k * J for k in range(R)]
        out.append((path, sorted(leaves)))
    return out

if __name__ == "__main__":
    from check3 import check
    J, A, M, q = map(int, sys.argv[1:5]); secs = float(sys.argv[5]) if len(sys.argv) > 5 else 60
    sol = solve(J, A, M, q, secs)
    if sol is None: print("none/timeout"); sys.exit()
    print(check(J, A, M, sol))
    for path, l in sol: print(path, l)
