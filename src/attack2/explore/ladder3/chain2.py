#!/usr/bin/env python3
"""Chain-2 ladder model in shifted coordinates (U=[1,7h], B=[m+1,m+2h]).
x_s (=q_s) start, sigma permutation of B, y_s = x_s+s = p_{sigma(s)}, z_s = y_s+sigma(s) first label.
Need y_s > x_{sigma(s)};  X,Y,Z,A partition U;  uppers (a,c,b), a<c<b, b,c in X, {b-a}u{b-c} = B.
Optional regularity objective: number of nonzero second differences of x_s, of sigma(s)."""
import sys
sys.dont_write_bytecode = True
from ortools.sat.python import cp_model

def build(m, h, orient=True, reg=False, fix=None):
    U = 7 * h; n = 2 * h; Bl = list(range(m + 1, m + n + 1))
    M = cp_model.CpModel()
    x = [M.NewIntVar(1, U, f"x{j}") for j in range(n)]
    sg = [M.NewIntVar(0, n - 1, f"sg{j}") for j in range(n)]   # index of sigma(s)
    M.AddAllDifferent(sg)
    y = [x[j] + Bl[j] for j in range(n)]
    sv = [M.NewIntVar(m + 1, m + n, "") for j in range(n)]
    for j in range(n): M.Add(sv[j] == sg[j] + m + 1)
    z = [M.NewIntVar(1, U, "") for j in range(n)]
    for j in range(n): M.Add(z[j] == y[j] + sv[j])
    E = [[M.NewBoolVar("") for t in range(n)] for j in range(n)]
    for j in range(n):
        M.AddExactlyOne(E[j]); M.AddExactlyOne([E[i][j] for i in range(n)])
        M.Add(sg[j] == sum(t * E[j][t] for t in range(n)))
        for t in range(n):
            M.Add(y[j] > x[t]).OnlyEnforceIf(E[j][t])
    a = [M.NewIntVar(1, U, "") for i in range(h)]
    b = [M.NewIntVar(1, U, "") for i in range(h)]
    c = [M.NewIntVar(1, U, "") for i in range(h)]
    M.AddAllDifferent(x + y + z + a)
    # b,c are exactly X: impose via all-different of (b+c) and membership
    M.AddAllDifferent(b + c)
    for v in b + c:
        bs = [M.NewBoolVar("") for _ in range(n)]
        for j in range(n): M.Add(v == x[j]).OnlyEnforceIf(bs[j])
        M.AddExactlyOne(bs)
    d1 = [M.NewIntVar(m + 1, m + n, "") for i in range(h)]
    d2 = [M.NewIntVar(m + 1, m + n, "") for i in range(h)]
    for i in range(h):
        if orient:
            M.Add(a[i] < c[i]); M.Add(c[i] < b[i]); M.Add(d1[i] == b[i] - a[i]); M.Add(d2[i] == b[i] - c[i])
        else:
            M.AddAbsEquality(d1[i], a[i] - b[i]); M.AddAbsEquality(d2[i], b[i] - c[i]); M.Add(d1[i] > d2[i])
    M.AddAllDifferent(d1 + d2)
    for i in range(h - 1): M.Add(d2[i] < d2[i + 1])
    if fix: fix(M, x, sg, a, b, c, d1, d2)
    obj = []
    if reg:
        for seq in (x, sg):
            for j in range(1, n - 1):
                t = M.NewBoolVar(""); M.Add(seq[j - 1] - 2 * seq[j] + seq[j + 1] == 0).OnlyEnforceIf(t.Not()); obj.append(t)
        for seq in (a, b, c):
            for j in range(1, h - 1):
                t = M.NewBoolVar(""); M.Add(seq[j - 1] - 2 * seq[j] + seq[j + 1] == 0).OnlyEnforceIf(t.Not()); obj.append(t)
        M.Minimize(sum(obj))
    return M, (x, sg, a, b, c)

def to_legs(m, h, x, sg, a, b, c):
    """Return (p,q,a,b,c) in ladder.py convention and legs in real coordinates."""
    n = 2 * h; T = m + 2 * h
    q = list(x); p = [None] * n
    for j in range(n): p[sg[j]] = x[j] + m + j + 1
    L = [(T + p[j] + m + j + 1, m + j + 1, T + q[j] + m + j + 1) for j in range(n)]
    L += [(T + a[i], T + b[i], T + c[i]) for i in range(h)]
    return L

def solve(m, h, tl=60, **kw):
    M, V = build(m, h, **kw)
    S = cp_model.CpSolver(); S.parameters.max_time_in_seconds = tl; S.parameters.num_workers = 4
    r = S.Solve(M)
    if r in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        return S.StatusName(r), [[S.Value(v) for v in vs] for vs in V]
    return S.StatusName(r), None

def show(m, h, vals):
    x, sg, a, b, c = vals; n = 2 * h
    print(" s   x   sig   y    z")
    for j in range(n):
        s = m + j + 1; print(f"{s:3d} {x[j]:4d} {sg[j]+m+1:4d} {x[j]+s:4d} {x[j]+s+sg[j]+m+1:4d}")
    print(" uppers (a,c,b; d1,d2):", [(a[i], c[i], b[i], b[i]-a[i], b[i]-c[i]) for i in range(h)])

if __name__ == "__main__":
    sys.path.insert(0, "../top3c")
    from check import is_block, splits
    tl = float(sys.argv[1]); reg = sys.argv[2] == "reg"
    for m in map(int, sys.argv[3:]):
        h = m + 2 if m % 2 else m + 3
        st, v = solve(m, h, tl, reg=reg)
        print(m, h, st, flush=True)
        if v:
            L = to_legs(m, h, *v); assert is_block(m, 3 * h, L) and m + 2 * h in splits(m, L)
            show(m, h, v)
