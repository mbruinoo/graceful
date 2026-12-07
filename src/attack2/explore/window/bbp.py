"""BB(m,t) in relative form: X=[m+1,m+t] (values), P subset [1,3t];
f: X->P with sums p+x, g: P->X with diffs p-x; P, sums, diffs tile [1,3t].
Validity (labels): e=m+t+p, need e-x > x for diff legs.  Minimise pieces."""
import sys
from ortools.sat.python import cp_model

def bbp(m, t, T=60, steps=(1, -1, 2, -2), workers=2, fix=None):
    n3 = 3*t; X = range(m+1, m+t+1); R = range(1, n3+1)
    M = cp_model.CpModel()
    inP = {p: M.NewBoolVar('') for p in R}
    F = {(x, p): M.NewBoolVar('') for x in X for p in R if p + x <= n3}
    G = {(p, x): M.NewBoolVar('') for x in X for p in R if p - x >= 1 and m+t+p > 2*x}
    for x in X:
        M.AddExactlyOne([F[x, p] for p in R if (x, p) in F])
        M.AddExactlyOne([G[p, x] for p in R if (p, x) in G])
    for p in R:
        M.Add(sum(F[x, p] for x in X if (x, p) in F) == inP[p])
        M.Add(sum(G[p, x] for x in X if (p, x) in G) == inP[p])
        cover = [F[x, p-x] for x in X if (x, p-x) in F] + [G[p+x, x] for x in X if (p+x, x) in G]
        M.Add(sum(cover) + inP[p] == 1)
    st = []
    for (x, p), v in F.items():
        pred = [F[x-1, p-s] for s in steps if (x-1, p-s) in F]
        z = M.NewBoolVar(''); M.Add(z >= v - sum(pred)); st.append(z)
    for (p, x), v in G.items():
        pred = [G[p-s, x-1] for s in steps if (p-s, x-1) in G]
        z = M.NewBoolVar(''); M.Add(z >= v - sum(pred)); st.append(z)
    if fix: fix(M, inP, F, G)
    M.Minimize(sum(st))
    S = cp_model.CpSolver(); S.parameters.max_time_in_seconds = T; S.parameters.num_workers = workers
    r = S.Solve(M)
    if r not in (cp_model.OPTIMAL, cp_model.FEASIBLE): return None
    f = {x: p for (x, p), v in F.items() if S.Value(v)}
    g = {x: p for (p, x), v in G.items() if S.Value(v)}
    return f, g, S.ObjectiveValue(), r == cp_model.OPTIMAL

def pieces_of(mp):
    xs = sorted(mp); out = []; cur = [xs[0]]
    for x in xs[1:]:
        if x == cur[-1]+1 and (len(cur) == 1 and abs(mp[x]-mp[cur[-1]]) in (1, 2) or len(cur) > 1 and mp[x]-mp[cur[-1]] == mp[cur[1]]-mp[cur[0]]):
            cur.append(x)
        else: out.append(cur); cur = [x]
    out.append(cur)
    return [(c[0], c[-1], mp[c[0]], (mp[c[1]]-mp[c[0]]) if len(c) > 1 else 0) for c in out]

def to_legs(m, t, f, g):
    legs = []
    for x, p in f.items(): legs.append((x + m+t+p, x))          # outer x, d = e, inner x+e
    for x, p in g.items(): legs.append((m+t+p - x, m+t+p))      # outer e, d = x, inner e-x
    return legs

if __name__ == '__main__':
    from core import check
    m, t, T = int(sys.argv[1]), int(sys.argv[2]), float(sys.argv[3])
    res = bbp(m, t, T)
    if not res: print('none'); sys.exit()
    f, g, obj, opt = res
    print(m, t, 'pieces', obj, 'opt' if opt else '', 'valid', check(m, 2*t, to_legs(m, t, f, g)))
    print(' P', sorted(f.values()))
    print(' f (x-range, p0, step):', pieces_of(f))
    print(' g (x-range, p0, step):', pieces_of(g))
