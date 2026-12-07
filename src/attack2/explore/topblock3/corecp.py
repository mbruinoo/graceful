"""Core problem CP(h,t): n = 2h+1-t, c = n+1; permutation sigma of [1,n] with
{i+sigma(i)} = [c-h, c+h] minus H_t = {c-t+1, c-t+3, ..., c+t-1}.  (h = m.)"""
import sys
from sumperm import solve, pieces
def target(h, t):
    n = 2*h + 1 - t; c = n + 1
    return n, set(range(c-h, c+h+1)) - set(range(c-t+1, c+t, 2))
if __name__ == "__main__":
    for h in range(int(sys.argv[1]), int(sys.argv[2])+1):
        for t in range(1, h+2):
            n, S = target(h, t)
            sig = solve(n, S, 20)
            print(f"h={h} t={t} n={n}", None if sig is None else f"np={len(pieces(sig))} " + " ".join(f"[{a},{b}]{c:+d}" for a, b, c in pieces(sig)), flush=True)
