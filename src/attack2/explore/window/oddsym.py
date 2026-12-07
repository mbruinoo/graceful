"""Odd k=2t+1, X=[m+1,m+t+1], X-X leg (m+t+1 -> m+1), inner rel m+1 (base B=m+t+1).
Quasi-symmetric: P symmetric under r -> 3t+2-r, beta: P -> [m+2, m+t+1] with diffs D,
alpha(p) = beta(3t+2-p) - 1, sums = 3t+1-D.  Tiling: [1,3t+1] = {m+1} u D u P u (3t+1-D)."""
import sys
from ortools.sat.python import cp_model
from core import check

def oddsym(m, t, T=30, extra=None):
    L = 3*t+1; R = range(1, L+1); Xb = range(m+2, m+t+2); mu = lambda r: L+1-r; nu = lambda r: L - r
    M = cp_model.CpModel()
    inP = {r: M.NewBoolVar('') for r in R}; inD = {r: M.NewBoolVar('') for r in R}
    for r in R:
        if mu(r) in inP: M.Add(inP[r] == inP[mu(r)])
        else: M.Add(inP[r] == 0)
        other = [inD[nu(r)]] if nu(r) in inD else []
        M.Add(inP[r] + inD[r] + sum(other) + (1 if r == m+1 else 0) == 1)
    b = {(p, x): M.NewBoolVar('') for p in R for x in Xb if p - x >= 1}
    for p in R: M.Add(sum(b[p, x] for x in Xb if (p, x) in b) == inP[p])
    for x in Xb: M.AddExactlyOne([b[p, x] for p in R if (p, x) in b])
    for d in R: M.Add(sum(b[d+x, x] for x in Xb if (d+x, x) in b) == inD[d])
    if extra: extra(M, inP, inD, b)
    S = cp_model.CpSolver(); S.parameters.max_time_in_seconds = T; S.parameters.num_workers = 1
    res = S.Solve(M)
    if res in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        return {p: x for (p, x), v in b.items() if S.Value(v)}
    return 'inf' if res == cp_model.INFEASIBLE else '?'

def legs_odd(m, t, beta):
    B = m+t+1; L = 3*t+1; legs = [(2*m+t+2, m+t+1)]
    for p, x in beta.items():
        e = B + p
        legs.append((e - x, e))
        a = beta[L+1-p] - 1
        legs.append((a + e, a))
    return legs

if __name__ == '__main__':
    m = int(sys.argv[1])
    for t in range(2*m+1, 3*m+2):
        r = oddsym(m, t, 30)
        if isinstance(r, dict):
            ok = check(m, 2*t+1, legs_odd(m, t, r))
            print(m, t, 'k', 2*t+1, 'ok' if ok else 'BAD', 'P', sorted(r), flush=True)
        else: print(m, t, 'k', 2*t+1, r, flush=True)
