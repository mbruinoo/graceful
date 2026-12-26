#!/usr/bin/env python3
"""The sums of the room lemma (notes/proofs/lobster_middle_low_B_26dec.md, section 6), added up in whole numbers.
Unknowns: p q; N0=(m,n) O=(p-r,q-n) R0=(r,s) y=(u,v) y'=(U,V) as (side 0, side 1); e, f = overshoots; C = distance.
Every inequality is a function that must be >= 0; a sum is evaluated at 0 and at the unit points, so nothing is parsed."""
import random
X = 'p q m n r s u V e f C'.split()
def run(d, i, j):                      # nodes of the pieces i..j-1 of y' N0 O R0 y
    U = d['f'] + d['r'] - d['m']; v = d['e'] + d['n'] - d['s']
    P = [(U, d['V']), (d['m'], d['n']), (d['p'] - d['r'], d['q'] - d['n']), (d['r'], d['s']), (d['u'], v)]
    return sum(x[0] for x in P[i:j]), sum(x[1] for x in P[i:j])
def F(i, j, side): return lambda d: 2 * run(d, i, j)[1 - side] + 1 - run(d, i, j)[side]                                  # F3
def G(i, j, side, e): return lambda d: 2 * run(d, i, j)[1 - side] + 5 - run(d, i, j)[side] - d[e]                        # F3 with the block 0 2 .. 0 2
def nn(i, j, side): return lambda d: run(d, i, j)[side]
yp, N0, O, R0, y, end = range(6); a, b = 0, 1
H = lambda d: d['p'] + d['q'] + 2 - d['e'] - d['f'] - d['r'] - d['u'] - d['n'] - d['V']
p_, q_ = (lambda d: d['p'] - d['C']), (lambda d: d['q'] - d['C'])
A_ = lambda d: d['f'] + d['r'] + d['u'] - 1 - d['C']; B_ = lambda d: d['e'] + d['n'] + d['V'] - 1 - d['C']
def cap(e, k): return lambda d: k - d[e]
A = lambda d: run(d, y, end)[1] + 1 - d['p']; B = lambda d: d['u'] + 2 - run(d, O, y)[1]; D = lambda d: d['u'] + 2 - run(d, yp, O)[1]
A1 = lambda d: run(d, yp, N0)[0] + 1 - d['q']; B1 = lambda d: d['V'] + 2 - run(d, N0, R0)[0]; D1 = lambda d: d['V'] + 2 - run(d, R0, end)[0]
SUMS = {  # case: bound, [(multiplier, inequality), ..]
 "A A'": (6, [(1, nn(N0, O, a)), (1, F(R0, y, a)), (2, H), (2, A_), (1, G(yp, N0, a, 'f')), (2, A), (2, A1)]),
 "A B'": (22, [(1, F(N0, O, b)), (1, F(R0, y, a)), (1, nn(y, end, a)), (1, H), (1, p_), (1, cap('e', 7)), (1, G(yp, R0, b, 'f')), (2, A), (2, B1)]),
 "A D'": (22, [(1, nn(O, R0, a)), (1, F(R0, y, a)), (2, p_), (1, cap('e', 7)), (2, cap('f', 7)), (2, G(yp, O, b, 'f')), (1, G(y, end, b, 'e')), (3, A), (2, D1)]),
 "B B'": (21, [(2, F(yp, O, b)), (2, F(N0, O, b)), (1, F(N0, R0, b)), (1, F(O, end, a)), (3, F(R0, y, a)), (1, F(R0, end, a)), (4, H), (1, p_), (1, q_), (6, B), (6, B1)]),
 "B D'": (68 / 3, [(1, F(O, y, a)), (2, F(R0, y, a)), (1, nn(R0, end, b)), (1, H), (3, q_), (3, cap('f', 7)), (4, G(yp, O, b, 'f')), (6, B), (5, D1)]),
 "D D'": (22, [(1, A_), (1, B_), (2, cap('e', 7)), (2, cap('f', 7)), (1, G(yp, O, b, 'f')), (1, G(R0, end, a, 'e')), (2, D), (2, D1)])}
bad = 0
for name, (bound, L) in SUMS.items():
    S = lambda d: sum(k * g(d) for k, g in L)
    z = dict.fromkeys(X, 0); c = S(z); co = {x: S(dict(z, **{x: 1})) - c for x in X}; rest = {x: k for x, k in co.items() if k and x != 'C'}
    d = {x: random.randint(-99, 99) for x in X}; assert S(d) == c + sum(co[x] * d[x] for x in X)      # the inequalities are linear
    ok = not rest and co['C'] < 0 and abs(c / -co['C'] - bound) < 1e-9 and bound < 23 and all(k > 0 for k, _ in L); bad += not ok
    print(f"{name}: 0 <= {c} - {-co['C']} C, so C <= {c / -co['C']:.2f}", '' if ok else ('WRONG', rest))
print('ALL SUMS RIGHT: C <= 22' if not bad else 'NOT RIGHT'); raise SystemExit(bad)
