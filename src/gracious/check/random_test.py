"""Random trees with more than N edges: each must contain a listed piece (direct search)."""
import random
from common import load
from direct import Tree, Pieces

def rand_tree(rng, n, style):
    adj = [[]]
    for v in range(1, n):
        if style == 0:   p = rng.randrange(v)                                  # random attachment
        elif style == 1: p = max(0, v - 1 - int(rng.random() < .3) * rng.randrange(1, 4))  # long and thin
        elif style == 2: p = min(rng.randrange(v), rng.randrange(v), rng.randrange(v))   # bushy
        else:            p = rng.choice([u for u in range(v) if len(adj[u]) < 3])         # degree <= 3
        adj.append([p]); adj[p].append(v)
    return adj

for k, N in ((4, 10), (5, 10), (6, 10)):
    P = Pieces(load('../cert_k%d.jsonl.gz' % k))
    rng = random.Random(k)
    miss = []
    for i in range(600):
        n = rng.randrange(N + 2, N + 2 + (15 if i % 3 else 80))
        if P.find(Tree(rand_tree(rng, n, i % 4))) is None:
            miss.append(n - 1)
    print('k=%d: 600 random trees with > %d edges, without listed piece: %d %s' % (k, N, len(miss), miss))
