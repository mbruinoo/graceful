"""Checks every inequality used in the argument for j = 3 (notes/longest_lengths.md), exactly, on all trees of 7 to 12 nodes and on random trees of
17 to 60 nodes (uniform attachment, and attachment that favours high degree).  python3 check3.py"""
import os, sys, random
from fractions import Fraction as Q
from math import factorial as F
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from trees import *
from top3 import form
def check(g, strict):
    n = len(g); d = [len(a) for a in g]
    if max(d) == n - 1: return
    t = [sum(d[w] - 1 for w in g[z]) for z in range(n)]; tt = [sum(1 for w in g[z] for v in g[w] if v != z and d[v] > 1) for z in range(n)]
    p4 = sum((d[z] - 1) * t[z] for z in range(n)) // 2; p5 = sum(t[z] ** 2 - sum((d[w] - 1) ** 2 for w in g[z]) for z in range(n)) // 2
    I = [z for z in range(n) if d[z] > 1]; dl = p4 - n + 3
    assert dl >= 0 and 2 * p5 <= sum((d[z] - 1) ** 2 * tt[z] for z in I) and sum((d[z] - 1) * tt[z] for z in I) <= 2 * p4 - 2
    R = sum((d[z] - 1) * (d[z] - 2) * (2 * d[z] - Q(6 * t[z] + 2 * tt[z], n - 4)) for z in I)
    assert Q(form(g), F(n - 4)) - (8 * (n - 3) - 4) >= dl * (8 - Q(4, n - 4)) + R
    if strict and max(d) > 2: assert R > 0
T = all_trees(12); c = 0
for n in range(7, 13):
    for s in T[n]: check(tree(s), False); c += 1
random.seed(1)
for k in range(6000):
    n = random.randint(17, 60); g = [[1], [0]]; fav = random.random() < .5
    for i in range(2, n):
        v = random.choice(random.choice(g)) if fav else random.randrange(i); g[v].append(i); g.append([v])
    check(g, True); c += 1
for n in range(17, 41):                       # the tight shape: a large star some of whose leaves carry two more leaves
    for m in range(1, (n - 1) // 3 + 1):
        E = [(0, i) for i in range(1, n - 2 * m)] + [(i, n - 2 * m + 2 * (i - 1) + e) for i in range(1, m + 1) for e in (0, 1)]; check(adj_of(n, E), True); c += 1
print(c, "trees, every inequality holds")
