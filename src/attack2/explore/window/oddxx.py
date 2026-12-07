"""Odd k = 2t+1: X=[m+1,m+t+1] all outer, legs X->P sum, P->X difference,
and exactly one X->X sum leg.  Report the X-X leg."""
import sys
from ortools.sat.python import cp_model
from core import check

def oddxx(m, t, T=30, fixxx=None):
    k = 2*t+1; N = m+2*k; X = range(m+1, m+t+2); B = m+t+1; R = range(B+1, N+1)
    M = cp_model.CpModel()
    inP = {e: M.NewBoolVar('') for e in R}
    F = {(x, e): M.NewBoolVar('') for x in X for e in R if x+e <= N}
    G = {(e, x): M.NewBoolVar('') for x in X for e in R if e-x > B}
    XX = {(x, y): M.NewBoolVar('') for x in X for y in X if x+y > B and x+y <= N}
    if fixxx: M.Add(XX[fixxx] == 1)
    M.Add(sum(XX.values()) == 1)
    for x in X:
        M.Add(sum(F[x, e] for e in R if (x, e) in F) + sum(XX[x, y] for y in X if (x, y) in XX) == 1)
        M.Add(sum(G[e, x] for e in R if (e, x) in G) + sum(XX[y, x] for y in X if (y, x) in XX) == 1)
    for e in R:
        M.Add(sum(F[x, e] for x in X if (x, e) in F) == inP[e])
        M.Add(sum(G[e, x] for x in X if (e, x) in G) == inP[e])
        cov = [F[x, e-x] for x in X if (x, e-x) in F] + [G[e+x, x] for x in X if (e+x, x) in G] + [XX[x, e-x] for x in X if (x, e-x) in XX]
        M.Add(sum(cov) + inP[e] == 1)
    S = cp_model.CpSolver(); S.parameters.max_time_in_seconds = T; S.parameters.num_workers = 1
    r = S.Solve(M)
    if r in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        legs = [(x+e, x) for (x, e), v in F.items() if S.Value(v)] + [(e-x, e) for (e, x), v in G.items() if S.Value(v)] + [(x+y, x) for (x, y), v in XX.items() if S.Value(v)]
        assert check(m, k, legs), legs
        return [(x, y) for (x, y), v in XX.items() if S.Value(v)][0], legs
    return 'inf' if r == cp_model.INFEASIBLE else '?'

if __name__ == '__main__':
    m = int(sys.argv[1])
    for t in range(2*m+1, 3*m+2):
        r = oddxx(m, t, float(sys.argv[2]) if len(sys.argv) > 2 else 30)
        print(m, t, 'k', 2*t+1, r if not isinstance(r, tuple) else ('XX leg', r[0], 'inner', sum(r[0]), 'rel', sum(r[0]) - (m+t+1)), flush=True)
