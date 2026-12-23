"""onebig.py : two random caterpillars joined by an edge between random nodes (kept if the result is no caterpillar). Share served by one cut, by the rule of onecut.py (nested pieces only), no search. Also spiders with 3 legs."""
import random
from onecut import *
def cat(m):
    G = nx.Graph(); G.add_node(0); a, b = 0, 1
    if m > 1: G.add_edge(0, 1)
    for v in range(2, m):
        if random.random() < .5: a = v
        else: b = v
        G.add_edge(a, b)
    return G
if __name__ == "__main__":
    random.seed(1)
    for n in (20, 30, 50, 100, 200):
        ok = tot = cuts = 0
        while tot < (200 if n < 200 else 60):
            m = random.randint(3, n - 3); A, B = cat(m), cat(n - m); G = nx.disjoint_union(A, B); G.add_edge(random.randrange(m), m + random.randrange(n - m))
            if spine(G): continue
            o = onecut(G); tot += 1; ok += any(x[1] for x in o); cuts += len(o)
        s3 = t3 = 0
        for _ in range(60):
            a = random.randint(2, n - 6); b = random.randint(2, max(2, n - 3 - a)); c = n - 1 - a - b
            if c < 2: continue
            G = nx.Graph(); z = 1
            for L in (a, b, c):
                p = 0
                for _ in range(L): G.add_edge(p, z); p = z; z += 1
            t3 += 1; s3 += any(x[1] for x in onecut(G))
        print("n = %d: two caterpillars joined: %d of %d by one cut (edges to choose from: %.1f); spiders with 3 legs: %d of %d" % (n, ok, tot, cuts / tot, s3, t3), flush=True)
