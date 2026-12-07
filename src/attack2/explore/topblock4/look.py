import sys
from solve4 import solve
from famsearch import legs_to_edges
T, c, s = map(int, sys.argv[1:4])
L = solve(T, 2*T+c, splits=[2*T+s], time=60, seed=int(sys.argv[4]) if len(sys.argv)>4 else 0)
E = legs_to_edges(L)
S = 2*T+s
print("lows", T+1, S, "Y-start", 2*T+c+1)
for a, b, kd in sorted(E, key=lambda e: (max(e[0],e[1]))):
    hi, lo = max(a,b), min(a,b)
    print(f"{hi}({hi-2*T-c:+d}) {kd} {lo}({lo-T:+d}) = {hi+lo if kd=='+' else hi-lo}")
