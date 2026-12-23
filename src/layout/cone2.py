"""cone2.py M : like cone.py, but the piece star-r-star may stand anywhere in the order. Unknowns: the k = m + 2 star sizes. Every other star is one whole piece, centre High or Low (r is high; turning the line round gives the rest).
Asks: how many sizes can be free, and can all k sizes be different?"""
import sys, itertools, numpy as np
from scipy.optimize import linprog
def system(pat, pos):
    """rows: distances centre - r, and free lengths, in coordinates s_0..s_{k-1} (0, 1 = the stars beside r), constant"""
    m = len(pat); k = m + 2; I = lambda i: np.eye(k + 1, dtype=int)[i]; one = I(k); lo, hi, used = 0 * one, 0 * one, 0 * one; C = {}; R = []; i = 2; P = list(pat[:pos]) + ["M"] + list(pat[pos:]); tot = sum(I(j) for j in range(k)) + one
    for q, c in enumerate(P):   # hi = highs used, lo = lows used
        if q: R.append(tot - used)
        if c == "M": r = hi + I(0) - one; lo = lo + 2 * one; hi = hi + I(0) + I(1) - one; used = used + I(0) + I(1) + one; continue
        # M: centre low, s_0 - 1 leaves high, r high, centre low, s_1 - 1 leaves high: highs s_0 + s_1 - 1, lows 2
        if c == "H": C[i] = ("H", hi); hi = hi + one; lo = lo + I(i) - one
        else: C[i] = ("L", lo); lo = lo + one; hi = hi + I(i) - one
        used = used + I(i); i += 1
    D = []
    for j in range(2, k):
        s, p = C[j]; before = j - 2 < pos
        D.append((r - p if before else p - r) if s == "H" else tot - one - r - p)
    return D, R
def solve(A, k):
    A = np.array(A, float); B = [(1, None)] * k; x = linprog(np.zeros(k), A_eq=A[:, :-1], b_eq=-A[:, -1], bounds=B, method="highs")
    if x.status: return None
    eq = [list(a) for a in A]; same = 0
    def width(c):
        lo = linprog(c, A_eq=A[:, :-1], b_eq=-A[:, -1], bounds=B, method="highs"); hi = linprog(-c, A_eq=A[:, :-1], b_eq=-A[:, -1], bounds=B, method="highs"); return lo.status == 0 and hi.status == 0 and abs(lo.fun + hi.fun) < 1e-6 and abs(lo.fun)
    for i in range(k):
        c = np.zeros(k); c[i] = 1; w = width(c)
        if w is not False: v = list(c) + [-w]; eq.append(v)
    for i in range(k):
        for j in range(i): 
            c = np.zeros(k); c[i], c[j] = 1, -1; w = width(c); same += w is not False and w < 1e-6
    return k - np.linalg.matrix_rank(np.array(eq)[:, :-1]), same
if __name__ == "__main__":
    for m in range(1, int(sys.argv[1]) + 1):
        k = m + 2; best = (0, 0); few = (99, None); cnt = 0
        for pos in range(m + 1):
            for pat in itertools.product("HL", repeat=m):
                D, R = system(pat, pos); G = [[D[j] - R[i] for i in range(m)] for j in range(m)]
                ok = [[not ((a[:-1] >= 0).all() and a[:-1].sum() + a[-1] > 0 or (a[:-1] <= 0).all() and a[:-1].sum() + a[-1] < 0) for a in g] for g in G]
                for p in itertools.permutations(range(m)):
                    if not all(ok[j][p[j]] for j in range(m)): continue
                    x = solve([G[j][p[j]] for j in range(m)], k)
                    if x is None: continue
                    cnt += 1; t = ("".join(pat[:pos]) + "M" + "".join(pat[pos:]), p)
                    if x[0] > best[0]: best = (x[0], t)
                    if x[1] < few[0]: few = (x[1], t)
        print("k = %d stars: %d solvable patterns; at most %d free sizes %s; fewest forced equal pairs %d %s" % (k, cnt, best[0], best[1], few[0], few[1]), flush=True)
