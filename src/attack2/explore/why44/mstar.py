"""Stability bound for the spiral classification of (L,2,1).
Every spiral deal solves one of the 324 linear systems of spiral21.cpp with a bounded
defect vector, so (a,b,c) = P m + Q for one of finitely many (P,Q).  Whether such a
candidate is a deal depends only on the signs of finitely many affine forms in m
(hole vs hole, hole vs m/2, hole vs m - other hole, lengths vs lengths), each shifted by
a constant of size <= 8.  Beyond m* = max |shift + dQ| / |dP| (over forms with dP != 0)
all these signs are constant, so the deal status depends only on m mod (denominator).
Prints m* and the largest denominator."""
from fractions import Fraction as F
from itertools import product, permutations
import math

perms = list(permutations(range(3)))
mstar = F(0); maxden = 1; worst = None
for sides in product(range(3), repeat=3):
    for perm in perms:
        for eps in (-1, 1):
            lenrow = [(1, 0, 0), (0, 1, 0), (0, -eps, eps)]
            A = []; beta = []
            for i in range(3):
                row = [0, 0, 0]
                if sides[i] == 0:
                    row[i] = -2; row = [row[k] - lenrow[perm[i]][k] for k in range(3)]; beta.append(-1)
                elif sides[i] == 1:
                    row[i] = 2; row = [row[k] - lenrow[perm[i]][k] for k in range(3)]; beta.append(1)
                else:
                    row[i] = 2; beta.append(1)
                A.append(row)
            # inverse
            M = [[F(x) for x in r] for r in A]
            det = (M[0][0]*(M[1][1]*M[2][2]-M[1][2]*M[2][1]) - M[0][1]*(M[1][0]*M[2][2]-M[1][2]*M[2][0])
                   + M[0][2]*(M[1][0]*M[2][1]-M[1][1]*M[2][0]))
            assert det != 0
            inv = [[None]*3 for _ in range(3)]
            for r in range(3):
                for c in range(3):
                    r1, r2, c1, c2 = (c+1) % 3, (c+2) % 3, (r+1) % 3, (r+2) % 3
                    inv[r][c] = (M[r1][c1]*M[r2][c2] - M[r1][c2]*M[r2][c1]) / det
            P = [sum(inv[k][i]*beta[i] for i in range(3)) for k in range(3)]
            maxden = max(maxden, abs(int(det)))
            # |Q| bound: defects |delta| <= 3 (L/H), |kappa| <= 18 (C)
            dmax = [18 if s == 2 else 3 for s in sides]
            Qb = [sum(abs(inv[k][i])*dmax[i] for i in range(3)) for k in range(3)]
            # forms: list of (slope, |const| bound)
            forms = []
            for i in range(3):
                for j in range(3):
                    if i < j: forms.append((P[i]-P[j], Qb[i]+Qb[j]))
                    forms.append((P[i]+P[j]-1, Qb[i]+Qb[j]+8))   # hole i vs m - hole j (facing label)
                forms.append((P[i]-F(1, 2), Qb[i]+8))              # hole vs middle
                forms.append((P[i], Qb[i])); forms.append((P[i]-1, Qb[i]))  # range
            e = [P[2]-P[1], P[1], P[0]]
            forms += [(P[0]-(P[2]-P[1]), Qb[0]+Qb[1]+Qb[2]), (P[0]+(P[2]-P[1]), Qb[0]+Qb[1]+Qb[2]),
                      (P[1]-abs(P[2]-P[1]), 2*Qb[1]+Qb[2]), (P[0]-P[1], Qb[0]+Qb[1])]
            for s, c in forms:
                if s != 0 and c / abs(s) > mstar:
                    mstar = c / abs(s); worst = (sides, perm, eps, s, c)
print("m* <=", math.ceil(mstar), " largest |det| =", maxden, " worst:", worst)
