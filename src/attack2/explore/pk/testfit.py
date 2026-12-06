import sys, cpfix, typefit
from fractions import Fraction as Fr
k = int(sys.argv[1])
for opt in 'XY':
    up = {h: 1 for h in range(2*k+3, 3*k+1)}
    if opt == 'X': up[3*k//2+3] = 1; up[2*k+1] = 0
    else: up[5*k//2-1] = 0; up[2*k+1] = 2
    r = cpfix.run(k, 30, up=up)
    res = typefit.fit(k, r[1]); print(opt, res[0], len(res[1]))
r = cpfix.run(k, 30); res = typefit.fit(k, r[1]); print('free', res[0], len(res[1]))
