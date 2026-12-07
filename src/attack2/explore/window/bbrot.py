"""BB on X1=[m+1,m+t] plus a rotation block Z=[z0+1, z0+c] (c odd; sums = interval
centred at twice the centre of Z).  k = 2t+c.  Z placed at z0 (default right above X)."""
import sys
from ortools.sat.python import cp_model
from core import check

def rot(z0, c):
    h = (c-1)//2; Z = list(range(z0+1, z0+c+1))
    return [(Z[i] + Z[(i+h+1) % c], Z[i]) for i in range(c)]      # (inner, outer)

def bbrot(m, t, c, z0=None, T=20):
    k = 2*t+c; N = m+2*k; X = range(m+1, m+t+1)
    if z0 is None: z0 = m+t
    rl = rot(z0, c); hole = {u for u, v in rl} | {v for u, v in rl}
    if max(hole) > N or min(hole) <= m+t: return 'inf'
    R = [e for e in range(m+t+1, N+1) if e not in hole]
    M = cp_model.CpModel()
    inP = {e: M.NewBoolVar('') for e in R}
    F = {(x, e): M.NewBoolVar('') for x in X for e in R if x+e <= N and x+e not in hole}
    G = {(e, x): M.NewBoolVar('') for x in X for e in R if e-x > m+t and e-x not in hole}
    for x in X:
        M.AddExactlyOne([F[x, e] for e in R if (x, e) in F]); M.AddExactlyOne([G[e, x] for e in R if (e, x) in G])
    for e in R:
        M.Add(sum(F[x, e] for x in X if (x, e) in F) == inP[e])
        M.Add(sum(G[e, x] for x in X if (e, x) in G) == inP[e])
        cov = [F[x, e-x] for x in X if (x, e-x) in F] + [G[e+x, x] for x in X if (e+x, x) in G]
        M.Add(sum(cov) + inP[e] == 1)
    S = cp_model.CpSolver(); S.parameters.max_time_in_seconds = T; S.parameters.num_workers = 1
    r = S.Solve(M)
    if r in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        legs = [(x+e, x) for (x, e), v in F.items() if S.Value(v)] + [(e-x, e) for (e, x), v in G.items() if S.Value(v)] + rl
        assert check(m, k, legs)
        return legs
    return 'inf' if r == cp_model.INFEASIBLE else '?'

if __name__ == '__main__':
    m = int(sys.argv[1])
    for k in range(4*m+3, 6*m+4, 2):
        row = []
        for c in range(1, 2*m+4, 2):
            t = (k - c)//2
            r = bbrot(m, t, c, None, 15)
            row.append(f"c={c}:{'#' if isinstance(r, list) else r}")
        print(m, k, ' '.join(row), flush=True)
