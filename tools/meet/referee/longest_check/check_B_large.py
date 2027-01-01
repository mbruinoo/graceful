"""Statement B's inequalities on random and extreme trees of 17..200 nodes (no direct count)."""
import random
from trees import adj
random.seed(2); fail = {}; done = 0
def f(k, ok):
    if not ok: fail[k] = fail.get(k, 0) + 1
def trees_():
    for it in range(20000):
        n = random.randint(17, 60)
        m = it % 3
        if m == 0: yield n, [(random.randrange(i), i) for i in range(1, n)]
        elif m == 1: yield n, [(i - 1 if random.random() < .9 else random.randrange(i), i) for i in range(1, n)]
        else: yield n, [(random.choice([i - 1, 0, 1 % i, 2 % i, 3 % i]), i) for i in range(1, n)]
    # many degree-3 nodes all with tau near 1: three hubs of chosen size around a degree-3 node, and cherries on a hub
    for h1 in range(2, 40):
        for h2 in range(0, 4):
            for h3 in range(0, 4):
                e = [(0, 1), (0, 2), (0, 3)]; n = 4
                for w, h in ((1, h1), (2, h2), (3, h3)):
                    for _ in range(h): e.append((w, n)); n += 1
                if n >= 17: yield n, e
    for m in range(1, 60):   # a hub with m children of degree 3
        e = []; n = 1
        for _ in range(m): e += [(0, n), (n, n + 1), (n, n + 2)]; n += 3
        if n >= 17: yield n, e
for n, t in trees_():
    a = adj(n, t); deg = [len(v) for v in a]
    if max(deg) in (2, n - 1): continue
    done += 1
    tz = [sum(deg[u] - 1 for u in a[z]) for z in range(n)]
    tp = [sum(1 for u in a[z] for w in a[u] if w != z and deg[w] > 1) for z in range(n)]
    p4 = sum((deg[u]-1)*(deg[v]-1) for u, v in t)
    p5 = sum((deg[a[v][i]]-1)*(deg[a[v][j]]-1) for v in range(n) for i in range(deg[v]) for j in range(i))
    S3 = sum(d*(d-1)*(d-2) for d in deg); W1 = sum((deg[z]-1)*(deg[z]-2)*tz[z] for z in range(n))
    # lower value of L/(n-4)! with the positive term dropped, times (n-4)
    low = (2*S3 + 8*p4)*(n-4) - (6*W1 + 4*p5)
    R4 = sum((deg[z]-1)*(deg[z]-2)*(2*deg[z]*(n-4) - 6*tz[z] - 2*tp[z]) for z in range(n))
    delta = p4 - (n-3)
    f("delta", delta >= 0)
    f("main", low >= (8*(n-3)-4)*(n-4) + delta*(8*(n-4)-4) + R4)
    f("R>0", R4 > 0)
    f("lowest", low > (8*(n-3)-4)*(n-4))
print("random/extreme trees 17+:", done, "failures", fail)
