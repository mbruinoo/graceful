"""Odd k = 4m+3+2u: keep the difference side of E(m,u) (P, beta, D fixed),
add two top labels, an extra outer x* (d-role used by one X-X leg x0 -> x*),
and re-solve the sum side alpha: P -> ([m+1,m+t] u {x*}) minus {x0}."""
import sys
from ortools.sat.python import cp_model
from even import E_beta
from core import check

def odd_from_E(m, u, T=30):
    t, beta = E_beta(m, u); B = m+t; k = 2*t+1; N = m+2*k
    used = set(range(m+1, m+t+1)) | {B+p for p in beta} | {B+p-beta[p] for p in beta}
    free = sorted(set(range(m+1, N+1)) - used)          # t+2 labels
    P = [B+p for p in beta]; X = list(range(m+1, m+t+1))
    M = cp_model.CpModel()
    star = {z: M.NewBoolVar('') for z in free}           # x* = z
    M.AddExactlyOne(star.values())
    xx = {(x0, z): M.NewBoolVar('') for x0 in X for z in free if x0 + z in free}
    M.AddExactlyOne(xx.values())
    for z in free: M.Add(sum(v for (x0, zz), v in xx.items() if zz == z) == star[z])
    # alpha: each e in P gets one partner in X u {x*}
    A = {(e, x): M.NewBoolVar('') for e in P for x in X + free if x + e in free and x != e}
    for e in P: M.AddExactlyOne([A[e, x] for x in X + free if (e, x) in A])
    for x in X:   # x used by alpha unless x = x0
        M.Add(sum(A[e, x] for e in P if (e, x) in A) + sum(v for (x0, z), v in xx.items() if x0 == x) == 1)
    for z in free:
        M.Add(sum(A[e, z] for e in P if (e, z) in A) == star[z])
    # every free label covered once: x*, the X-X inner, or a sum
    for f in free:
        cov = [star[f]] + [v for (x0, z), v in xx.items() if x0 + z == f] + [A[e, f-e] for e in P if (e, f-e) in A]
        M.Add(sum(cov) == 1)
    S = cp_model.CpSolver(); S.parameters.max_time_in_seconds = T; S.parameters.num_workers = 1
    r = S.Solve(M)
    if r in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        legs = [(e - beta[e-B], e) for e in P]
        legs += [(x + e, x) for (e, x), v in A.items() if S.Value(v)]
        (x0, z), = [k_ for k_, v in xx.items() if S.Value(v)]
        legs.append((x0 + z, x0))
        return (x0, z), check(m, k, legs)
    return 'inf' if r == cp_model.INFEASIBLE else '?'

if __name__ == '__main__':
    for m in range(int(sys.argv[1]), int(sys.argv[2])+1):
        for u in range(0, m+1):
            print(m, u, 'k', 4*m+3+2*u, odd_from_E(m, u), flush=True)
