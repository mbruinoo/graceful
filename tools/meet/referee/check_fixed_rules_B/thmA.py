"""Theorem A: exhaustive over h<=2, all labellings T' with m<=5 (v = node on 0), all H, all recipes; then random."""
import random
from itertools import product, permutations
from common import *

def recipes(h):
    W = range(-h, h + 1)
    return [dict(zip(W, img)) for img in product(W, repeat=2 * h + 1)
            if {r - x for r, x in zip(W, img)} == set(W)]

def check(m, g, h, H, choose):
    k = 2 * h + 1
    adj = {x: [] for x in range(m)}
    for a, b in g: adj[a].append(b); adj[b].append(a)
    E = list(H); stack = [(0, None)]
    while stack:
        x, par = stack.pop()
        for y in adj[x]:
            if y == par: continue
            stack.append((y, x))
            pi = {r: 0 for r in range(-h, h + 1)} if x == 0 else choose()
            for r in range(-h, h + 1):
                E.append((k * y + r, 0 if x == 0 else k * x + pi[r]))
    assert graceful(E, k * (m - 1) + h + 1), (m, g, h, H, E)

Rs = {h: recipes(h) for h in range(4)}
cases = 0
for h in range(3):
    Hs = list(all_graceful(h + 1)) if h else [[]]
    for m in range(2, 6 if h < 2 else 5):
        for g in all_graceful(m):
            deg0 = sum(0 in e for e in g)
            free = m - 1 - deg0
            for H in Hs:
                for choice in product(Rs[h], repeat=free):
                    it = iter(choice)
                    check(m, g, h, H, lambda: next(it)); cases += 1
print("Theorem A exhaustive cases:", cases)
rng = random.Random(1)
def randlab(m):
    # random staircase (graceful), possibly mirrored
    x = 0; E = []
    for l in range(m - 1, 0, -1):
        if l < m - 1: x += rng.randint(0, 1)
        E.append((x, x + l))
    return E
for _ in range(2000):
    m = rng.randint(2, 60); h = rng.randint(1, 3)
    check(m, randlab(m), h, randlab(h + 1), lambda: rng.choice(Rs[h]))
print("Theorem A random cases: 2000 (T' and H caterpillars)")
