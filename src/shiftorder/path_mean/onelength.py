"""One length at a time, and the average, along every tree shift.
python3 onelength.py <avoid binary> top
For each n: pairs (T, T') joined by a shift (T' has more on one end); for each d the number of pairs where the chance
of missing length d goes UP along the shift (the unwanted direction), and the same for the sum over d
(the average number of different lengths is n-1 minus that sum)."""
import sys, subprocess, os
from math import factorial
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from trees import *
from check12 import shifts
top = int(sys.argv[2]); T = all_trees(top)
for n in range(4, top + 1):
    out = subprocess.run([sys.argv[1]], input="".join(line(s) + "\n" for s in T[n]), capture_output=True, text=True, check=True).stdout
    A = {s: list(map(int, l.split())) for s, l in zip(T[n], out.splitlines())}
    P = path(n); pairs = set()
    for s in T[n]:
        for x, y, h in shifts(tree(s)):
            t = canon(h)
            if t != s: pairs.add((s, t))
    bad = [sum(A[t][d] > A[s][d] for s, t in pairs) for d in range(n - 1)]
    eq = [sum(A[t][d] == A[s][d] for s, t in pairs) for d in range(n - 1)]
    up = [(s, t) for s, t in pairs if sum(A[t]) >= sum(A[s])]
    notmax = [sum(A[s][d] > A[P][d] for s in T[n]) for d in range(n - 1)]
    lowbad = sum(sum(A[s]) >= sum(A[P]) for s in T[n] if s != P)
    f = factorial(n); m = sorted(n - 1 - sum(A[s]) / f for s in T[n])
    print(f"n={n} trees {len(T[n])} shift pairs {len(pairs)} | wrong way, d=1..: {bad} | equal {eq} | average not up: {len(up)} {up[:2]} | trees beating path at d: {notmax}, in the average {lowbad} | avg path {n-1-sum(A[P])/f:.4f} next {m[1]:.4f} star {m[-1]:.4f}", flush=True)
