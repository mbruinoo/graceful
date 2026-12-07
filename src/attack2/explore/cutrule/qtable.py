"""Q(p,t,k): gap [p,p+2k-1], u at 0; can k legs 0-a-b use exactly the lengths t+1..t+2k?  Table of solvable (p,t)."""
import sys
from dump import solve
K = int(sys.argv[1]); T = int(sys.argv[2])
for k in range(1, K+1):
    w = 2*k
    print("k=%d  rows t=0..%d, columns p=1..%d ('#' solvable)" % (k, T, T+1))
    for t in range(0, T+1):
        print("  t=%2d " % t + ''.join('#' if solve(0, p, w, set(range(t+1, t+w+1))) is not None else '.' for p in range(1, T+2)))
