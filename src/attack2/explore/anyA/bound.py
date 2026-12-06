# bound.py -- CRUDE first sum bound (superseded by identity.py / verify_all.py); kept as a record.
# U = total length of leaves above their hub; need U >= N_up(N_up+1)/2 where N_up = cells above every hub.
import sys
from fractions import Fraction as Fr
def ok(a, q, J, n_o):
    s = q*J - n_o; T = a*J + n_o; B = a*J + s; K = 2*a*J + n_o
    # crude maximum of (3 Hopp - X): Hopp <= n_o*((a+1)J-1), X >= 0+1+..+(n_o-1)
    best = 3*n_o*((a+1)*J-1) - n_o*(n_o-1)//2
    UmD = Fr(B*(B+1),2) - Fr(K*(K-1),4) - Fr(a*J*J,2) + Fr(T*(T-1),2) - q*a*J*J + Fr(best,2)
    U = (Fr(s*(s+1),2) + UmD)/2
    Nup = B - (a+1)*J + 1
    return U >= Fr(Nup*(Nup+1),2) if Nup > 0 else True
for J in [5, 9, 21, 101]:
    row = []
    for a in range(1, 16):
        qmin = next(q for q in range(1, 40) if any(ok(a, q, J, n) for n in range(0, q*J+1)))
        qmin0 = next(q for q in range(1, 40) if ok(a, q, J, 0))
        row.append((2*a, qmin0, qmin))
    print(J, row)
