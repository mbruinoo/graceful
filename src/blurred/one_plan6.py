"""(a) A flawed core: does the flaw grow?  (b) Must the core sit at the ends?  python3 one_plan6.py > one_plan6.out"""
import random
from one_plan import *
N = 100; par = [None]+list(range(N-1)); g = [N-1-v//2 if v % 2 else v//2 for v in range(N)]; p = (N+1)//2
c = [3]*N; n = N+sum(c); side = [x >= p for x in g]
ends = [x if x < p else x+n-N for x in g]
def defect(lab):
    want = [ends[v] for v in range(N)]; W = [abs(want[v]-want[v-1]) for v in range(1, N)]
    L = [abs(lab[v]-lab[v-1]) for v in range(1, N)]
    return sum(abs(L.count(l)-W.count(l)) for l in set(L)|set(W))
for swaps in (0, 1, 2, 4, 8, 16):
    rng = random.Random(swaps); lab = ends[:]
    for _ in range(swaps):
        i, j = rng.sample(range(0, N, 2), 2); lab[i], lab[j] = lab[j], lab[i]
    print(f"{swaps:2d} swaps in the core: core lengths off by {defect(lab):3d} | leaf split misses {plan(par, c, side, 0, lab=lab)[3]:7.2f}", flush=True)
for name, lab in (("at the two ends", ends), ("stretched evenly over 0..n-1", [x*(n-1)//(N-1) for x in g]),
                  ("all at the low end", g[:])):
    print(f"core {name:30s}: leaf split misses {plan(par, c, side, 0, lab=lab)[3]:7.2f}   (n={n}, core {N})", flush=True)
