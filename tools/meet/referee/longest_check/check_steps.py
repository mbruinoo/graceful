"""Steps 5 and 6 (and the star+broom bound) on all trees to 12 nodes and random / extreme larger ones."""
import random
from trees import trees, adj
from expand import N

def diam(a):
    def far(s):
        d = {s: 0}; st = [s]
        for u in st:
            for v in a[u]:
                if v not in d: d[v] = d[u] + 1; st.append(v)
        m = max(d, key=d.get); return m, d[m]
    return far(far(0)[0])[1]

def pairs(a, q):
    c = 0
    for s in range(len(a)):
        d = {s: 0}; st = [s]
        for u in st:
            if d[u] < q:
                for v in a[u]:
                    if v not in d: d[v] = d[u] + 1; st.append(v)
        c += sum(1 for v in d if d[v] == q)
    return c // 2

def Ks(q):
    return trees(q + 1)

def run(a, maxq, fail):
    n = len(a); deg = [len(v) for v in a]; D = diam(a)
    for q in range(1, n):
        if D >= 2 * q and pairs(a, q) < n - q: fail["step5"] += 1
    if max(deg) < 3: return
    for q in range(1, maxq + 1):
        X = sum(d ** q for d in deg if d >= 3)
        for K in Ks(q):
            E = [(u, v) for u, v in K]
            x = N(E, a)
            kd = [0] * (q + 1)
            for u, v in K: kd[u] += 1; kd[v] += 1
            p = 2 * max(0, n - q) if max(kd) <= 2 else 0
            if abs(x - p) > 6 * q * X: fail["diff"] += 1
            if x > (q + 1) * sum(d ** q for d in deg): fail["upper"] += 1
    # broom with k edges: centre, two leaves, a leg of k-2 edges
    for k in (4, 5, 6):
        if D >= 2 * k:
            E = [(0, 1), (0, 2), (0, 3)] + [(i, i + 1) for i in range(3, k)]
            if N(E, a) < sum(2 * (d - 2) for d in deg if d >= 3): fail["broom"] += 1

fail = {"step5": 0, "diff": 0, "upper": 0, "broom": 0}
for n in range(3, 13):
    for t in trees(n):
        run(adj(n, t), min(5, n - 1), fail)
print("all trees 3..12:", fail, flush=True)
random.seed(1)
for it in range(1500):
    n = random.randint(13, 45)
    mode = it % 3
    if mode == 0: e = [(random.randrange(i), i) for i in range(1, n)]
    elif mode == 1: e = [(i - 1 if random.random() < .85 else random.randrange(i), i) for i in range(1, n)]
    else: e = [(random.choice([i - 1, i - 1, i - 1, 0, n // 3 % i]), i) for i in range(1, n)]
    run(adj(n, e), 5, fail)
print("plus 1500 random trees of 13..45 nodes:", fail, flush=True)
