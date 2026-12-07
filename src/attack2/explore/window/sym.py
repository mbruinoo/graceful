"""Symmetric BB(m,t): P symmetric under r -> 3t+1-r, D-problem only:
beta: P -> X=[m+1,m+t] bijection with diffs D, D and its mirror disjoint, P = rest.
alpha(p) = beta(3t+1-p).  Minimise pieces of beta (p+1 -> x+s)."""
import sys
from ortools.sat.python import cp_model

def symbb(m, t, T=60, steps=(2, -2, 1, -1), minp=True, workers=1, extra=None):
    n3 = 3*t; R = range(1, n3+1); X = range(m+1, m+t+1); mir = lambda r: n3+1-r
    M = cp_model.CpModel()
    inP = {r: M.NewBoolVar('') for r in R}; inD = {r: M.NewBoolVar('') for r in R}
    for r in R:
        M.Add(inP[r] == inP[mir(r)])
        M.Add(inP[r] + inD[r] + inD[mir(r)] == 1)
    b = {(p, x): M.NewBoolVar('') for p in R for x in X if p - x >= 1}
    for p in R: M.Add(sum(b[p, x] for x in X if (p, x) in b) == inP[p])
    for x in X: M.AddExactlyOne([b[p, x] for p in R if (p, x) in b])
    for d in R: M.Add(sum(b[d+x, x] for x in X if (d+x, x) in b) == inD[d])
    if extra: extra(M, inP, inD, b)
    if minp:
        st = []
        for (p, x), v in b.items():
            pred = [b[p-1, x-s] for s in steps if (p-1, x-s) in b]
            z = M.NewBoolVar(''); M.Add(z >= v - sum(pred)); st.append(z)
        M.Minimize(sum(st))
    S = cp_model.CpSolver(); S.parameters.max_time_in_seconds = T; S.parameters.num_workers = workers
    r = S.Solve(M)
    if r in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        beta = {p: x for (p, x), v in b.items() if S.Value(v)}
        return beta, (S.ObjectiveValue() if minp else None), r == cp_model.OPTIMAL
    return 'infeasible' if r == cp_model.INFEASIBLE else None

def legs_from(m, t, beta):
    n3 = 3*t; base = m + t; legs = []
    for p, x in beta.items():
        e = base + p
        legs.append((e - x, e))                     # outer e, d = x (difference)
        legs.append((x + e, x)) if False else None
    for p in beta:
        x = beta[n3+1-p]; e = base + p
        legs.append((x + e, x))                     # outer x, d = e (sum)
    return legs

def pieces(mp):
    ps = sorted(mp); out = []; cur = [ps[0]]
    for p in ps[1:]:
        if p == cur[-1]+1 and abs(mp[p]-mp[cur[-1]]) <= 2 and mp[p] != mp[cur[-1]] and (len(cur) == 1 or mp[p]-mp[cur[-1]] == mp[cur[1]]-mp[cur[0]]):
            cur.append(p)
        else: out.append(cur); cur = [p]
    out.append(cur); return out

def show(m, t, beta):
    for c in pieces(beta):
        p0, p1 = c[0], c[-1]; st = (beta[c[1]]-beta[c[0]]) if len(c) > 1 else 0
        print(f"  p {p0}..{p1} (len {len(c)}) -> x {beta[p0]}..{beta[p1]} step {st}   diffs {p0-beta[p0]}..{p1-beta[p1]}")

if __name__ == '__main__':
    from core import check
    m, T = int(sys.argv[1]), float(sys.argv[2])
    ts = [int(a) for a in sys.argv[3:]] or range(2*m+1, 3*m+3)
    for t in ts:
        r = symbb(m, t, T)
        if not isinstance(r, tuple): print(m, t, r, flush=True); continue
        beta, obj, opt = r
        legs = legs_from(m, t, beta)
        print(m, t, 'u', t-2*m-1, 'pieces', obj, 'opt' if opt else '', 'valid', check(m, 2*t, legs), flush=True)
        show(m, t, beta)
