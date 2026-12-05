# leaf pairing (i) for J = 2k (k even) with H = [k, 3k] minus {2k}
import sys
from csk import solve
for J in map(int, sys.argv[2:]):
    k = J//2; H = set(range(k, 3*k+1)) - {2*k}
    P, obj = solve(J, H, float(sys.argv[1]))
    print(J, obj, P if P is None else " ".join(f"{h}-{c}({abs(h-c)})" for h, c in P), flush=True)
