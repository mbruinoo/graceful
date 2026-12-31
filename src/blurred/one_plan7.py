"""Core spread evenly over 0..n-1 (not at the ends), uneven leaf counts.  python3 one_plan7.py > one_plan7.out"""
import random
from one_plan import *
from one_plan4 import split_graceful
def go(name, par, g, p, c):
    N = len(par); n = N+sum(c); side = [x >= p for x in g]
    ends = [x if x < p else x+n-N for x in g]; spread = [x*(n-1)//(N-1) for x in g]
    a = plan(par, c, side, 0, lab=ends)[3]; b = plan(par, c, side, 0, lab=spread)[3]
    print(f"{name:44s} n={n:4d}: missing, core at ends {a:7.2f} | core spread {b:7.2f}", flush=True)
for s in (1, 2, 4):
    rng = random.Random(s); par = [None]+[rng.randrange(v) for v in range(1, 14)]
    g, p = split_graceful(par, rng)
    for kind in ("equal", "random", "skew"):
        w = [1 if kind == "equal" else rng.random() if kind == "random" else rng.paretovariate(1.0) for _ in par]
        go(f"random core 14 seed {s}, {kind} leaves", par, g, p, [int(420*x/sum(w)) for x in w])
N = 40; par = [None]+list(range(N-1)); g = [N-1-v//2 if v % 2 else v//2 for v in range(N)]; p = (N+1)//2
for big in (0, 20, 10):
    c = [5]*N; c[big] += 300
    go(f"path core 40, one node with 300 more (g={g[big]})", par, g, p, c)
