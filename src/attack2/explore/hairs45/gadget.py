#!/usr/bin/env python3
"""k = 2m+2, length 4.  K-legs: x1 = B4.r1, x2 = B1.r2 (k-step), r1 in R1 = [a1, a1+2m-1], r2 in R2 = [a2, a2+2m-1],
paired by a CP(m,1)-type permutation (jumps r1 - r2 = +-[1,m] + (a1-a2)).  Find the 2 defect legs by brute force.
Usage: gadget.py m"""
import sys, itertools
m = int(sys.argv[1]); k = 2 * m + 2; L = 4
val = lambda b, r: m + (b - 1) * k + r
for a1 in range(1, 4):
    for a2 in range(1, 4):
        t = a1 - a2
        J = [j + t for j in range(-m, m + 1) if j != 0]
        W = range(-m - 1, m + 1)
        if not set(J) <= set(W): continue
        miss = [e for e in W if e not in J]
        R1c = [r for r in range(1, k + 1) if not (a1 <= r < a1 + 2 * m)]
        R2c = [r for r in range(1, k + 1) if not (a2 <= r < a2 + 2 * m)]
        labs = {val(4, r) for r in R1c} | {val(3, r) for r in R1c} | {val(1, r) for r in R2c} | {val(2, r) for r in R2c}
        lens = set()
        for e in miss:
            c = k + e; lens |= {c, c + k, c + 2 * k}
        firsts = sorted(val(4, r) for r in R1c)
        rest = labs - set(firsts)
        found = []
        def dfs(legs, usedl, usedL):
            if len(legs) == len(firsts):
                found.append(list(legs)); return
            x1 = firsts[len(legs)]
            def ext(path, pl):
                if len(path) == L:
                    legs.append(path); dfs(legs, usedl | set(path[1:]), usedL | ls(path)); legs.pop(); return
                for y in rest - usedl - set(path):
                    l = abs(y - path[-1])
                    if l < pl and l in lens and l not in usedL and l not in ls(path):
                        ext(path + [y], l)
            def ls(p):
                q = [0] + p; return {abs(q[i + 1] - q[i]) for i in range(1, len(p))}
            ext([x1], x1)
        dfs([], set(), set())
        print(a1, a2, "missing jumps", miss, "gadgets:", found[:3])
