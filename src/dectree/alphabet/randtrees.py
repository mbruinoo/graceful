#!/usr/bin/env python3
"""Random labelled trees by Pruefer code. usage: python3 randtrees.py N COUNT SEED"""
import sys, random, heapq
n, cnt, seed = map(int, sys.argv[1:4]); rng = random.Random(seed)
for _ in range(cnt):
    P = [rng.randrange(n) for _ in range(n - 2)]; deg = [1] * n
    for x in P: deg[x] += 1
    leaves = [i for i in range(n) if deg[i] == 1]; heapq.heapify(leaves); E = []
    for x in P:
        l = heapq.heappop(leaves); E.append((l, x)); deg[x] -= 1
        if deg[x] == 1: heapq.heappush(leaves, x)
    a, b = heapq.heappop(leaves), heapq.heappop(leaves); E.append((a, b))
    print(' '.join(f'{u} {v}' for u, v in E))
