import sys
from minpieces import solve, pieces
n = int(sys.argv[1]); tl = float(sys.argv[2])
for q in map(int, sys.argv[3:]):
    sig, opt = solve(n, q, tl)
    P = pieces(sig)
    print(n, q, len(P), opt, ' '.join(f"[{a},{b}]{d:+d}" for a, b, d in P), flush=True)
