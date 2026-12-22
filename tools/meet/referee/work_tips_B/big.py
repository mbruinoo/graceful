# big.py count seed : random hosts with v on 0 to about 200 nodes (grown by added paths at nodes of any depth, leaves in the gap, leaves on v at the far end, turning the two sides),
# K to 1000 at every q of depth 0 or 1; sizes, tips and mixes with legs of 3 (random a, b at the bound a >= 7b/2 + 22).
from core import *
from importlib import import_module
import random, sys, io, contextlib
with contextlib.redirect_stdout(io.StringIO()): H = import_module('hand')
rnd = random.Random(int(sys.argv[2])); bad = N = tips = big = sp = 0
def turn(E, s): c = cut(E, s); n = len(s); return E, {u: (c-1-x if x < c else n-1-(x-c)) for u, x in s.items()}
for _ in range(int(sys.argv[1])):
    E, s = [(0, 1)], {0: 0, 1: 1}; goal = rnd.choice([6, 12, 25, 50, 100, 200])
    while len(s) < goal:
        z = rnd.random()
        if z < .25: E, s = turn(E, s)
        elif z < .5: E, s = addleaf(E, s, next(u for u in s if s[u] == 0))
        else:
            q = rnd.choice([u for u in s if depth(E, s, u) <= rnd.choice([0, 0, 1, 2, 4])]); E, s, _w = fill(E, s, q, [zig(depth(E, s, q))])
    assert graceful(E, s) and cut(E, s); v = next(u for u in s if s[u] == 0); c = cut(E, s); good = {y: alone_rule(E, s, y) for y in leaves(E, s)}
    for q in list(s):
        t = depth(E, s, q)
        if t > 1: continue
        for legs in (nest(rnd.choice([1, 2, 3, rnd.randint(4, 60), rnd.randint(61, 1000)]), t), None):
            if legs is None: b = rnd.randint(1, 30); legs = H.mix((7*b+1)//2+22+rnd.randint(0, 40), b, t)
            G, r, new = fill(E, s, q, legs); N += 1; big = max(big, len(r)); ok = graceful(G, r) and r[v] == 0
            for y in good:
                if y != q: tips += 1; ok &= alone_rule(G, r, y) == (good[y] and not (s[q] < s[y] < c or c <= s[y] < s[q]))
            bad += not ok
print('random hosts', sys.argv[1], 'fillings', N, 'largest', big, 'nodes, tips tested', tips, 'wrong', bad)
