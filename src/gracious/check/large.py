"""Numeric check of ../STEP.md: random tree with few leaves per node, random numbers on R meeting the one
condition, then repair on I only, to hit the exact counts.  usage: python3 large.py"""
import random

def tree(n, k, path=False):
    if path: return [[w for w in (v - 1, v + 1) if 0 <= w < n] for v in range(n)]
    while True:
        adj = [[] for _ in range(n)]
        for v in range(1, n):
            p = random.randrange(v); adj[v].append(p); adj[p].append(v)
        if all(sum(len(adj[w]) == 1 for w in adj[v]) < k for v in range(n)): return adj
        for v in range(n):        # move surplus leaves to the end of other leaves
            ls = [w for w in adj[v] if len(adj[w]) == 1]
            for w in ls[k - 1:]:
                u = random.choice([x for x in range(n) if len(adj[x]) == 1 and x != w])
                adj[v].remove(w); adj[w] = [u]; adj[u].append(w)
        if all(sum(len(adj[w]) == 1 for w in adj[v]) < k for v in range(n)): return adj

def run(n, k, rule, path=False):
    adj = tree(n, k, path); m = n - 1
    s = [0] * n; s[0] = 1; order = [0]
    for v in order:
        for w in adj[v]:
            if not s[w]: s[w] = -s[v]; order.append(w)
    edges = [(a, b) if s[a] == 1 else (b, a) for a in range(n) for b in adj[a] if a < b]
    val = (lambda a, b, x: (x[a] - x[b]) % k) if rule == 'gracious' else (lambda a, b, x: (x[a] + x[b]) % k)
    bal = lambda lo, hi: [sum(i % k == r for i in range(lo, hi)) for r in range(k)]
    N = bal(0, n); M = bal(1, n)   # N = M plus one 0
    w = [(s[v] if rule == 'gracious' else 1) * len(adj[v]) for v in range(n)]
    pools = {}
    for d in (1, 2):
        used, I = set(), []
        for u in order:
            if len(adj[u]) == d and (rule != 'gracious' or s[u] == 1):
                nb = [u] + adj[u]
                if not used.intersection(nb): used.update(nb); I.append(u)
        pools[d] = I
    d, I = max(pools.items(), key=lambda t: len(t[1]))
    wI = w[I[0]]; inI = set(I); R = [v for v in range(n) if v not in inI]
    want = (sum(r * M[r] for r in range(k)) - wI * sum(r * N[r] for r in range(k))) % k
    while True:
        x = [random.randrange(k) for _ in range(n)]
        if sum((w[u] - wI) * x[u] for u in R) % k == want: break
    E = [[] for _ in range(n)]
    for a, b in edges: E[a].append((a, b)); E[b].append((a, b))
    dn = [-t for t in N]; de = [-t for t in M]
    for v in range(n): dn[x[v]] += 1
    for a, b in edges: de[val(a, b, x)] += 1
    err = lambda: sum(map(abs, dn)) + sum(map(abs, de))
    def move(u, y):
        dn[x[u]] -= 1
        for a, b in E[u]: de[val(a, b, x)] -= 1
        x[u] = y; dn[y] += 1
        for a, b in E[u]: de[val(a, b, x)] += 1
    e = err()
    for it in range(2_000_000):
        if not e: break
        us = random.sample(I, random.choice((1, 1, 2, 2, 3)))
        old = [x[u] for u in us]
        for u in us: move(u, random.randrange(k))
        f = err()
        if f <= e: e = f
        else:
            for u, y in zip(us, old): move(u, y)
    print('%s k=%d n=%d: |I|=%d of degree %d, remaining error %d after %d moves' % (rule, k, n, len(I), d, e, it))

random.seed(1)
for rule in ('gracious', 'cordial'):
    for k in (3, 5):
        for n in (3000, 5001):
            run(n, k, rule)
for rule in ('gracious', 'cordial'):
    for k in (3, 5):
        run(3000, k, rule, path=True)
