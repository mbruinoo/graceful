#!/usr/bin/env python3
"""Zigzag blocks with prescribed bands: B = [m+1, m+k], A = [m+2k+1-t, m+3k-t] (t = k-2m-1)."""
import sys
sys.dont_write_bytecode = True
from du import run
m, k = int(sys.argv[1]), int(sys.argv[2]); t = k - 2*m - 1
def more(M, x, L2, L3, s2, s3):
    for i in range(k):
        M.Add(x[i][1] <= m + k); M.Add(x[i][0] >= m + 2*k + 1 - t); M.Add(x[i][0] <= m + 3*k - t)
st, legs = run(m, k, False, float(sys.argv[3]) if len(sys.argv) > 3 else 60, 8, more)
print(m, k, st)
if legs:
    for x1, x2, x3 in sorted(legs, key=lambda l: l[1]): print(f"b={x2:4d} c={x3:4d} a={x1:4d}  L3={x3-x2:4d} L2={x1-x2:4d}")
