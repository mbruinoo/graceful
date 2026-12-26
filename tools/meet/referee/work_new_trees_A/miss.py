"""Theorem 4, exceptional words: is a place the count mod 2 forbids really impossible? Complete search (one try, no limit reached = none exists)."""
import sys
from own import *
for s, qs in ((sys.argv[1], None),):
    w = list(map(int, s)); n, par, sp = tree(w); c = colours(par); x = sp[-1]; G = c.count(c[x])
    R = solve([(par, {x: q}) for q in range(G)], 1 << 33, 1)
    print(s, n, "nodes; places of x that occur:", [q for q, r in enumerate(R) if not isinstance(r, str)], "none exists:", [q for q, r in enumerate(R) if r == "FAIL"])
