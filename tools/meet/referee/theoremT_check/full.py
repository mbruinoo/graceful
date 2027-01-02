"""Whole trees.  A core (one shape from the tables), random branches on it numbered as section 3 says,
the leaves forced by the core from a min-cost matching, then section 6 exactly as written to give
each pile exactly its size.  The finished labelling is tested from the tree's edges alone.
Also tests section 5: leaves can be dealt out only if, and (here) whenever, W has an even sum."""
import random, sys, collections
from core import *
import rows as R0

NAMES = {}

def each(which, hook):
    """run one of the enumerators of rows.py, calling hook(name, build, m) at every shape (the builders
    read the loop's variables, so they must be used while the loop stands there)"""
    R0.run = lambda name, build, results, m: hook(name, build, m)
    which({})

def shape(rng):
    which = rng.choice([R0.apart, R0.passing, R0.fork])
    if which not in NAMES:
        got = []
        each(which, lambda name, build, m: got.append(name))
        NAMES[which] = got
    while True:
        name = rng.choice(NAMES[which])
        if name[0] == "apart" and name[1] in ("P3", "P4") and name[5] == 1 and name[6] <= 1 and name[4] in (1, 2):
            continue                                  # the orientation that does not work
        return which, name

class Found(Exception):
    pass

def branches(c, rng, nbig):
    """hang branches on core nodes; section 3: pairs x, g-x; a single child gets half or stands free"""
    piles = {x for _, x, w in c.log if w.startswith("pile")}
    P = c.P
    def small_class(g):
        return min(g % P, -g % P) <= c.T + 60
    def sub(x, depth):                       # children below a new node x
        if depth > 2 or rng.random() < 0.55: return
        k = rng.choice([1, 1, 2, 2, 3])
        group(x, k, depth + 1)
    def group(g, k, depth):
        while k >= 2:
            a = c.free(); b = c.md(g - a)
            c.node(g, a); c.node(g, b); sub(a, depth); sub(b, depth); k -= 2
        if k:
            if small_class(g):
                a = c.free(); c.node(g, a)
            else:
                a = (g % P) * (P + 1) // 2 % P; c.node(g, a)
            sub(a, depth)
    m = c.m
    ends = [c.w(i) for i in range(m + 1)]
    corenodes = [x for x in c.nums if x not in piles and x not in ends]
    onQ = []
    for i, g in enumerate(ends):
        if rng.random() < 0.5: onQ.append(g)
    rng.shuffle(onQ)
    onQ.sort(key=lambda g: g > 0)
    while len(onQ) >= 2:                     # left-over children on Q two at a time: c at g, g-c at g2
        g, g2 = onQ.pop(), onQ.pop()
        x = c.free(); y = c.md(g - x)
        c.node(g, x); c.node(g2, y); sub(x, 1); sub(y, 1)
    if onQ:
        g = onQ.pop(); x = c.free(); c.node(g, x); sub(x, 1)
    for x in rng.sample(corenodes, min(nbig, len(corenodes))):
        group(x, rng.choice([1, 2, 3]), 1)

def deal(c, rng, a):
    """section 6: a = wanted sizes of the piles at 0, P, U. Returns {number: (pile, length)} or a reason."""
    P, M, U = c.P, c.M, c.U
    ml, mp = c.outlen, c.outpile
    leaf = {x: (mp[x], ml[x]) for x in range(1, M + 1) if mp[x] >= 0}
    cnt = collections.Counter(p for p, _ in leaf.values())
    plain = lambda x: leaf.get(x) == (0, x)
    need_u = a[2] - cnt[2]
    if need_u < 0: return "u too small"
    odd = need_u % 2
    if odd:
        h = (P + 1) // 2
        if U != 1 or P % 2 == 0: return "odd u, no gadget"
        if not (plain(h) and plain(h - 1)): return "middle taken"
        leaf[h] = (2, h - 1); leaf[h - 1] = (1, h); need_u -= 1
    free = [k for k in range(2, (P - 1) // 2 - 1) if plain(k) and plain(P - k)]
    runs = []
    for k in free:
        if runs and runs[-1][1] == k - 1: runs[-1][1] = k
        else: runs.append([k, k])
    runs.sort(key=lambda r: r[0] - r[1])
    for A, B in runs:
        if need_u == 0: break
        take = min(B - A, need_u // 2)            # stretch [A, A+take]
        if take == 0: continue
        B = A + take
        for x in list(range(A + 1, B + 1)) + list(range(P - B + 1, P - A + 1)):
            leaf[x] = (2, x - 1)
        leaf[A] = (1, P - A); leaf[P - B] = (1, B)
        need_u -= 2 * take
    if need_u: return "no room for u"
    cnt = collections.Counter(p for p, _ in leaf.values())
    need_p = a[1] - cnt[1]
    if need_p < 0: return "p too small"
    if need_p % 2:
        if P % 2: return "p parity"
        if not plain(P // 2): return "P/2 taken"
        leaf[P // 2] = (1, P // 2); need_p -= 1
    for k in range(2, (P - 1) // 2 + 1):
        if need_p == 0: break
        if 2 * k != P and plain(k) and plain(P - k):
            leaf[k] = (1, P - k); leaf[P - k] = (1, k); need_p -= 2
    if need_p: return "no room for p"
    return leaf

def verify(c, leaf, a):
    """the whole tree, from its edges alone"""
    N = c.M + c.m
    pos = [c.w(i) for i in range(c.m + 1)]
    lo = min(pos)
    edges = [(pos[i], pos[i + 1]) for i in range(c.m)] + [(p, x) for p, x, _ in c.log]
    pile = [0, c.P, c.U]
    edges += [(pile[k], x) for x, (k, _) in leaf.items()]
    nodes = {u for e in edges for u in e}
    labs = sorted(u - lo for u in nodes)
    assert len(edges) == N, ("edges", len(edges), N)
    assert labs == list(range(N + 1)), ("labels", len(labs), N + 1, sorted(set(range(N + 1)) - set(labs))[:8], lo, c.M, c.P, c.U, c.m)
    assert sorted(abs(u - w) for u, w in edges) == list(range(1, N + 1)), "lengths"
    got = collections.Counter(k for k, _ in leaf.values())
    assert [got[0], got[1], got[2]] == a, ("pile sizes", got, a)
    return True

def one(seed, P=None):
    rng = random.Random(seed)
    which, name = shape(rng)
    res = []
    def hook(n, build, m):
        if n == name:
            res.append(attempts(seed, rng, n, build, m, P)); raise Found
    try:
        each(which, hook)
    except Found:
        pass
    return res[0]

def attempts(seed, rng, name, build, m, P):
    P = P or rng.choice([200003, 200002, 200009])
    out = collections.Counter()
    for attempt in range(400):
        c = Core(m, P=P, rng=random.Random("%d %d" % (seed, attempt)))
        c.keep = True
        build(c)
        branches(c, random.Random("b %d %d" % (seed, attempt)), 6)
        if P % 2 == 0:
            pass
        res = c.feasible()
        if res != "ok":
            out["core " + res.split("(")[0]] += 1; continue
        N = c.M + c.m
        rest = c.m + 1 + len(c.log)
        leaves = N + 1 - rest
        au = c.count[2] + rng.randrange(3000, 60000)
        ap = c.count[1] + rng.randrange(3000, 60000)
        a = [leaves - au - ap, ap, au]
        # degrees in the whole tree
        deg = collections.Counter()
        pos = [c.w(i) for i in range(c.m + 1)]
        lo = min(pos)
        for i in range(c.m): deg[pos[i]] += 1; deg[pos[i + 1]] += 1
        for p, x, _ in c.log: deg[p] += 1; deg[x] += 1
        for g, k in ((0, a[0]), (c.P, a[1]), (c.U, a[2])): deg[g] += k
        lo = min(pos)
        even = sum(u - lo for u in deg if deg[u] % 2 == 0) % 2 == 0
        leaf = deal(c, rng, a)
        if isinstance(leaf, str):
            if even: out["even but " + leaf] += 1
            else: out["odd: refused"] += 1
            continue
        verify(c, leaf, a)
        assert even, "dealt out although W is odd"
        out["labelled"] += 1
        return name, out
    return name, out

if __name__ == "__main__":
    n0, n1 = int(sys.argv[1]), int(sys.argv[2])
    tot = collections.Counter(); bad = []
    import time; t0 = time.time(); done = 0
    for seed in range(n0, n1):
        if time.time() - t0 > 480: break
        name, out = one(seed)
        done += 1
        tot.update(out)
        if not out["labelled"]: bad.append((seed, name, dict(out)))
    print("trees", done, "labelled and verified", tot["labelled"], "not", len(bad))
    print("attempts by outcome", dict(tot))
    for b in bad[:12]: print(b)
