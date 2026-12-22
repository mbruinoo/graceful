#!/usr/bin/env python3
"""Read 'F root par1..parn' lines (failing node kinds, one line per kind). Per size: number of failing trees and
kinds, and whether each has the shape in the draft: path u-v-w, a leaves at u, b leaves at w, a path of k more
nodes hung at v, failing node = end of that path (v itself if k = 0). Prints (a,b,k) lists."""
import sys, collections
def shape(n, root, par):
    g = [set() for _ in range(n + 1)]
    for i, p in enumerate(par, 1):
        if p: g[i].add(p); g[p].add(i)
    # walk from the failing node along the pendant path until v is reached: every admissible v is tried
    found = set()
    prev, v, k = 0, root, 0
    while True:
        nb = [x for x in g[v] if x != prev]
        if len(nb) == 2:
            c = []
            for u in nb:
                kids = g[u] - {v}
                if kids and all(len(g[x]) == 1 for x in kids): c.append(len(kids))
            if len(c) == 2: found.add((min(c), max(c), k))
        if len(nb) != 1: break
        prev, v, k = v, nb[0], k + 1
    return found
def code(g, v, p): return "(" + "".join(sorted(code(g, w, v) for w in g[v] if w != p)) + ")"
def canon(n, par):
    g = [set() for _ in range(n + 1)]
    for i, p in enumerate(par, 1):
        if p: g[i].add(p); g[p].add(i)
    return min(code(g, v, 0) for v in range(1, n + 1))
T = collections.defaultdict(lambda: collections.defaultdict(list))
for line in sys.stdin:
    t = line.split()
    if t[:1] != ["F"]: continue
    root, par = int(t[1]), list(map(int, t[2:])); n = len(par)
    T[n][canon(n, par)].append(shape(n, root, par))
for n in sorted(T):
    multi = sum(len(k) > 1 for k in T[n].values()); bad = sum(len(s) != 1 for k in T[n].values() for s in k)
    L = sorted(x for k in T[n].values() for s in k for x in s)
    print(f"n={n} trees={len(T[n])} kinds={sum(map(len, T[n].values()))} trees_with_2+_kinds={multi} other_shape={bad}")
    by = collections.defaultdict(list)
    for a, b, k in L: by[k].append(f"{a},{b}")
    for k in sorted(by): print(f"   k={k}: " + "  ".join(by[k]))
