import sys, cpfix
opt = sys.argv[2]
for k in map(int, sys.argv[3:]):
    up = {h: 1 for h in range(2*k+3, 3*k+1)}
    if opt == 'X': up[3*k//2+3] = 1; up[2*k+1] = 0
    else: up[5*k//2-1] = 0; up[2*k+1] = 2
    cpfix.show(k, cpfix.run(k, float(sys.argv[1]), up=up))
