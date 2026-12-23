"""cone.py M : r stands t nodes above the gap (t - 1 highs between). m stars of sizes s_1..s_m go in, centre High or Low. For every side pattern and every way to match cut lengths to the free lengths R_1..R_m
the conditions are linear in (t, s_1..s_m). Prints the largest number of free sizes (dimension of the solutions with all s_i >= 1, t >= 1), and the richest patterns."""
import sys, itertools, sympy as sp
from scipy.optimize import linprog
import numpy as np
def vecs(pat):
    m = len(pat); hi = np.zeros(m + 2, int); D = []; R = []   # coordinates: t, s_1..s_m, constant
    hi[0] = 1
    for j, c in enumerate(pat):
        r = np.zeros(m + 2, int); r[1 + j:1 + m] = 1; R.append(r); e = np.zeros(m + 2, int)
        if c == "H": D.append(hi.copy()); hi = hi.copy(); hi[-1] += 1
        else: d = hi + r; d[-1] -= 1; D.append(d); hi = hi.copy(); hi[1 + j] += 1; hi[-1] -= 1
    return D, R
def feasible(A, m):
    A = np.array(A, float)
    r = linprog(np.zeros(m + 1), A_eq=A[:, :-1], b_eq=-A[:, -1], bounds=[(1, None)] * (m + 1), method="highs"); return r.status == 0
def interior(A, m):
    """dimension of the polyhedron {A x = b, x >= 1}: drop coordinates forced to 1"""
    A = np.array(A, float); eq = [list(x) for x in A]
    for i in range(m + 1):
        c = np.zeros(m + 1); c[i] = -1; r = linprog(c, A_eq=A[:, :-1], b_eq=-A[:, -1], bounds=[(1, None)] * (m + 1), method="highs")
        if r.status == 0 and -r.fun < 1 + 1e-6: v = [0] * (m + 2); v[i] = 1; v[-1] = -1; eq.append(v)
    return m + 1 - np.linalg.matrix_rank(np.array(eq)[:, :-1])
if __name__ == "__main__":
    for m in range(1, int(sys.argv[1]) + 1):
        best = {}
        for pat in itertools.product("HL", repeat=m):
            D, R = vecs(pat)
            for p in itertools.permutations(range(m)):
                A = [D[j] - R[p[j]] for j in range(m)]
                if any((a[:-1] == 0).all() and a[-1] != 0 for a in A) or any((a[:-1] >= 0).all() and a[:-1].sum() + a[-1] > 0 for a in A) or any((a[:-1] <= 0).all() and a[:-1].sum() + a[-1] < 0 for a in A): continue
                if m + 1 - np.linalg.matrix_rank(np.array(A)[:, :-1]) < max(best, default=0): continue
                if feasible(A, m): best.setdefault(interior(A, m), []).append(("".join(pat), p))
        k = max(best); print("m = %d inner stars: at most %d free numbers among t and the sizes; %d patterns" % (m, k, len(best[k])))
        for pat, p in best[k][:4]:
            D, R = vecs(pat); x = sp.symbols("t " + " ".join("s%d" % (i + 1) for i in range(m))); print("   ", pat, p, sp.linsolve([sum(int(a) * v for a, v in zip(D[j] - R[p[j]], x)) + int((D[j] - R[p[j]])[-1]) for j in range(m)], *x))
