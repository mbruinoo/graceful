"""Second program for F at start positions: try every labelling. python3 check.py n trees"""
import sys, random, itertools
from common import *

def brute(adj, n, root):
    par, order = {root: None}, [root]
    for v in order:
        for w in adj[v]:
            if w != par[v]:
                par[w] = v
                order.append(w)
    total = 0
    for p in itertools.permutations(range(1, n)):
        lab = dict(zip(order[1:], p))
        lab[root] = 0
        ln = {v: abs(lab[v] - lab[par[v]]) for v in order[1:]}
        if len(set(ln.values())) != n - 1 or any(par[v] != root and ln[v] >= ln[par[v]] for v in ln):
            continue
        used, ok = {0}, True
        for v in sorted(ln, key=lambda v: -ln[v]):
            used.add(lab[v])
            if sum(1 for z in range(n) if z not in used and (z == 0 or z - 1 in used)) > 3:
                ok = False
                break
        total += ok
    return total

n, rng, checked = int(sys.argv[1]), random.Random(5), 0
for _ in range(int(sys.argv[2])):
    adj = random_tree(n, rng)
    t = Tree(adj)
    got = exact(n, [text(t, start(t, v)) for v in range(n)])
    for v in range(n):
        assert got[v] == brute(adj, n, v), (adj, v, got[v], brute(adj, n, v))
        checked += 1
print("agree on", checked, "start positions, n =", n)
