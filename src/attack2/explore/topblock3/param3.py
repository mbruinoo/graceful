"""Parametric run search, general frame with step-1/2 outer runs.
Instance (m, k, u, w): labels [m+1, m+2k].  Run r of kind (sg, dv, dx), length L:
  outer v = V + dv*i, target x = X + dx*i, inner = v + x ('S') or v - x ('D', needs 2x < v).
Kinds are chosen by the solver from an allowed list per run.
Each of V, X, L is c0 + c1*u + c2*w."""
import sys, json
from ortools.sat.python import cp_model

ALLK = [(s, dv, dx) for s in 'SD' for dv in (1, 2) for dx in (-2, -1, 1, 2)
        if (dv + dx if s == 'S' else dv - dx) != 0]

def build(instances, R, kinds=None, cb=(-60, 60), cr=(-6, 6), time=300, workers=8, verbose=False, fixed=None, hint=None):
    kinds = kinds or [ALLK]*R
    M = cp_model.CpModel()
    coef = {(r, f, d): M.NewIntVar(*(cb if d == 0 else cr), "") for r in range(R) for f in "VXL" for d in range(3)}
    kb = {(r, kd): M.NewBoolVar("") for r in range(R) for kd in kinds[r]}
    for r in range(R): M.AddExactlyOne([kb[r, kd] for kd in kinds[r]])
    if fixed:
        for key, val in fixed.items(): M.Add(coef[key] == val)
    for (m, k, u, w) in instances:
        lo, hi = m+1, m+2*k; dom = range(lo, hi+1); BIG = 8*hi
        val = {(r, f): sum(coef[r, f, d]*c for d, c in enumerate((1, u, w))) for r in range(R) for f in "VXL"}
        cellb = {z: [] for z in dom}; outb = {z: [] for z in dom}; tgtb = {z: [] for z in dom}
        def prog(start, step, L, buckets, en):
            """progression start + step*i, i<L, enforced if en"""
            A = M.NewIntVar(-BIG, BIG, ""); M.Add(A == start).OnlyEnforceIf(en)
            last = M.NewIntVar(-BIG, BIG, ""); M.Add(last == A + step*(L-1)).OnlyEnforceIf(en)
            a, b = (A, last) if step > 0 else (last, A)
            M.Add(a >= lo).OnlyEnforceIf(en); M.Add(b <= hi).OnlyEnforceIf(en)
            d = abs(step)
            if d > 1:
                h = M.NewIntVar(-BIG, BIG, ""); rem = M.NewIntVar(0, d-1, ""); M.Add(A == d*h + rem)
            bs = []
            for z in dom:
                bb = M.NewBoolVar(""); M.AddImplication(bb, en)
                M.Add(a <= z).OnlyEnforceIf(bb); M.Add(z <= b).OnlyEnforceIf(bb)
                if d > 1: M.Add(rem == z % d).OnlyEnforceIf(bb)
                for bucket in buckets: bucket[z].append(bb)
                bs.append(bb)
            M.Add(sum(bs) == L).OnlyEnforceIf(en)
            M.Add(sum(bs) == 0).OnlyEnforceIf(en.Not())
        for r in range(R):
            L = M.NewIntVar(1, k, ""); M.Add(L == val[r, 'L'])
            V, X = val[r, 'V'], val[r, 'X']
            for kd in kinds[r]:
                sg, dv, dx = kd; en = kb[r, kd]
                prog(V, dv, L, [cellb, outb], en)
                prog(X, dx, L, [tgtb], en)
                if sg == 'S': prog(V + X, dv + dx, L, [cellb], en)
                else:
                    prog(V - X, dv - dx, L, [cellb], en)
                    lastx = X + dx*(L-1); lastv = V + dv*(L-1)
                    M.Add(2*X < V).OnlyEnforceIf(en); M.Add(2*lastx < lastv).OnlyEnforceIf(en)
        for z in dom:
            M.AddExactlyOne(cellb[z]); M.Add(sum(tgtb[z]) == sum(outb[z]))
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
    sol = {"coef": {f"{r},{f}": [S.Value(coef[r, f, d]) for d in range(3)] for r in range(R) for f in "VXL"},
           "kinds": [[kd for kd in kinds[r] if S.Value(kb[r, kd])][0] for r in range(R)]}
    return sol, res == cp_model.OPTIMAL

def realise(sol, m, k, u, w):
    legs = []
    for r, (sg, dv, dx) in enumerate(sol["kinds"]):
        g = lambda f: sum(c*x for c, x in zip(sol["coef"][f"{r},{f}"], (1, u, w)))
        V, X, L = g('V'), g('X'), g('L')
        for i in range(L):
            v = V + dv*i; x = X + dx*i
            legs.append((v + x if sg == 'S' else v - x, v))
    return legs

def show(sol):
    for r, kd in enumerate(sol["kinds"]):
        print("  run", r, kd, "  ".join(f"{f}={sol['coef'][f'{r},{f}']}" for f in "VXL"))
