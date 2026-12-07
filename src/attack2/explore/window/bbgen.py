"""General BB: given X (outer set of small labels), extra fixed legs (e.g. loops) and k,
find P, alpha (X->P sums), beta (P->X differences) filling the rest of [m+1, m+2k];
minimise translation pieces (p+1 -> x+-1, x+-2)."""
import sys
from ortools.sat.python import cp_model
from core import check

def bbgen(m, k, X, fixed_legs, T=60, workers=1, minp=True, steps=(1, -1, 2, -2)):
    N = m+2*k; used = set(X) | {u for u, v in fixed_legs} | {v for u, v in fixed_legs}
    R = [e for e in range(m+1, N+1) if e not in used]; Rs = set(R)
    M = cp_model.CpModel()
    inP = {e: M.NewBoolVar('') for e in R}
    F = {(x, e): M.NewBoolVar('') for x in X for e in R if x+e in Rs}
    G = {(e, x): M.NewBoolVar('') for x in X for e in R if e-x in Rs and e-x > x}
    for x in X:
        M.AddExactlyOne([F[x, e] for e in R if (x, e) in F]); M.AddExactlyOne([G[e, x] for e in R if (e, x) in G])
    for e in R:
        M.Add(sum(F[x, e] for x in X if (x, e) in F) == inP[e])
        M.Add(sum(G[e, x] for x in X if (e, x) in G) == inP[e])
        cov = [F[x, e-x] for x in X if (x, e-x) in F] + [G[e+x, x] for x in X if (e+x, x) in G]
        M.Add(sum(cov) + inP[e] == 1)
    if minp:
        st = []
        for (x, e), v in F.items():
            pred = [F[x2, e-1] for s in steps for x2 in [x - s] if (x2, e-1) in F]
            z = M.NewBoolVar(''); M.Add(z >= v - sum(pred)); st.append(z)
        for (e, x), v in G.items():
            pred = [G[e-1, x2] for s in steps for x2 in [x - s] if (e-1, x2) in G]
            z = M.NewBoolVar(''); M.Add(z >= v - sum(pred)); st.append(z)
        M.Minimize(sum(st))
    S = cp_model.CpSolver(); S.parameters.max_time_in_seconds = T; S.parameters.num_workers = workers
    r = S.Solve(M)
    if r in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        alpha = {e: x for (x, e), v in F.items() if S.Value(v)}
        beta = {e: x for (e, x), v in G.items() if S.Value(v)}
        legs = [(x+e, x) for e, x in alpha.items()] + [(e-x, e) for e, x in beta.items()] + list(fixed_legs)
        assert check(m, k, legs)
        return alpha, beta, (S.ObjectiveValue() if minp else None), r == cp_model.OPTIMAL
    return 'inf' if r == cp_model.INFEASIBLE else '?'

def pieces(mp):
    ps = sorted(mp); out = []; cur = [ps[0]]
    for p in ps[1:]:
        d = mp[p] - mp[cur[-1]]
        if p == cur[-1]+1 and d != 0 and abs(d) <= 2 and (len(cur) == 1 or d == mp[cur[1]] - mp[cur[0]]): cur.append(p)
        else: out.append(cur); cur = [p]
    out.append(cur); return out

def show(mp, sign):
    for c in pieces(mp):
        p0, p1 = c[0], c[-1]; st = (mp[c[1]] - mp[c[0]]) if len(c) > 1 else 0
        print(f"    e {p0}..{p1} (len {len(c)}) -> x {mp[p0]}..{mp[p1]} step {st}  {'sums' if sign > 0 else 'diffs'} {p0+sign*mp[p0]}..{p1+sign*mp[p1]}")

if __name__ == '__main__':
    m = int(sys.argv[1]); T = float(sys.argv[2])
    k = 4*m+3; X = [x for x in range(m+1, 3*m+3) if x != 3*m]
    r = bbgen(m, k, X, [(6*m, 3*m)], T)
    if isinstance(r, tuple):
        alpha, beta, obj, opt = r
        print('m', m, 'k', k, 'pieces', obj, 'opt' if opt else '')
        print('  beta (P->X differences):'); show(beta, -1)
        print('  alpha (P<-X sums):'); show(alpha, +1)
    else: print(r)
