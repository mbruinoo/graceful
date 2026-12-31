"""Second batch: irregular cores (no formula known), size scaling, spread.  python3 one_plan2.py 0|1|2|3"""
import sys, random
from one_plan import *
def rtree(N, rng, kind):
    if kind == "recursive": return [None]+[rng.randrange(v) for v in range(1, N)]
    if kind == "binary": return [None]+[(v-1)//2 for v in range(1, N)]
    if kind == "path": return [None]+list(range(N-1))
    if kind == "preferential":
        par = [None]; ends = [0]
        for v in range(1, N): u = rng.choice(ends); par.append(u); ends += [u, v]
        return par
def leaves(N, total, rng, kind):
    if kind == "equal": w = [1]*N
    if kind == "random": w = [rng.random() for _ in range(N)]
    if kind == "skew": w = [rng.paretovariate(1.0) for _ in range(N)]
    s = sum(w); return [int(total*x/s) for x in w]
job = int(sys.argv[1])
if job < 3:
    kinds = [["recursive", "preferential"], ["binary", "path"], ["recursive", "preferential"]][job]
    N = [20, 31, 40][job]
    for kind in kinds:
        for lv in ("equal", "random", "skew"):
            rng = random.Random(7+job)
            run(f"{kind} core {N}, {lv} leaves", rtree(N, rng, kind), leaves(N, 450, rng, lv), unit=lambda v, d: True, Cs=())
    for frac in (100, 40):
        rng = random.Random(job)
        run(f"{kinds[0]} core {[60,80,120][job]}, only {frac*3} leaves", rtree([60,80,120][job], rng, kinds[0]), leaves([60,80,120][job], frac*3, rng, "random"), unit=lambda v, d: True, Cs=())
else:
    for N, r in ((10, 30), (20, 20), (30, 30), (40, 40)):
        rng = random.Random(3)
        c = [0]+[rng.randint(1, 2*r) for _ in range(N)]
        run(f"scaling: {N} stars, about {r} leaves", star(N), c, Cs=(2, 8) if N < 30 else ())
