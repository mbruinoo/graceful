"""Exact checks of the algebra: polynomial identities verified on grids large
enough to determine them (degree <= 2 in each of J,a,q,n; linear in X,H)."""
import sys; sys.path.insert(0, '.')
from qcore import *
from fractions import Fraction as F
R = range(0, 5); RJ = range(1, 6)
# 1. derived 4Dn (four sums) == report formula, both parities, with opposite leaves
for A_par in (0, 1):
    for a in R:
        A = 2 * a + A_par
        for J in RJ:
            for q in R:
                for n in R:
                    for X in (0, 1):
                        for H in (0, 1):
                            assert derived_4Dn(J, A, q, n, X, H) == report_formula_4Dn(J, A, n, X, H), (A, J, q, n)
print("1. 4Dn formula derived == report formula (both parities): identity holds")
# 2. hole-bound closed forms, all leaves same side
for a in R:
    for J in RJ:
        # even A = 2a
        A = 2 * a; W = (a + 1) * J - 1; mh = (a - 1) * J + 1
        Pb = F(a * (a + 1) * J * J, 2)
        holesum = S(1, W) - Pb
        assert holesum == F((a + 1) * J * (J - 1), 2)
        gap = F(A * J * (J - 1), 8) - ((J - 1) * mh - holesum)       # Dn - lower bound
        assert 8 * gap == ((12 - A) * J - 8) * (J - 1), (A, J, gap)
        # odd A = 2a+1
        A = 2 * a + 1; W = (a + 2) * J - 2; mh = a * J; Sh = J * ((a + 1) * J - 1)
        Ptop_tot = F(A * J * (A * J - 1), 4) + F(Sh, 2) - F(a * J * (a * J + 1), 2)
        holesum = S(0, W) - Ptop_tot
        assert 4 * holesum == ((2 * a + 5) * J - 4) * (J - 1)
        gap = F(A * J * (J - 1), 8) - ((J - 1) * mh - holesum)
        assert 8 * gap == ((12 - A) * J - 8) * (J - 1), (A, J, gap)
print("2. hole bound: Dn - LB = ((12-A)J-8)(J-1)/8, both parities")
# 3. (c): even A, n opposite leaves, s >= J-1, X+H >= n*minhub
for a in R:
    for J in RJ:
        for n in R:
            A = 2 * a; T = a * J + n; K = A * J + n; W = (a + 1) * J - 1; mh = (a - 1) * J + 1
            Sh = a * J * J
            stuff = (a * J * (J - 1) + 2 * a * J * n - F(n * (n - 1), 2) - 2 * S(0, K - 1) - 2 * Sh
                     + 4 * S(0, T - 1) + 4 * S(1, W) - 4 * (J - 1) * mh)
            val = stuff - n * mh - F(n * (n - 1), 2)   # X+H >= n*mh + n(n-1)/2 (distinct co-lengths)
            rep = ((6 - a) * J - 4) * (J - 1) + n * ((a + 1) * J - 1)
            assert val == rep, (a, J, n)
print("3. (c) closed form equals the bound obtained with X+H >= n*minhub + n(n-1)/2 (not n*minhub alone)")
