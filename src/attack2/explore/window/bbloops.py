"""BB on X1=[m+1,m+t] plus c loops on [m+t+1, m+t+c] (inners 2x).  k = 2t+c."""
import sys
from ortools.sat.python import cp_model
from core import check

def bbloops(m, t, c, T=20, workers=1):
    k = 2*t+c; N = m+2*k; X = range(m+1, m+t+1); Lp = list(range(m+t+1, m+t+c+1))
    inn = {2*z for z in Lp}
    if max(inn, default=0) > N: return 'inf'
    B = m+t+c; R = [e for e in range(B+1, N+1) if e not in inn]
    M = cp_model.CpModel()
    inP = {e: M.NewBoolVar('') for e in R}
    F = {(x, e): M.NewBoolVar('') for x in X for e in R if x+e <= N and x+e not in inn}
    G = {(e, x): M.NewBoolVar('') for x in X for e in R if e-x > B and e-x not in inn}
    for x in X:
        M.AddExactlyOne([F[x, e] for e in R if (x, e) in F]); M.AddExactlyOne([G[e, x] for e in R if (e, x) in G])
    for e in R:
        M.Add(sum(F[x, e] for x in X if (x, e) in F) == inP[e])
        M.Add(sum(G[e, x] for x in X if (e, x) in G) == inP[e])
        cov = [F[x, e-x] for x in X if (x, e-x) in F] + [G[e+x, x] for x in X if (e+x, x) in G]
        M.Add(sum(cov) + inP[e] == 1)
    S = cp_model.CpSolver(); S.parameters.max_time_in_seconds = T; S.parameters.num_workers = workers
    r = S.Solve(M)
    if r in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        legs = [(x+e, x) for (x, e), v in F.items() if S.Value(v)] + [(e-x, e) for (e, x), v in G.items() if S.Value(v)] + [(2*z, z) for z in Lp]
        assert check(m, k, legs)
        return legs
    return 'inf' if r == cp_model.INFEASIBLE else '?'

if __name__ == '__main__':
    m = int(sys.argv[1])
    for k in range(4*m+3, 6*m+4, 2):
        row = []
        for c in range(1, 2*m+2, 2):
            t = (k - c)//2
            if t < 1: continue
            r = bbloops(m, t, c, 15)
            row.append(f"c={c}:{'#' if isinstance(r, list) else r}")
        print(m, k, ' '.join(row), flush=True)
