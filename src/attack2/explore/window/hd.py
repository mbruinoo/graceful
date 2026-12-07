"""BB-H ansatz (u = 2v+1 odd, t = 2q, q = m+v+1):
P = [2m+2, 2m+1+q] u [3m+5v+5, 4m+6v+5],  X = [m+1, m+2q],
D-problem: bijection beta: P -> X with {p - beta(p)} = [1,2m+1] u [3m+v+3, 3m+3v+3].
(S-problem is the mirror image r -> 3t+1-r.)  Feasibility / fewest pieces."""
import sys
from ortools.sat.python import cp_model

def sets(m, v):
    q = m+v+1
    P = list(range(2*m+2, 2*m+2+q)) + list(range(3*m+5*v+5, 4*m+6*v+6))
    X = list(range(m+1, m+2*q+1))
    D = list(range(1, 2*m+2)) + list(range(3*m+v+3, 3*m+3*v+4))
    return P, X, D

def solve(m, v, T=30, minpieces=False):
    P, X, D = sets(m, v); Ds = set(D)
    M = cp_model.CpModel()
    b = {(p, x): M.NewBoolVar('') for p in P for x in X if p - x in Ds}
    for p in P: M.AddExactlyOne([b[p, x] for x in X if (p, x) in b])
    for x in X: M.AddExactlyOne([b[p, x] for p in P if (p, x) in b])
    for d in D: M.AddExactlyOne([b[p, x] for (p, x) in b if p - x == d])
    if minpieces:
        st = []
        for (p, x), var in b.items():
            pred = [b[p-1, x-s] for s in (1, -1, 2, -2, 0) if (p-1, x-s) in b]
            z = M.NewBoolVar(''); M.Add(z >= var - sum(pred)); st.append(z)
        M.Minimize(sum(st))
    S = cp_model.CpSolver(); S.parameters.max_time_in_seconds = T; S.parameters.num_workers = 1
    r = S.Solve(M)
    if r in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        return {p: x for (p, x), var in b.items() if S.Value(var)}
    return 'infeasible' if r == cp_model.INFEASIBLE else None

if __name__ == '__main__':
    for m in range(1, int(sys.argv[1])+1):
        row = []
        for v in range(0, m//2+1):
            r = solve(m, v, 20)
            row.append('#' if isinstance(r, dict) else ('x' if r == 'infeasible' else '?'))
        print(m, ''.join(row), flush=True)
