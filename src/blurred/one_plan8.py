"""The brief's shapes again with a solid-block core found by search.  python3 one_plan8.py > one_plan8.out"""
import random
from one_plan import *
from one_plan4 import split_graceful
def go(name, par, c):
    rng = random.Random(1); got = split_graceful(par, rng, tries=200, steps=3000000)
    if not got: print(f"{name}: no solid core found by search", flush=True); return
    g, p = got; N = len(par); n = N+sum(c); lab = [x if x < p else x+n-N for x in g]
    _, _, share, F = plan(par, c, [x >= p for x in g], 0, lab=lab)
    print(f"{name:44s} n={n:4d} low-leaf share={share:.2f} missing={F:.2f}", flush=True)
rng = random.Random(5)
for d, e, r in ((3, 3, 40), (4, 4, 20)):
    go(f"pieces of pieces {d} x {e}, {r} leaves", dary(d, e), [0]*(1+d)+[r]*(d*e))
    go(f"pieces of pieces {d} x {e}, random leaves", dary(d, e), [0]*(1+d)+[rng.randint(1, 2*r) for _ in range(d*e)])
go("two nodes, 6 pieces (stars) each", dary(2, 6), [0, 0, 0]+[rng.randint(1, 50) for _ in range(12)])
