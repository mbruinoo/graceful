"""Lead in EVEN_BRANCHES.md section 6: a path of 2r hubs, each with c legs of g nodes, low/high, hubs in pairs:
first hub, then the legs of both hubs by turns, then the second hub.  python3 pairtile.py"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../notes/proofs/check_every_B"))
import fill as B
def tile(r, c, g, mates=True):
    par = [-1]; hubs = [0]; legs = []
    for i in range(1, 2*r): par.append(hubs[-1]); hubs.append(len(par)-1)
    cs = c if isinstance(c, list) else [c]*r             # legs per hub, one number for each pair
    for i, u in enumerate(hubs):
        l = []
        for _ in range(cs[i//2]):
            p = u; leg = []
            for _ in range(g): par.append(p); p = len(par)-1; leg.append(p)
            l.append(leg)
        legs.append(l)
    n = len(par); x = [0]*n; L, R = 0, n-1; dep = [0]*n; order = []
    for v in range(1, n): dep[v] = dep[par[v]]+1
    for j in range(0, 2*r, 2):
        order.append(hubs[j])
        if mates:
            for a, b in zip(legs[j], legs[j+1]): order += a+b
            order.append(hubs[j+1])
        else:
            for a in legs[j]: order += a
            order.append(hubs[j+1])
            for a in legs[j+1]: order += a
    for v in order:
        if dep[v] % 2: x[v] = R; R -= 1
        else: x[v] = L; L += 1
    lo, hi = B.errors(par, x); return n, max(-lo, hi)
for r, c, g in ((5, 10, 2), (50, 100, 2), (50, 100, 3), (50, 100, 7), (158, 316, 2), (500, 1000, 1), (500, 1000, 2)):
    print(f"hubs={2*r:5d} legs per hub={c:5d} of {g} nodes: n={tile(r,c,g)[0]:8d} largest |e| in pairs={tile(r,c,g)[1]:4d}, one hub after the other={tile(r,c,g,False)[1]}")
import random
rnd = random.Random(3); w = 0
for _ in range(500): c = [rnd.randrange(0, 40) for _ in range(rnd.randrange(1, 12))]; w = max(w, tile(len(c), c, 2)[1])
print("500 paths of hubs with random legs of 2, c1,c1,c2,c2,...: largest |e| =", w)
