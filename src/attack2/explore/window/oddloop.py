"""Odd k = 2t+1: BB on X=[m+1,m+t] plus one loop z (outer z, d=z, inner 2z).
Region above X: labels [m+t+1, m+4t+2].  Which loop positions are feasible?"""
import sys
from ortools.sat.python import cp_model
from core import check

def bbloop(m, t, z, T=20):
    B = m+t; N = m+4*t+2; R = range(B+1, N+1); X = range(m+1, m+t+1)
    if z not in R or 2*z not in R: return None
    M = cp_model.CpModel()
    inP = {e: M.NewBoolVar('') for e in R}
    M.Add(inP[z] == 0); M.Add(inP[2*z] == 0)
    F = {(x, e): M.NewBoolVar('') for x in X for e in R if x+e <= N and x+e not in (z, 2*z) and e not in (z, 2*z)}
    G = {(e, x): M.NewBoolVar('') for x in X for e in R if e-x > B and e-x not in (z, 2*z) and e not in (z, 2*z)}
    for x in X:
        M.AddExactlyOne([F[x, e] for e in R if (x, e) in F]); M.AddExactlyOne([G[e, x] for e in R if (e, x) in G])
    for e in R:
        if e in (z, 2*z): continue
        M.Add(sum(F[x, e] for x in X if (x, e) in F) == inP[e])
        M.Add(sum(G[e, x] for x in X if (e, x) in G) == inP[e])
        cov = [F[x, e-x] for x in X if (x, e-x) in F] + [G[e+x, x] for x in X if (e+x, x) in G]
        M.Add(sum(cov) + inP[e] == 1)
    S = cp_model.CpSolver(); S.parameters.max_time_in_seconds = T; S.parameters.num_workers = 1
    r = S.Solve(M)
    if r in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        legs = [(x+e, x) for (x, e), v in F.items() if S.Value(v)] + [(e-x, e) for (e, x), v in G.items() if S.Value(v)] + [(2*z, z)]
        assert check(m, 2*t+1, legs)
        return legs
    return 'inf' if r == cp_model.INFEASIBLE else '?'

if __name__ == '__main__':
    m = int(sys.argv[1])
    for t in range(2*m+1, 3*m+2):
        B = m+t; N = m+4*t+2
        row = ''
        for z in range(B+1, N//2+1):
            r = bbloop(m, t, z, 10)
            row += '#' if isinstance(r, list) else ('.' if r == 'inf' else '?')
        print(m, t, 'k', 2*t+1, 'z from', B+1, row, flush=True)
