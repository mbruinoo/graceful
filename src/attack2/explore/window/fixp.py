"""Given X, P, D-set and S-set, find beta: P->X with diffs = D and alpha: P->X with sums = S
(two independent problems).  Minimise pieces optionally."""
from ortools.sat.python import cp_model

def match(P, X, T, sign, T_lim=30, minp=False, steps=(1,-1,2,-2)):
    Ts = set(T)
    M = cp_model.CpModel()
    v = {(p, x): M.NewBoolVar('') for p in P for x in X if p + sign*x in Ts}
    for p in P: M.AddExactlyOne([v[p, x] for x in X if (p, x) in v])
    for x in X: M.AddExactlyOne([v[p, x] for p in P if (p, x) in v])
    for t in T: M.AddExactlyOne([v[p, x] for (p, x) in v if p + sign*x == t])
    if minp:
        st = []
        for (p, x), var in v.items():
            pred = [v[p-1, x-s] for s in steps if (p-1, x-s) in v]
            z = M.NewBoolVar(''); M.Add(z >= var - sum(pred)); st.append(z)
        M.Minimize(sum(st))
    S = cp_model.CpSolver(); S.parameters.max_time_in_seconds = T_lim; S.parameters.num_workers = 1
    r = S.Solve(M)
    if r in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        return {p: x for (p, x), var in v.items() if S.Value(var)}
    return 'inf' if r == cp_model.INFEASIBLE else '?'
