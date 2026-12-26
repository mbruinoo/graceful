"""The room lemma (MIDDLE.md section 5) as nine linear programs with exact error terms.
A length is a pair (nodes on side 0, nodes on side 1).  F3: every run of neighbouring letters (a,b) has b <= 2a+1 and a <= 2b+1.
Reading 1:  w = x N M y,   a(M) = p, b(M y) = q + e1, 0 <= e1 <= 50, x the first letter.
Reading 2 (the word backwards):  w = y' M' N' z,   b(M') = q, a(y' M') = p + e2, 0 <= e2 <= 50, z the last letter.
Everything before M is y' N0,  M' = N0 O,  M = O R0.
No room in reading 1:  A  b(y)+b(x) >= p     B  a(y)+a(x) >= b(M)     D  a(y)+a(x) >= b(N)      reading 2: the same with the sides exchanged.
2(p+q) >= a+b-4, and p, q, a-1-p, b-1-q >= C.  Printed: the largest C for which both readings can lack room (over the reals)."""
from scipy.optimize import linprog
import itertools
N = ["p", "q", "u", "v", "u2", "v2", "a", "b", "e1", "e2", "x0", "x1", "z0", "z1", "C"]
def lin(*parts):
    d = {}
    for c, e in parts:
        for k, x in e.items(): d[k] = d.get(k, 0) + c * x
    return d
def sub(s, t): return tuple(lin((1, i), (-1, j)) for i, j in zip(s, t))
def add(s, t): return tuple(lin((1, i), (1, j)) for i, j in zip(s, t))
p, q, u, v, u2, v2, a, b, e1, e2, x0, x1, z0, z1, C = ({n: 1} for n in N)
W, x, z, y, y2 = (a, b), (x0, x1), (z0, z1), (u, v), (u2, v2)
M, M2 = (p, lin((1, q), (1, e1), (-1, v))), (lin((1, p), (1, e2), (-1, u2)), q)
P, Q = add(y2, M2), add(M, y)
R1, R2 = sub(sub(W, Q), x), sub(sub(W, P), z)  # N and N'
N0 = sub(add(x, R1), y2); O = sub(M2, N0); R0 = sub(M, O)
ge = [(lin((2, p), (2, q), (-1, a), (-1, b)), 4)]  # pairs (e, c): e + c >= 0
for s, t in (M, y, R1, M2, y2, R2, P, Q, N0, O, R0): ge += [(lin((2, s), (-1, t)), 1), (lin((2, t), (-1, s)), 1), (s, 0), (t, 0)]
for d, c in ((p, 0), (q, 0), (sub(W, (p, q))[0], -1), (sub(W, (p, q))[1], -1)): ge.append((lin((1, d), (-1, C)), c))
F1 = {"A": sub((lin((1, v), (1, x1)),), (p,))[0], "B": sub((lin((1, u), (1, x0)),), (M[1],))[0], "D": sub((lin((1, u), (1, x0)),), (R1[1],))[0]}
F2 = {"A'": sub((lin((1, u2), (1, z0)),), (q,))[0], "B'": sub((lin((1, v2), (1, z1)),), (M2[0],))[0], "D'": sub((lin((1, v2), (1, z1)),), (R2[0],))[0]}
worst = 0
for f, g in itertools.product(F1, F2):
    G = ge + [(F1[f], 0), (F2[g], 0)]
    s = linprog([-(n == "C") for n in N], A_ub=[[-e.get(n, 0) for n in N] for e, c in G], b_ub=[c for e, c in G], bounds=[(0, None)] * 8 + [(0, 50)] * 2 + [(0, 2)] * 4 + [(0, None)])
    assert s.status == 0; worst = max(worst, -s.fun); print(f, g, "both without room only if C <= %.1f" % -s.fun)
print("worst: C <= %.1f" % worst)
