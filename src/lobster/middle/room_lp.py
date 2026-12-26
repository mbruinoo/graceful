"""The room lemma as linear programs.  Lengths are pairs (nodes on side 0, nodes on side 1); every piece has slope between 1/2 and 2.
Reading 1 (window with p nodes on side 0, light, near the right end): suffix S = M y has q nodes on side 1; M = (p, q-v), y = (u, v), N = rest.
Reading 2 (the word backwards: window with q nodes on side 1, near the left end): prefix P = y' M' has p nodes on side 0; y' = (u', v'), M' = (p-u', q).
Reading 1 lacks room if  A: v >= p,  or  B: u >= q-v,  or  D: u >= b(N).   Reading 2 lacks room if  A': u' >= q,  B': v' >= p-u',  D': v' >= a(N').
Also p+q >= n/2, and p, q, a-p, b-q >= 1 (scaled).  For each pair of failures: least t such that all conditions hold up to an error t.  t > 0 = contradiction, and errors up to t*C are harmless."""
from scipy.optimize import linprog
import itertools
V = ["p", "q", "u", "v", "u2", "v2", "A", "B", "t"]; ix = {v: i for i, v in enumerate(V)}
def row(**k): r = [0.0] * len(V); [r.__setitem__(ix[a], b) for a, b in k.items()]; return r
def lin(*parts):  # sum of coefficient dicts
    d = {}
    for c, e in parts:
        for k, x in e.items(): d[k] = d.get(k, 0) + c * x
    return d
v = lambda n: {n: 1}
def base(order):
    ge = []  # expressions that must be >= -t, with constants
    def piece(a, b): ge.extend([(lin((2, a), (-1, b)), 0), (lin((2, b), (-1, a)), 0), (a, 0), (b, 0)])
    p, q, u, w, u2, w2, A, B = map(v, V[:8])
    M, y, N = (p, lin((1, q), (-1, w))), (u, w), (lin((1, A), (-1, p), (-1, u)), lin((1, B), (-1, q)))
    M2, y2, N2 = (lin((1, p), (-1, u2)), q), (u2, w2), (lin((1, A), (-1, p)), lin((1, B), (-1, q), (-1, w2)))
    for x in (M, y, N, M2, y2, N2): piece(*x)
    piece(lin((1, p), (1, u)), q); piece(p, lin((1, q), (1, w2)))
    # overlap O of P and S (P and S together cover the word since |P|+|S| >= n when p+q >= n/2):  N = y' N0,  M' = N0 O,  M = O T,  rest after P = T y
    N0 = (lin((1, N[0]), (-1, u2)), lin((1, N[1]), (-1, w2))); O = (lin((1, M2[0]), (-1, N0[0])), lin((1, M2[1]), (-1, N0[1]))); T = (lin((1, M[0]), (-1, O[0])), lin((1, M[1]), (-1, O[1])))
    for x in (N0, O, T): piece(*x)
    ge.append((lin((2, p), (2, q), (-1, A), (-1, B)), 0))
    F1 = {"A": lin((1, w), (-1, p)), "B": lin((1, u), (1, w), (-1, q)), "D": lin((1, u), (-1, N[1]))}
    F2 = {"A'": lin((1, u2), (-1, q)), "B'": lin((1, w2), (1, u2), (-1, p)), "D'": lin((1, w2), (-1, N2[0]))}
    return ge, F1, F2
ge, F1, F2 = base(0); worst = 9
for f, g in itertools.product(F1, F2):
    G = ge + [(F1[f], 0), (F2[g], 0)]; Au, bu = [], []
    for e, c in G: r = row(**{k: -x for k, x in e.items()}); r[ix["t"]] -= 1; Au.append(r); bu.append(c)
    for e in (v("p"), v("q"), lin((1, v("A")), (-1, v("p"))), lin((1, v("B")), (-1, v("q")))): Au.append(row(**{k: -x for k, x in e.items()})); bu.append(-1)
    s = linprog(row(t=1), A_ub=Au, b_ub=bu, bounds=[(None, None)] * 8 + [(0, None)]); worst = min(worst, s.fun); print(f, g, "least error t = %.4f" % s.fun)
print("worst", worst)
