#!/usr/bin/env python3
"""Joint piecewise-affine ansatz for perfect ladders over several m at once.
Shifted coordinates as in ladder.py (U = [1, 7h], valleys m+j, j = 1..2h, T = m+2h).
Each of the sequences p_j, q_j (j = 1..2h) and a_i, b_i, c_i (i = 1..h) is cut into K contiguous pieces;
piece r ends at B_r(m) = e0_r + e1_r*m (+ e2_r*h folded in since h = m + d), and on it
value = al_r * index + be0_r + be1_r * m.  All of al, be, e are unknown integers SHARED by every m.
Usage: joint.py d time Kp Kq Ku m1 m2 ...   (h = m + d)"""
import sys, json
sys.dont_write_bytecode = True
from ortools.sat.python import cp_model
from check import is_block, splits
from ladder import legs_of


def piecewise(M, seqs_by_m, n_by_m, K, ms, name, slopes=(-3, 3)):
    """seqs_by_m[m] = list of IntVars indexed 1..n; tie them to a shared K-piece affine ansatz."""
    al = [M.NewIntVar(slopes[0], slopes[1], f"{name}al{r}") for r in range(K)]
    b0 = [M.NewIntVar(-200, 200, f"{name}b0{r}") for r in range(K)]
    b1 = [M.NewIntVar(-12, 12, f"{name}b1{r}") for r in range(K)]
    e0 = [M.NewIntVar(-30, 30, f"{name}e0{r}") for r in range(K - 1)]
    e1 = [M.NewIntVar(0, 3, f"{name}e1{r}") for r in range(K - 1)]
    for m in ms:
        n = n_by_m[m]; seq = seqs_by_m[m]
        Bs = []
        for r in range(K - 1):
            B = M.NewIntVar(0, n, ""); M.Add(B == e0[r] + e1[r] * m); Bs.append(B)
        for r in range(K - 2): M.Add(Bs[r] <= Bs[r + 1])
        for j in range(1, n + 1):
            le = []
            for r in range(K - 1):
                z = M.NewBoolVar(""); M.Add(j <= Bs[r]).OnlyEnforceIf(z); M.Add(j > Bs[r]).OnlyEnforceIf(z.Not())
                le.append(z)
            for r in range(K):
                cond = []
                if r < K - 1: cond.append(le[r])
                if r > 0: cond.append(le[r - 1].Not())
                M.Add(seq[j - 1] == al[r] * j + b0[r] + b1[r] * m).OnlyEnforceIf(cond)
    return (al, b0, b1, e0, e1)


def ladder_vars(M, m, h):
    U = 7 * h
    p = [M.NewIntVar(1, U, "") for j in range(2 * h)]
    q = [M.NewIntVar(1, U, "") for j in range(2 * h)]
    a = [M.NewIntVar(1, U, "") for i in range(h)]
    b = [M.NewIntVar(1, U, "") for i in range(h)]
    c = [M.NewIntVar(1, U, "") for i in range(h)]
    f = [p[j] + m + j + 1 for j in range(2 * h)]
    g = [q[j] + m + j + 1 for j in range(2 * h)]
    for j in range(2 * h):
        M.Add(p[j] > q[j]); M.Add(f[j] <= U)
    M.AddAllDifferent(f + g + a + b + c)
    M.AddAllDifferent(f + a + p + q)
    d1 = [M.NewIntVar(m + 1, m + 2 * h, "") for i in range(h)]
    d2 = [M.NewIntVar(m + 1, m + 2 * h, "") for i in range(h)]
    for i in range(h):
        M.AddAbsEquality(d1[i], a[i] - b[i]); M.AddAbsEquality(d2[i], b[i] - c[i])
        M.Add(d1[i] > d2[i])
    M.AddAllDifferent(d1 + d2)
    return p, q, a, b, c


def run(d, tl, Kp, Kq, Ku, ms, workers=4):
    M = cp_model.CpModel()
    V = {m: ladder_vars(M, m, m + d) for m in ms}
    n2 = {m: 2 * (m + d) for m in ms}; n1 = {m: m + d for m in ms}
    pars = {}
    pars["p"] = piecewise(M, {m: V[m][0] for m in ms}, n2, Kp, ms, "p")
    pars["q"] = piecewise(M, {m: V[m][1] for m in ms}, n2, Kq, ms, "q")
    for t, nm in ((2, "a"), (3, "b"), (4, "c")):
        pars[nm] = piecewise(M, {m: V[m][t] for m in ms}, n1, Ku, ms, nm)
    S = cp_model.CpSolver(); S.parameters.max_time_in_seconds = tl; S.parameters.num_workers = workers
    r = S.Solve(M)
    if r not in (cp_model.OPTIMAL, cp_model.FEASIBLE): return S.StatusName(r), None
    out = {k: [[S.Value(x) for x in grp] for grp in v] for k, v in pars.items()}
    for m in ms:
        h = m + d
        vals = [[S.Value(x) for x in seq] for seq in V[m]]
        legs = legs_of(m, h, *vals)
        assert is_block(m, 3 * h, legs) and m + 2 * h in splits(m, legs)
    return "SAT", out


if __name__ == "__main__":
    d = int(sys.argv[1]); tl = float(sys.argv[2]); Kp, Kq, Ku = map(int, sys.argv[3:6])
    ms = list(map(int, sys.argv[6:]))
    st, out = run(d, tl, Kp, Kq, Ku, ms)
    print(st, ms)
    if out: print(json.dumps(out))
