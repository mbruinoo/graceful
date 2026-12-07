"""Zigzag-only blocks (every leg v < u): do they exist exactly when 3 | k(2m+2k+1)?"""
import sys
from solve4 import solve
from core import check
M, extra = int(sys.argv[1]), int(sys.argv[2]); TL = float(sys.argv[3]) if len(sys.argv) > 3 else 60
for m in range(0, M+1):
    row = []
    for k in range(2*m+1, 2*m+1+extra):
        cond = k*(2*m+2*k+1) % 3 == 0
        r = solve(m, k, zig=True, time=TL)
        st = 'Y' if isinstance(r, list) else ('?' if r == 'unknown' else 'n')
        if isinstance(r, list): assert check(m, r) and all(v < u for u, v in r)
        row.append(f"{k}:{st}{'' if cond else '*'}")
        if st == 'Y' and not cond: print("CONTRADICTION", m, k)
    print("m =", m, " ".join(row), flush=True)
