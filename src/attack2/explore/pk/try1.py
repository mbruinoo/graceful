import sys, cpfix
for k in map(int, sys.argv[2:]):
    y = 5*k//2 - 4
    up = {h: 1 for h in range(2*k+3, 3*k+1)}; up[y] = 0; up[2*k+1] = 1; up[2*k-2] = 1
    cpfix.show(k, cpfix.run(k, float(sys.argv[1]), up=up))
