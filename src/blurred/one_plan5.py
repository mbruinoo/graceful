"""How few leaves per core node still split exactly?  python3 one_plan5.py > one_plan5.out"""
import random
from one_plan import *
from one_plan4 import split_graceful
def go(name, par, g, p, c, seed=0):
    n = len(par)+sum(c); lab = [x if x < p else x+n-len(par) for x in g]
    _, _, share, F = plan(par, c, [x >= p for x in g], seed, lab=lab)
    print(f"{name:40s} n={n:4d} leaves={sum(c):4d} low-leaf share={share:.2f} missing={F:.2f}", flush=True)
for N in (60, 200):
    par = [None]+list(range(N-1)); g = [N-1-v//2 if v % 2 else v//2 for v in range(N)]; p = (N+1)//2
    for k in (0.25, 1, 2, 4):
        if N == 200 and k > 2: continue
        for lv in ("random places", "equal"):
            rng = random.Random(N+int(4*k))
            if lv == "equal":
                if k < 1: continue
                c = [int(k)]*N
            else:
                c = [0]*N
                for _ in range(int(k*N)): c[rng.randrange(N)] += 1
            go(f"path core {N}, {k} leaves per node, {lv}", par, g, p, c)
for s in range(4):
    rng = random.Random(s); par = [None]+[rng.randrange(v) for v in range(1, 14)]
    got = split_graceful(par, rng)
    if got:
        g, p = got
        for k in (1, 3):
            go(f"random core 14 seed {s}, {k} leaf per node", par, g, p, [k]*14)
