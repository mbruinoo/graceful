"""Diagnosis: the same caterpillar trees, core = path, once with each core node put at either end at will (lengths only all different), once with one solid
block (the zigzag 0, n-1, 1, n-2, ...).  python3 one_plan3.py > one_plan3.out"""
import random
from one_plan import *
for N in (31, 61):
    for lv in ("equal", "random"):
        rng = random.Random(N)
        w = [1 if lv == "equal" else rng.random() for _ in range(N)]
        c = [int(15*N*x/sum(w)) for x in w]; par = [None]+list(range(N-1)); n = N+sum(c)
        side = [v % 2 for v in range(N)]
        zig = [n-1-v//2 if v % 2 else v//2 for v in range(N)]
        share = sum(c[::2])/sum(c)
        a = plan(par, c, balance(par, c, random.Random(N), lambda v, d: True), N); b = plan(par, c, side, N, lab=zig)
        print(f"path core {N}, {lv:6s} leaves, n={n}, low-leaf share {share:.2f}: missing, distinct core {a[3]:7.2f} | solid core {b[3]:7.2f}", flush=True)
