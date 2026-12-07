#!/usr/bin/env python3
"""Mirror ladders.  U=[1,7h], R=7h+1, B=[m+1,m+2h].  x_s, y_s=x_s+s; Z = R-X; A = R-A;
X,Y,Z,A partition U; 2x_s+s < R.  Then sigma pairs s,t with y_s+y_t=R and z_s = R - x_{sigma(s)}.
Uppers (a,b,c) with b,c in X, lengths |a-b|>|b-c| tiling B."""
import sys
sys.dont_write_bytecode = True
from ortools.sat.python import cp_model

def build(m, h, orient=None, fix=None):
    U = 7*h; R = U+1; n = 2*h; Bl = list(range(m+1, m+n+1))
    M = cp_model.CpModel()
    x = [M.NewIntVar(1, U, f"x{j}") for j in range(n)]
    y = [x[j] + Bl[j] for j in range(n)]
    z = [R - x[j] for j in range(n)]
    for j in range(n): M.Add(2*x[j] + Bl[j] < R)
    hh = (h-1)//2
    al = [M.NewIntVar(1, U, "") for i in range(hh)]
    A = al + [R - v for v in al] + [M.NewConstant(R//2)]
    M.AddAllDifferent(x + y + z + A)
    # uppers: leg i uses a = A[i], b,c in X
    bi = [M.NewIntVar(0, n-1, "") for i in range(h)]; ci = [M.NewIntVar(0, n-1, "") for i in range(h)]
    M.AddAllDifferent(bi + ci)
    b = [M.NewIntVar(1, U, "") for i in range(h)]; c = [M.NewIntVar(1, U, "") for i in range(h)]
    for i in range(h):
        M.AddElement(bi[i], x, b[i]); M.AddElement(ci[i], x, c[i])
    d1 = [M.NewIntVar(m+1, m+n, "") for i in range(h)]; d2 = [M.NewIntVar(m+1, m+n, "") for i in range(h)]
    for i in range(h):
        M.AddAbsEquality(d1[i], A[i] - b[i]); M.AddAbsEquality(d2[i], b[i] - c[i]); M.Add(d1[i] > d2[i])
    M.AddAllDifferent(d1 + d2)
    if fix: fix(M, x, A, b, c)
    return M, (x, A, b, c)

def to_legs(m, h, x, A, b, c):
    n = 2*h; R = 7*h+1; T = m+2*h
    Bl = list(range(m+1, m+n+1)); y = [x[j]+Bl[j] for j in range(n)]
    pos = {v: j for j, v in enumerate(y)}
    p = [None]*n
    for j in range(n):
        t = pos[R - y[j]]          # sigma(s_j) = s_t ; p_{s_t} = y_j
        p[t] = y[j]
    L = [(T + p[j] + Bl[j], Bl[j], T + x[j] + Bl[j]) for j in range(n)]
    L += [(T + A[i], T + b[i], T + c[i]) for i in range(h)]
    return L

def solve(m, h, tl=60, fix=None, workers=4):
    M, V = build(m, h, fix=fix)
    S = cp_model.CpSolver(); S.parameters.max_time_in_seconds = tl; S.parameters.num_workers = workers
    r = S.Solve(M)
    if r in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        return S.StatusName(r), [[S.Value(v) for v in vs] for vs in V]
    return S.StatusName(r), None

if __name__ == "__main__":
    sys.path.insert(0, "../top3c")
    from check import is_block, splits
    tl = float(sys.argv[1]); dh = int(sys.argv[2])
    for m in map(int, sys.argv[3:]):
        h = m + dh
        st, v = solve(m, h, tl)
        print(m, h, st, flush=True)
        if v:
            L = to_legs(m, h, *v); assert is_block(m, 3*h, L) and m+2*h in splits(m, L), L
            x, A, b, c = v
            print("  x by s:", [(m+1+j, x[j]) for j in range(2*h)])
            print("  A:", A, " uppers (a,b,c):", list(zip(A, b, c)))
