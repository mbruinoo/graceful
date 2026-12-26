"""Theorem 5: seeds (paths, equal-colour good caterpillars), the doubling formula, twice; joins with |B| = |A|. usage: t5.py seed"""
import sys, random
from own import *
rng = random.Random(int(sys.argv[1]))
def table(par):
    """{(node, place): places} by search to the end; None where impossible"""
    c = colours(par); ks = [(v, t) for v in range(len(c)) for t in range(c.count(c[v]))]
    return dict(zip(ks, solve([(par, {v: t}) for v, t in ks])))
def double(par):
    """random doubling of L: pair y = nodes (y0,y1) with colours 0,1. returns edges, id"""
    k = len(par) + 1; E = [((y, 0), (y, 1)) for y in range(k)]
    for a, b in edges(par): s = rng.randint(0, 1); E.append(((a, s), (b, 1 - s)))
    ids = {(y, s): None for y in range(k) for s in (0, 1)}; order = [(0, 0)]; ids[(0, 0)] = 0; par2 = []
    for u in order:
        for e in E:
            if u in e:
                w = e[1] if e[0] == u else e[0]
                if ids[w] is None: ids[w] = len(order); order.append(w); par2.append(ids[u])
    return par2, ids
def lift(par, look, par2, ids, v2, t):
    """v2 on place t of its side in T, from an alpha-labelling of L; look(node, place) -> places of L"""
    k = len(par) + 1; c = colours(par); x, s = next(a for a, i in ids.items() if i == v2); cc = t % 2
    pl = look(x, (t - cc) // 2); f = numbers(par, pl, c[x]); num = [0] * (2 * k)
    for y in range(k):
        low = 2 * f[y] + cc if f[y] < k // 2 else 2 * k - 1 - cc - 2 * f[y]
        num[ids[(y, s)]] = low; num[ids[(y, 1 - s)]] = 2 * k - 1 - low
    return num
miss = []
for m in range(2, 19, 2):
    par = list(range(m - 1)); T = table(par); assert "LIMIT" not in T.values()
    b = sorted((v + 1, t) for (v, t), r in T.items() if r == "FAIL")
    if b: miss.append((m, b))
print("even paths to 18 nodes, (node, place) missed:", miss)
seeds = [list(range(m - 1)) for m in (2, 4, 8, 10, 14)]
W = [w for m in (16, 18) for w in words(m) if good(w)]; W = [w for w in W if colours(tree(w)[1]).count(0) * 2 == tree(w)[0]]
seeds += [tree(w)[1] for w in rng.sample(W, 4)]
n1 = n2 = nj = 0; mx = 0
for par in seeds:
    T = table(par); assert not {"FAIL", "LIMIT"} & {x if isinstance(x, str) else "" for x in T.values()}
    par2, ids = double(par); c2 = colours(par2); k2 = len(c2); assert c2.count(0) * 2 == k2
    look1 = lambda x, t: T[(x, t)]
    def look2(v, t):  # places in T from the lift
        num = lift(par, look1, par2, ids, v, t); return [a if c2[i] == c2[v] else k2 - 1 - a for i, a in enumerate(num)]
    for v in range(k2):
        for t in range(k2 // 2):
            pl = look2(v, t); assert is_places(par2, pl) and pl[v] == t; n1 += 1
            f = numbers(par2, pl, c2[v]); s = k2 // 2; d = s - 1 - t; b = k2
            for alpha in (None, s):  # |B| = |A|; alpha: y's colour has exactly s nodes
                EB = random_graceful(b, rng, alpha); E, g = join(edges(par2), f, v, EB, list(range(b)), b - 1 - d, s)
                assert (is_alpha if alpha else is_graceful)(2 * b, E, g); nj += 1
    par3, id3 = double(par2); c3 = colours(par3); k3 = len(c3); mx = max(mx, max(degs(par3)))
    for v in range(k3):
        for t in rng.sample(range(k3 // 2), min(6, k3 // 2)):
            num = lift(par2, look2, par3, id3, v, t); assert is_alpha(k3, edges(par3), num) and num[v] == t; n2 += 1
print(f"doubled once {n1} (all nodes, all places), twice {n2}, joins with |B|=|A| {nj}, most edges at a node {mx}: all right")
