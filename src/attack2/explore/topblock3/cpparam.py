"""Parametric piecewise-translation solutions of a 'sum permutation' problem:
permutation sigma of [1,n] with {i+sigma(i)} = target set.  Piece r: domain [a, a+L-1],
sigma(i) = i + d.  a, L, d are c0 + c1*u + c2*w over instance coordinates (u, w).
Instances: list of (n, target_set, u, w)."""
import sys, json
from ortools.sat.python import cp_model

def build(instances, R, cb=(-80, 80), cr=(-4, 4), time=120, workers=8, fixed=None, sym=False):
    M = cp_model.CpModel()
    coef = {(r, f, d): M.NewIntVar(*(cb if d == 0 else cr), "") for r in range(R) for f in "aLd" for d in range(3)}
    if fixed:
        for key, v in fixed.items(): M.Add(coef[key] == v)
    for r in range(R-1):   # symmetry breaking: domains in order
        pass
    for (n, T, u, w) in instances:
        val = {(r, f): sum(coef[r, f, d]*c for d, c in enumerate((1, u, w))) for r in range(R) for f in "aLd"}
        smin, smax = min(T), max(T)
        dom = {z: [] for z in range(1, n+1)}; img = {z: [] for z in range(1, n+1)}; sm = {z: [] for z in range(smin, smax+1)}
        prev_end = None
        for r in range(R):
            a, L, d = val[r, 'a'], val[r, 'L'], val[r, 'd']
            Lv = M.NewIntVar(1, n, ""); M.Add(Lv == L)
            M.Add(a == (1 if r == 0 else prev_end + 1)); prev_end = a + L - 1
            def prog(start, step, rng, bucket):
                A = M.NewIntVar(-10*n, 10*n, ""); M.Add(A == start)
                last = M.NewIntVar(-10*n, 10*n, ""); M.Add(last == A + step*(Lv - 1))
                M.Add(A >= min(rng)); M.Add(last <= max(rng))
                if step == 2:
                    h = M.NewIntVar(-10*n, 10*n, ""); p = M.NewBoolVar(""); M.Add(A == 2*h + p)
                bs = []
                for z in rng:
                    b = M.NewBoolVar(""); M.Add(A <= z).OnlyEnforceIf(b); M.Add(z <= last).OnlyEnforceIf(b)
                    if step == 2: M.AddImplication(b, p if z % 2 else p.Not())
                    bucket[z].append(b); bs.append(b)
                M.Add(sum(bs) == Lv)
            prog(a, 1, range(1, n+1), dom)
            prog(a + d, 1, range(1, n+1), img)
            prog(2*a + d, 2, range(smin, smax+1), sm)
        M.Add(prev_end == n)
        for z in range(1, n+1): M.AddExactlyOne(dom[z]); M.AddExactlyOne(img[z])
        for z in range(smin, smax+1):
            if z in T: M.AddExactlyOne(sm[z])
            else: M.Add(sum(sm[z]) == 0)
    absv = []
    for key, var in coef.items():
        if key[2] > 0:
            x = M.NewIntVar(0, 10, ""); M.AddAbsEquality(x, var); absv.append(x)
    M.Minimize(sum(absv))
    S = cp_model.CpSolver(); S.parameters.max_time_in_seconds = time; S.parameters.num_workers = workers
    res = S.Solve(M)
    if res not in (cp_model.OPTIMAL, cp_model.FEASIBLE): return None if res == cp_model.INFEASIBLE else "unknown"
    return {f"{r},{f}": [S.Value(coef[r, f, d]) for d in range(3)] for r in range(R) for f in "aLd"}

def realise(sol, R, u, w):
    sig = {}
    for r in range(R):
        g = lambda f: sum(c*x for c, x in zip(sol[f"{r},{f}"], (1, u, w)))
        a, L, d = g('a'), g('L'), g('d')
        for i in range(a, a+L): sig[i] = i + d
    return sig
