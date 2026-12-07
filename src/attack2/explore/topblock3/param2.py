"""Parametric run search, general frame.  Instance (m, k, u, w): labels [m+1, m+2k].
Run r, length L, i = 0..L-1:   outer v = V + i,  target x = X + e*i (e = +1 or -1),
  sign '+' (sum leg, needs e=+1):  inner = v + x  (step 2)
  sign '-' (difference leg, e=-1): inner = v - x  (step 2), needs 2x < v.
Types: 'S' = sum, e=+1 ; 'D' = difference, e=-1.
Each of V, X, L is c0 + c1*u + c2*w (integer coefficients).
Constraints: outer runs and inner progressions partition [m+1, m+2k];
target runs partition the outer set."""
import sys, json
from ortools.sat.python import cp_model

def build(instances, types, cb=(-60, 60), cr=(-6, 6), time=300, workers=8, fixed=None, verbose=False, minimize=True):
    M = cp_model.CpModel(); R = len(types)
    coef = {(r, f, d): M.NewIntVar(*(cb if d == 0 else cr), "") for r in range(R) for f in "VXL" for d in range(3)}
    if fixed:
        for key, val in fixed.items(): M.Add(coef[key] == val)
    for (m, k, u, w) in instances:
        lo, hi = m+1, m+2*k; dom = range(lo, hi+1)
        val = {(r, f): sum(coef[r, f, d]*c for d, c in enumerate((1, u, w))) for r in range(R) for f in "VXL"}
        cellb = {z: [] for z in dom}; outb = {z: [] for z in dom}; tgtb = {z: [] for z in dom}
        def prog(start_expr, step, L, buckets):
            A = M.NewIntVar(-4*hi, 4*hi, ""); M.Add(A == start_expr)
            last = M.NewIntVar(-4*hi, 4*hi, ""); M.Add(last == A + step*(L-1))
            if step > 0: M.Add(A >= lo); M.Add(last <= hi); a, b = A, last
            else: M.Add(last >= lo); M.Add(A <= hi); a, b = last, A
            if abs(step) == 2:
                h = M.NewIntVar(-4*hi, 4*hi, ""); par = M.NewBoolVar(""); M.Add(A == 2*h + par)
            bs = []
            for z in dom:
                bb = M.NewBoolVar("")
                M.Add(a <= z).OnlyEnforceIf(bb); M.Add(z <= b).OnlyEnforceIf(bb)
                if abs(step) == 2:
                    M.AddImplication(bb, par if z % 2 else par.Not())
                for bucket in buckets: bucket[z].append(bb)
                bs.append(bb)
            M.Add(sum(bs) == L)
        for r, t in enumerate(types):
            L = M.NewIntVar(1, k, ""); M.Add(L == val[r, 'L'])
            V, X = val[r, 'V'], val[r, 'X']
            prog(V, 1, L, [cellb, outb])
            if t == 'S':
                prog(X, 1, L, [tgtb]); prog(V + X, 2, L, [cellb])
            else:
                prog(X, -1, L, [tgtb]); prog(V - X, 2, L, [cellb])
                M.Add(2*X < V)
        for z in dom:
            M.AddExactlyOne(cellb[z])
            M.Add(sum(tgtb[z]) == sum(outb[z]))
    if minimize:
        absv = []
        for key, var in coef.items():
            if key[2] > 0:
                a = M.NewIntVar(0, 10, ""); M.AddAbsEquality(a, var); absv.append(a)
        M.Minimize(sum(absv))
    S = cp_model.CpSolver(); S.parameters.max_time_in_seconds = time; S.parameters.num_workers = workers
    S.parameters.log_search_progress = verbose
    res = S.Solve(M)
    if res not in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        return None if res == cp_model.INFEASIBLE else "unknown"
    return {f"{r},{f}": [S.Value(coef[r, f, d]) for d in range(3)] for r in range(R) for f in "VXL"}, res == cp_model.OPTIMAL

def realise(sol, types, m, k, u, w):
    legs = []
    for r, t in enumerate(types):
        g = lambda f: sum(c*x for c, x in zip(sol[f"{r},{f}"], (1, u, w)))
        V, X, L = g('V'), g('X'), g('L')
        for i in range(L):
            v = V + i
            if t == 'S': x = X + i; legs.append((v + x, v))
            else: x = X - i; legs.append((v - x, v))
    return legs

def show(sol, types):
    for r, t in enumerate(types):
        print("  run", r, t, "  ".join(f"{f}={sol[f'{r},{f}']}" for f in "VXL"))
