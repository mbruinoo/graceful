import random
from collections import Counter
tabu = {}
step = 0
def move(edges, slot):
    global step
    step += 1
    n = len(slot)
    adj = [[] for _ in range(n)]
    for a, b in edges: adj[a].append(b); adj[b].append(a)
    cnt = Counter(abs(slot[a] - slot[b]) for a, b in edges)
    best = None; bl = []
    for x in range(n):
        for y in range(x + 1, n):
            if tabu.get((x, y), 0) > step: continue
            es = set()
            for v in (x, y):
                for w in adj[v]: es.add((min(v, w), max(v, w)))
            c = cnt.copy()
            for a, b in es: c[abs(slot[a]-slot[b])] -= 1
            sl = slot[:]; sl[x], sl[y] = slot[y], slot[x]
            for a, b in es: c[abs(sl[a]-sl[b])] += 1
            nc = sum(1 for d in range(1, n) if c[d] == 0)
            if best is None or nc < best: best = nc; bl = [(x, y)]
            elif nc == best: bl.append((x, y))
    x, y = random.choice(bl)
    tabu[(x, y)] = step + max(3, n // 3)
    return (x, y)
