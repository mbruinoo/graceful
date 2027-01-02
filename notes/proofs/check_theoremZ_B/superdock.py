"""Section 6: the construction of Superdock's Theorems 5.7 and 5.9 as read from arXiv:1403.1564, run on all trees
with at most 9 nodes: the neighbour v of p in the last-glued branch carries the largest value."""
import random
from fractions import Fraction as F
from math import lcm
from itertools import combinations, product

rng = random.Random(5)

def leaf_root(adj, root):
    """Theorem 5.7: labelling function with 0 on the leaf root"""
    n = adj[root][0]
    g = {root: F(0), n: F(1)}
    def equivalent(a, b):
        r = a/b if a > b else b/a
        return r.denominator == 1 and r.numerator & (r.numerator-1) == 0
    while len(g) < len(adj):
        u = rng.choice([u for u in g if u != root and any(w not in g for w in adj[u])])
        free = [w for w in adj[u] if w not in g]
        inside = len(adj[u]) - len(free)
        assert inside % 2 == 1
        if len(free) == 1:
            g[free[0]] = g[u]/2
        else:
            w1, w2 = free[:2]
            while True:
                q = g[u]/2 * (1 + F(rng.randrange(1, 10**6), 10**7))
                if not equivalent(q, g[u]-q) and not any(equivalent(z, t) for z in g.values() if z for t in (q, g[u]-q)):
                    break
            g[w1], g[w2] = q, g[u]-q
    k = lcm(*[z.denominator for z in g.values()])
    return {a: int(z*k) for a, z in g.items()}, n

def restrict(adj, keep):
    return {a: [b for b in adj[a] if b in keep] for a in keep}

def component(adj, start, without):
    seen, todo = {start}, [start]
    while todo:
        for b in adj[todo.pop()]:
            if b not in seen and b != without: seen.add(b); todo.append(b)
    return seen

def theorem59(adj, p, last):
    """Theorem 5.9 with the branch holding 'last' taken as H2"""
    branches = [component(adj, w, p) for w in adj[p] if w != last]
    branches.append(component(adj, last, p))
    f = {p: 0}
    for br in branches:
        h = restrict(adj, br | {p})
        f2, _ = leaf_root(h, p)
        m = max(f.values())
        for a in br: f[a] = (m+1)*f2[a]
    return f

count = 0
for n in range(2, 10):
    for seq in product(range(n), repeat=0) if n == 2 else product(*[range(i) for i in range(1, n)]):
        par = list(seq) if n > 2 else [0]
        adj = {i: [] for i in range(n)}
        for i, a in enumerate(par, 1): adj[i].append(a); adj[a].append(i)
        for p in adj:
            for v in adj[p]:
                f = theorem59(adj, p, v)
                assert f[v] == max(f.values())
                for k in (1, 3):
                    g = {a: k*z for a, z in f.items()}
                    M = g[v]
                    if M > 10**5: continue
                    edges = [abs(g[a]-g[b]) for a in adj for b in adj[a] if a < b]
                    pile = set(range(M+1)) - set(g.values())
                    assert sorted(edges + list(pile)) == list(range(1, M+1))
                    h = {a: M-z for a, z in g.items()}
                    assert h[v] == 0
                    count += 1
print('superdock: recursive trees to 9 nodes, every p and v: v holds the largest value;', count, 'labellings with 0 on v checked')
