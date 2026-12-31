"""Solid core where only some core nodes carry leaves: does the shortfall grow with the core?  python3 one_plan9.py > one_plan9.out"""
import random
from one_plan import *
for every in (1, 3, 6):
    for N in (30, 60, 120):
        par = [None]+list(range(N-1)); zig = [N-1-v//2 if v % 2 else v//2 for v in range(N)]
        c = [0]*N
        for v in range(0, N, every): c[v] = 600//len(range(0, N, every))
        if every == 1: c = [600//N]*N
        n = N+sum(c); lab = [x if x < (N+1)//2 else x+n-N for x in zig]; side = [x >= (N+1)//2 for x in zig]
        _, _, share, F = plan(par, c, side, 0, lab=lab)
        print(f"path core {N:3d}, leaves on every {every}. node, n={n}: low-leaf share {share:.2f}, missing {F:.2f}", flush=True)
for N in (20, 40):
    par = [None]+list(range(N-1)); zig = [N-1-v//2 if v % 2 else v//2 for v in range(N)]; p = (N+1)//2
    for name, v in (("first node (number 0)", 0), ("last node (number next to the free block)", N-1)):
        c = [0]*N; c[v] = 400; n = N+400; lab = [x if x < p else x+n-N for x in zig]
        F = plan(par, c, [x >= p for x in zig], 0, lab=lab)[3]
        print(f"huge star on the {name} of a path of {N}: missing {F:.2f}", flush=True)
