"""Trees built to hurt.  Each returns an adjacency list."""
import random


class T:
    def __init__(s, seed=1):
        s.adj = [[]]; s.r = random.Random(seed)

    def add(s, p):
        v = len(s.adj); s.adj.append([p]); s.adj[p].append(v); return v

    def leaves(s, v, k):
        for _ in range(k):
            s.add(v)

    def path(s, v, k):
        out = []
        for _ in range(k):
            v = s.add(v); out.append(v)
        return out

    def bulk(s, root, k, maxd=3, window=0):
        """random tree of k nodes with degrees <= maxd hung at root."""
        pool = [root]
        for _ in range(k):
            while True:
                i = s.r.randrange(max(0, len(pool) - window) if window else 0, len(pool))
                v = pool[i]
                if len(s.adj[v]) < maxd or v == root:
                    break
                pool[i] = pool[-1]; pool.pop()
            pool.append(s.add(v))
        return pool


def attach_bulk(t, hubs, size):
    # the bulk hangs on one end node, so only that node touches a hub
    a = t.add(hubs[0]); b = t.add(a); c = t.add(b)
    t.bulk(c, size)
    return t


def scales(n, seed=1, bulk=0.55, small=0.004):
    """hubs with leaves only at every scale of degree.  Degrees under 600 (below g) carry a
    small part of the nodes, as the choice of g requires; the rest is shared equally."""
    t = T(seed); hubs = []
    def hang(d, share):
        for _ in range(max(1, share // d)):
            h = t.add(hubs[t.r.randrange(len(hubs))] if hubs else 0)
            t.leaves(h, d); hubs.append(h)
    for d in (1200, 2400, 4800, 9600):
        hang(d, int(n * (1 - bulk - small) / 4))
    for d in (12, 25, 50, 100, 200, 400):
        hang(d, int(n * small / 6))
    return attach_bulk(t, [hubs[0]], int(n * bulk)).adj


def hubpath(n, seed=1, d=1500, bulk=0.55):
    """hubs joined directly in a path."""
    t = T(seed); k = int(n * (1 - bulk) / d); h = [0]
    for i in range(k):
        if i:
            h.append(t.add(h[-1]))
        t.leaves(h[-1], d)
    return attach_bulk(t, [h[-1]], int(n * bulk)).adj


def shared(n, seed=1, d=1500, bulk=0.55, arity=1, order='chain', cluster=0):
    """hubs joined through shared middle nodes (forced sites).  arity = hubs per middle node - 1."""
    t = T(seed); k = int(n * (1 - bulk) / d)
    h = [0]; t.leaves(0, d - 300 if cluster else d)
    while len(h) < k:
        if order == 'chain':
            base = h[-1]
        elif order == 'star':
            base = h[0]
        else:
            base = h[t.r.randrange(len(h))]
        c = t.add(base)
        for _ in range(arity):
            x = t.add(c); t.leaves(x, d - 300 if len(h) < cluster else d + t.r.randrange(200)); h.append(x)
    return attach_bulk(t, [h[-1]], int(n * bulk)).adj


def near_hubs(n, seed=1, d=2000, leg=2, plainfrac=0.5, far=0.02):
    """non-leaves mostly next to hubs: each hub has many pendant paths of leg nodes."""
    t = T(seed); k = int(n * (1 - far) / d); prev = 0
    for i in range(k):
        h = t.add(prev); prev = h
        rich = int(d * (1 - plainfrac) / leg)
        for _ in range(rich):
            t.path(h, leg)
        t.leaves(h, int(d * plainfrac))
    return attach_bulk(t, [prev], int(n * far)).adj


def near_hubs_forced(n, seed=1, d=2000, arity=2, cluster=0):
    t = T(seed); h = [0]; k = n // (d + 10)
    def dress(v):
        dd = d - 600 if len(h) <= cluster else d + t.r.randrange(300)
        for _ in range(dd // 2):
            t.path(v, 2)
    dress(0)
    while len(h) < k:
        c = t.add(h[t.r.randrange(len(h))])
        for _ in range(arity):
            x = t.add(c); dress(x); h.append(x)
    return t.adj


def long_legs(n, seed=1, d=8000, leg=40, bulk=0.3, plain=1000):
    t = T(seed); k = max(1, int(n * (1 - bulk) / (plain + d // 10 * leg))); prev = 0
    for i in range(k):
        h = t.add(prev); prev = h
        for _ in range(d // 10):
            t.path(h, leg)
        t.leaves(h, plain)
    return attach_bulk(t, [prev], int(n * bulk)).adj


def random_hubs(n, seed=1, k=300, d=1500, maxd=4):
    """random bounded-degree tree with hubs put at random places."""
    t = T(seed); pool = t.bulk(0, n - k * d - k, maxd)
    for _ in range(k):
        h = t.add(pool[t.r.randrange(len(pool))]); t.leaves(h, d)
    return t.adj


def random_attach_hubs(n, seed=1, k=300, d=1500):
    """uniform attachment tree; hubs joined into it at many places."""
    t = T(seed)
    for i in range(1, n - k * d):
        t.add(t.r.randrange(i))
    for i in range(k):
        h = t.add(t.r.randrange(n - k * d)); t.leaves(h, d)
    return t.adj


def spines(n, seed=1, length=30000, pat=(1,), hubs=0, hubd=1200, shape='star'):
    """long caterpillar spines (a leaf-or-pair at spine nodes by pattern) joined at their ends: route C."""
    t = T(seed); prev = 0
    while len(t.adj) < n - hubs * hubd:
        spine = t.path(prev, length)
        for i, v in enumerate(spine):
            m = pat[i % len(pat)]
            if m == 1:
                t.add(v)
            elif m == 2:
                t.path(v, 2)
            if len(t.adj) >= n - hubs * hubd:
                break
        prev = spine[0] if shape == 'star' else spine[-1]
    for _ in range(hubs):
        h = t.add(t.r.randrange(len(t.adj))); t.leaves(h, hubd)
    return t.adj
