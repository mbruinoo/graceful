"""CP-core template for symmetric BB(m,t):
P meets the middle third [t+1,2t] exactly in the interval Pm=[t+1+r, 2t-r];
beta maps Pm onto an interval Xm=[m+1+a, m+a+n] of X (n=t-2r) -- this part is a CP
instance; the r low P-elements G (in [1,t]) and their mirrors G' carry the rest."""
import sys
from ortools.sat.python import cp_model

def cpcore(m, t, r, a, T=20):
    n3 = 3*t; R = range(1, n3+1); X = range(m+1, m+t+1); mir = lambda z: n3+1-z
    n = t - 2*r
    if a < 0 or a > 2*r: return None
    Pm = set(range(t+1+r, 2*t-r+1)); Xm = set(range(m+1+a, m+a+n+1))
    M = cp_model.CpModel()
    inP = {z: M.NewBoolVar('') for z in R}; inD = {z: M.NewBoolVar('') for z in R}
    for z in R:
        M.Add(inP[z] == inP[mir(z)]); M.Add(inP[z] + inD[z] + inD[mir(z)] == 1)
        if t < z <= 2*t: M.Add(inP[z] == (1 if z in Pm else 0))
    b = {}
    for p in R:
        for x in X:
            if p - x < 1: continue
            if (p in Pm) != (x in Xm): continue
            b[p, x] = M.NewBoolVar('')
    for p in R: M.Add(sum(b[p, x] for x in X if (p, x) in b) == inP[p])
    for x in X: M.AddExactlyOne([b[p, x] for p in R if (p, x) in b])
    for d in R: M.Add(sum(b[d+x, x] for x in X if (d+x, x) in b) == inD[d])
    S = cp_model.CpSolver(); S.parameters.max_time_in_seconds = T; S.parameters.num_workers = 1
    res = S.Solve(M)
    if res in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        return {p: x for (p, x), v in b.items() if S.Value(v)}
    return 'inf' if res == cp_model.INFEASIBLE else '?'

if __name__ == '__main__':
    m = int(sys.argv[1]); us = [int(z) for z in sys.argv[2:]] or range(1, m+2)
    for u in us:
        t = 2*m+1+u; found = False
        for r in range(0, u+2):
            for a in range(0, 2*r+1):
                bt = cpcore(m, t, r, a)
                if isinstance(bt, dict):
                    G = sorted(p for p in bt if p <= t)
                    print(f"m={m} u={u} t={t} r={r} a={a}  G={G} beta(G)={[bt[g] for g in G]}  G'->{[bt[3*t+1-g] for g in G]}  H={[3*t+1-g-bt[3*t+1-g] for g in G]}  Gdiffs={[g-bt[g] for g in G]}", flush=True)
                    found = True; break
            if found: break
        if not found: print(m, u, 'none', flush=True)
