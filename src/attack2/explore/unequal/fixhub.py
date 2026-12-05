import sys
from bsat import solve
from show import show
Ms = list(map(int, sys.argv[1].split(','))); hubs = list(map(int, sys.argv[2].split(',')))
def ex(md, x, h, lf, a, b, m):
    for i in range(len(hubs)): md.Add(h[i] == hubs[i])
r = solve(Ms, float(sys.argv[3]), extra=ex)
print(Ms, hubs); show(r) if r and r != "UNKNOWN" else print(r)
