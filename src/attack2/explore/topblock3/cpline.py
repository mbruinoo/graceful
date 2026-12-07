import sys
from sumperm import solve, pieces
from corecp import target
# usage: cpline.py "<expr for t in terms of h>" h0 h1
for h in range(int(sys.argv[2]), int(sys.argv[3])+1):
    t = eval(sys.argv[1], {"h": h})
    if t < 1 or t > h+1: continue
    n, T = target(h, t); sig = solve(n, T, 20)
    print(f"h={h} t={t} n={n}", None if sig is None else f"np={len(pieces(sig))} " + " ".join(f"[{a},{b}]{c:+d}" for a, b, c in pieces(sig)), flush=True)
