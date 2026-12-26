"""Own recount of 'zigzags alone fit for 288 of 576'. Zigzag labellings are really built (planar order of the caterpillar, both ends first), tested, and joined."""
from own import *
W = [tuple(map(int, s)) for s in ("1011001101", "10110100111")]
def zig(w):
    """places of a zigzag: walk the spine, each side numbered in the order met (leaf of step k just before step k+1's node on its side)"""
    _, par, sp = tree(w); c = colours(par); cnt = [0, 0]; pl = [0] * len(c)
    for i, v in enumerate(sp):
        for u in [v] + [x for x in range(len(c)) if x not in sp and par[x - 1] == v]: pl[u] = cnt[c[u]]; cnt[c[u]] += 1
    assert is_places(par, pl); return par, sp, c, pl
def places(w, i):
    par, sp, c, pl = zig(w); s = c.count(c[sp[i]]); return {pl[sp[i]], s - 1 - pl[sp[i]]}
n1 = len(tree(W[0])[1]) + 1; fit = 0
for a in range(1, 9):
    for y in range(1, 9):
        for x in range(1, 10):
            ok = False
            for l in (1, 2, 3, 4):                  # number of the core's node y in the 6-node tree
                for g in (l, 5 - l):
                    if 5 - g in places(W[0], a):    # some zigzag puts x at depth d = 5 - g; then the next y sits on its place p, outermost
                        ok |= bool(places(W[0], y) & places(W[1], x))
            fit += ok
print("zigzags alone fit for", fit, "of", 8 * 8 * 9)
