"""Parametric piecewise-affine bijections f: A -> B with {f(x) op x} = T (op = +1: x+f(x); op=-1: x-f(x)).
Piece r: x = X + dA*i, f(x) = Y + dB*i, i < L.  X, Y, L are c0 + c1*u + c2*w.  Kinds (dA, dB) chosen per piece.
Instances: list of (A, B, T, u, w, extra) where extra(x, y) is an optional linear condition checked at piece ends
(given as a function returning a list of (coef_x, coef_y, const) meaning coef_x*x + coef_y*y + const > 0)."""
import sys, json
from ortools.sat.python import cp_model
KINDS = [(dA, dB) for dA in (1, 2) for dB in (-2, -1, 1, 2)]
KINDS4 = KINDS + [(4, dB) for dB in (-4, -2, 2, 4)]

def build(instances, R, op, kinds=KINDS, cb=(-80, 80), cr=(-4, 4), time=300, workers=8):
    M = cp_model.CpModel()
    coef = {(r, f, d): M.NewIntVar(*(cb if d == 0 else cr), "") for r in range(R) for f in "XYL" for d in range(3)}
    kb = {(r, k): M.NewBoolVar("") for r in range(R) for k in kinds if (k[0] + op*k[1]) != 0}
    for r in range(R): M.AddExactlyOne([v for (rr, k), v in kb.items() if rr == r])
    for (A, B, T, u, w, extra) in instances:
        lo = min(min(A), min(B), min(T)); hi = max(max(A), max(B), max(T)); BIG = 10*(abs(lo)+abs(hi)+10)
        val = {(r, f): sum(coef[r, f, d]*c for d, c in enumerate((1, u, w))) for r in range(R) for f in "XYL"}
        bA = {z: [] for z in A}; bB = {z: [] for z in B}; bT = {z: [] for z in T}
        def prog(start, step, L, dom, bucket, en):
            S0 = M.NewIntVar(-BIG, BIG, ""); M.Add(S0 == start).OnlyEnforceIf(en)
            S1 = M.NewIntVar(-BIG, BIG, ""); M.Add(S1 == S0 + step*(L - 1)).OnlyEnforceIf(en)
            a, b = (S0, S1) if step > 0 else (S1, S0)
            d = abs(step)
            if d > 1:
                hq = M.NewIntVar(-BIG, BIG, ""); rem = M.NewIntVar(0, d-1, ""); M.Add(S0 == d*hq + rem)
            bs = []
            for z in dom:
                bb = M.NewBoolVar(""); M.AddImplication(bb, en)
                M.Add(a <= z).OnlyEnforceIf(bb); M.Add(z <= b).OnlyEnforceIf(bb)
                if d > 1: M.Add(rem == z % d).OnlyEnforceIf(bb)
                bucket[z].append(bb); bs.append(bb)
            M.Add(sum(bs) == L).OnlyEnforceIf(en); M.Add(sum(bs) == 0).OnlyEnforceIf(en.Not())
            return S0, S1
        for r in range(R):
            L = M.NewIntVar(1, len(A), ""); M.Add(L == val[r, 'L'])
            X, Y = val[r, 'X'], val[r, 'Y']
            for (rr, k), en in kb.items():
                if rr != r: continue
                dA, dB = k
                x0, x1 = prog(X, dA, L, A, bA, en)
                y0, y1 = prog(Y, dB, L, B, bB, en)
                prog(Y + op*X if False else X + op*Y, dA + op*dB, L, T, bT, en)
                if extra:
                    for (cx, cy, c0) in extra:
                        M.Add(cx*x0 + cy*y0 + c0 > 0).OnlyEnforceIf(en)
                        M.Add(cx*x1 + cy*y1 + c0 > 0).OnlyEnforceIf(en)
        for bucket in (bA, bB, bT):
            for z, bs in bucket.items(): M.AddExactlyOne(bs)
    absv = []
    for key, var in coef.items():
        if key[2] > 0:
            x = M.NewIntVar(0, 10, ""); M.AddAbsEquality(x, var); absv.append(x)
    M.Minimize(sum(absv))
    S = cp_model.CpSolver(); S.parameters.max_time_in_seconds = time; S.parameters.num_workers = workers
    res = S.Solve(M)
    if res not in (cp_model.OPTIMAL, cp_model.FEASIBLE): return None if res == cp_model.INFEASIBLE else "unknown"
    return {"coef": {f"{r},{f}": [S.Value(coef[r, f, d]) for d in range(3)] for r in range(R) for f in "XYL"},
            "kinds": [[k for (rr, k), v in kb.items() if rr == r and S.Value(v)][0] for r in range(R)], "op": op}

def realise(sol, u, w):
    f = {}
    for r, (dA, dB) in enumerate(sol["kinds"]):
        g = lambda F: sum(c*x for c, x in zip(sol["coef"][f"{r},{F}"], (1, u, w)))
        X, Y, L = g('X'), g('Y'), g('L')
        for i in range(L): f[X + dA*i] = Y + dB*i
    return f
