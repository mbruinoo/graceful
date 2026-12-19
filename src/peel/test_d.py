"""Test whether a fixed d (formula) is peelable for a grid: python3 test_d.py L amax bmax d"""
import sys
from peelt import solve, check_peel
L, am, bm, d = map(int, sys.argv[1:5]); K = int(sys.argv[5]) if len(sys.argv) > 5 else None; bad = []
for b in range(1, bm+1):
    for a in range(1, min(b, am)+1):
        r, n, E = solve(a, b, L, K, d, 60)
        if r is None or r == "timeout": bad.append((a, b, "unsat" if r is None else "timeout"))
        else: assert check_peel(r, n, E)
print("L", L, "d", d, "a<=b<=", bm, "k", K, "failures:", bad, flush=True)
