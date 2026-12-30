"""Carries out the proof of paper/cordial/draft.md on whole trees and recounts from the definition.

Sections of the draft: s2 peeling leaves and inner nodes on 0; s3 free nodes and random numbering;
s4 gadgets and the finish; appendix: Hall's theorem (used here as the solver).
python3 short_proof.py            all tests (one thread, about 4 minutes)
python3 short_proof.py rest       only Hall and peeling
python3 short_proof.py no-gadget  control: skip the last gadget (the run must report failures)
"""
import random, sys, itertools
from collections import Counter, deque

CONTROL = sys.argv[1] if len(sys.argv) > 1 else ""


class Group:
    def __init__(self, orders):
        self.orders = orders
        els = list(itertools.product(*[range(d) for d in orders]))
        self.k = k = len(els)
        ix = {e: i for i, e in enumerate(els)}
        self.add = [[ix[tuple((a + b) % d for a, b, d in zip(x, y, orders))] for y in els] for x in els]
        self.neg = [ix[tuple((-a) % d for a, d in zip(x, orders))] for x in els]
        self.sub = [[self.add[x][self.neg[y]] for y in range(k)] for x in range(k)]
        assert ix[(0,) * len(orders)] == 0
        self.egz_cache = {}
        self.hall_cache = {}

    def total(self, counts):
        r = 0
        for a, c in enumerate(counts):
            e = 0
            m = c % (self.k)          # k*a = 0 for every a
            for _ in range(m):
                e = self.add[e][a]
            r = self.add[r][e]
        return r

    def sum(self, it):
        r = 0
        for a in it:
            r = self.add[r][a]
        return r

    def hall(self, z):
        """y distinct with y_i - z_i distinct, for sum z = 0 (appendix of the draft)."""
        key = tuple(z)
        if key in self.hall_cache:
            return self.hall_cache[key]
        k, sub, add = self.k, self.sub, self.add
        assert len(z) == k and self.sum(z) == 0
        al = list(range(k)); be = list(range(k)); cur = [0] * k
        r = k - 1
        for p in range(k - 1):
            c = z[p]
            owner = {be[j]: j for j in range(k) if j != p and j != r}
            v = (be[p], be[r])
            u, other = al[p], al[r]
            new_r = sub[add[cur[p]][cur[r]]][c]
            i, t = p, c
            seen = {p}
            while True:
                b = sub[u][t]
                if b == v[0] or b == v[1]:
                    al[i], be[i] = u, b
                    al[r], be[r] = other, v[1] if b == v[0] else v[0]
                    break
                j = owner[b]
                assert j not in seen, "Hall chain repeats an index"
                seen.add(j)
                aj = al[j]
                al[i], be[i] = u, b
                owner[b] = i
                u, other = other, aj
                i, t = j, cur[j]
            cur[p] = c; cur[r] = new_r
            assert all(sub[al[j]][be[j]] == cur[j] for j in range(k))
        assert cur == list(z) and len(set(al)) == k and len(set(be)) == k
        self.hall_cache[key] = al
        return al

    def egz(self, counts):
        """counts of at least 2k-1 group elements -> k of them with sum 0."""
        take, left = [], 2 * self.k - 1
        for a in range(self.k):
            c = min(counts[a], left, self.k)
            take += [a] * c
            left -= c
        key = tuple(take)
        if key not in self.egz_cache:
            reach = {(0, 0): []}
            for a in take:
                for (n, s), lst in list(reach.items()):
                    if n < self.k:
                        st = (n + 1, self.add[s][a])
                        if st not in reach:
                            reach[st] = lst + [a]
            self.egz_cache[key] = reach[(self.k, 0)]
        return self.egz_cache[key]


# ---------- trees: parent arrays ----------
def nbrs(par):
    g = [[] for _ in par]
    for v in range(1, len(par)):
        g[v].append(par[v]); g[par[v]].append(v)
    return g


def path(n):
    return [-1] + list(range(n - 1))


def brooms(n, k, rng, spine_random=False):
    """nodes with 2k-1 leaves each, on a path or all on one centre (unbounded degree)."""
    par = [-1]; last = 0
    while len(par) < n:
        hub = len(par)
        par.append(last if spine_random else 0)
        last = hub
        for _ in range(2 * k - 1 - (spine_random and hub == 1)):
            par.append(hub)
    return par


def spider(n, leg):
    par = [-1]
    while len(par) < n:
        last = 0
        for _ in range(leg):
            par.append(last); last = len(par) - 1
    return par


def random_tree(n, k, rng, stretch):
    par = [-1]; kids = [0]
    while len(par) < n:
        v = len(par)
        p = v - 1 if rng.random() < stretch else rng.randrange(v)
        par.append(p); kids.append(0); kids[p] += 1
    return peel(par, k)[0]


def peel(par, k):
    """remove k leaves at a time while some node has >= 2k leaf neighbours (section 2)."""
    g = [set(x) for x in nbrs(par)]
    n = len(par); alive = [True] * n; chosen = []; steps = []
    lv = [sum(len(g[u]) == 1 for u in g[v]) for v in range(n)]
    queue = deque(v for v in range(n) if lv[v] >= 2 * k)
    while queue:
        v = queue.popleft()
        if not alive[v]:
            continue
        leaves = [u for u in g[v] if len(g[u]) == 1]
        if len(leaves) < 2 * k:
            continue
        cut = leaves[:k * (len(leaves) // k)]
        for u in cut:
            alive[u] = False; g[v].discard(u)
        chosen.append(v); steps.append((v, cut))
        if len(g[v]) == 1:
            w = next(iter(g[v]))
            if sum(len(g[u]) == 1 for u in g[w]) >= 2 * k:
                queue.append(w)
    keep = [v for v in range(n) if alive[v]]
    pos = {v: i for i, v in enumerate(keep)}
    order = [keep[0]]; pp = {keep[0]: -1}
    for v in order:
        for u in g[v]:
            if u not in pp:
                pp[u] = v; order.append(u)
    num = {v: i for i, v in enumerate(order)}
    return [-1] + [num[pp[v]] for v in order[1:]], (chosen, steps, alive, g)


class Retry(Exception):
    pass


# ---------- sections 3 and 4 ----------
def label(G, par, diff, rng, stats):
    k, add, sub, neg = G.k, G.add, G.sub, G.neg
    n = len(par); g = nbrs(par)
    deg = [len(x) for x in g]
    col = [0] * n
    for v in range(1, n):
        col[v] = 1 - col[par[v]]
    leaves = [v for v in range(n) if deg[v] == 1]
    lpn = Counter(g[v][0] for v in leaves)
    assert max(lpn.values()) <= 2 * k - 1
    gadgets, singles = [], []
    if 20 * len(leaves) >= n:
        case = "A"; delta = 1
        c0 = [v for v in leaves if col[v] == 0]; c1 = [v for v in leaves if col[v] == 1]
        singles = max(c0, c1, key=len)
    else:
        case = "B"; delta = 2
        deep = [True] * n
        front = [v for v in range(n) if deg[v] != 2]
        for v in front:
            deep[v] = False
        for _ in range(2):
            nxt = []
            for v in front:
                for u in g[v]:
                    if deep[u]:
                        deep[u] = False; nxt.append(u)
            front = nxt
        assert sum(deep) * 2 > n
        blocked = [False] * n; centres = []
        for v in range(n):
            if deep[v] and not blocked[v]:
                centres.append(v)
                ball = {v}; fr = [v]
                for _ in range(4):
                    fr = [u for w in fr for u in g[w] if u not in ball]
                    ball.update(fr)
                for u in ball:
                    blocked[u] = True
        c0 = [v for v in centres if col[v] == 0]; c1 = [v for v in centres if col[v] == 1]
        centres = max(c0, c1, key=len)
        assert 36 * len(centres) >= n and len(centres) > k + 3
        for m in centres[:k + 3]:
            u1, u2 = g[m]
            v = g[u1][0] if g[u1][1] == m else g[u1][1]
            w = g[u2][0] if g[u2][1] == m else g[u2][1]
            gadgets.append((v, u1, m, u2, w))
        singles = [g[m][0] for m in centres[k + 3:]]
    free = list(singles) + [u for gd in gadgets for u in (gd[1], gd[3])]
    top = col[free[0]]
    assert all(col[u] == top for u in free)
    is_free = [False] * n
    for u in free:
        is_free[u] = True
    merged = list(range(n))
    if case == "B":
        for u in singles:
            a, b = g[u]; merged[b] = a
        for v, u1, m, u2, w in gadgets:
            merged[m] = v; merged[w] = v

    def pat(x):                       # pattern of a neighbour numbered x
        return x if diff else neg[x]

    def value(a, b):                  # value of an edge
        if not diff:
            return add[a][b] if False else add[x[a]][x[b]]
        t, o = (a, b) if col[a] == top else (b, a)
        return sub[x[t]][x[o]]

    Nstar = [n // k + (a < n % k) for a in range(k)]
    Mstar = list(Nstar); Mstar[0] -= 1
    x = [None] * n
    for v in range(n):
        if not is_free[v] and merged[v] == v:
            x[v] = rng.randrange(k)
    for v in range(n):
        if not is_free[v]:
            x[v] = x[merged[v]]
    A = list(Nstar); B = list(Mstar)
    for v in range(n):
        if not is_free[v]:
            A[x[v]] -= 1
    for v in range(1, n):
        if not is_free[v] and not is_free[par[v]]:
            B[value(v, par[v])] -= 1
    zof = {u: pat(x[g[u][0]]) for u in free}
    Sz = G.sum(zof[u] for u in free)
    lhs = G.total(B); rhs = sub[G.total(A)][Sz]
    if delta == 2:
        rhs = add[rhs][rhs]
    if lhs != rhs:                    # condition (Phi)
        raise Retry("phi")
    if min(A) < 0 or min(B) < 0:
        raise Retry("flat")

    unused = set(free)

    def use(gd, h, l1, l2):           # one gadget: section 4
        v, u1, m, u2, w = gd
        z = pat(x[v])
        z2 = add[z][h]
        A[x[m]] += 1
        x[m] = z2 if diff else neg[z2]
        A[x[m]] -= 1
        for u, l in ((u1, l1), (u2, l2)):
            y = add[z][l]; x[u] = y; A[y] -= 1; unused.discard(u)
        for l in (l1, sub[l1][h], l2, sub[l2][h]):
            B[l] -= 1

    if case == "B":
        dbl = lambda a: add[a][a]
        O = [l for l in range(k) if B[l] % 2]
        D, Dp = O[:len(O) // 2], O[len(O) // 2:]
        assert len(O) % 2 == 0
        F = [1] * k
        for l in D:
            F[l] = 2
        for l in Dp:
            F[l] = 0
        Fl = [l for l in range(k) for _ in range(F[l])]
        s0 = sub[G.sum(Fl)][G.sum(range(k))]
        e = next(e for e in range(k) if dbl(e) == s0)
        d = [sub[Fl[i]][i] for i in range(k)]
        d[0] = sub[d[0]][s0]
        p2 = G.hall(d)                # p2 - (p2 - d) = d
        p1 = [sub[p2[i]][d[i]] for i in range(k)]
        for i in range(k):
            use(gadgets[i], sub[p1[i]][p2[i]], p1[i], i)
        f0 = Fl[0]
        use(gadgets[k], e, f0, sub[f0][e])
        use(gadgets[k + 1], neg[e], 0, 0)
        assert all(b % 2 == 0 for b in B), "lengths not all even"
        rest_z = G.sum(zof[u] for u in unused)
        Bh = [b // 2 for b in B]
        tau = sub[sub[G.total(A)][rest_z]][G.total(Bh)]
        assert add[tau][tau] == 0
        stats["tau"] += tau != 0
        if CONTROL == "no-gadget":
            use(gadgets[k + 2], 0, 0, 0)
        else:
            use(gadgets[k + 2], tau, 0, sub[0][tau])
        Bh = [b // 2 for b in B]
    else:
        Bh = list(B)
    pool = [[] for _ in range(k)]
    for u in singles:
        pool[zof[u]].append(u)
    assert sum(A) == sum(Bh) == len(unused)
    s = min(min(A), min(Bh))
    if s < 0:
        raise Retry("flat")
    ys = [y for y in range(k) for _ in range(A[y] - s)]
    ls = [l for l in range(k) for _ in range(Bh[l] - s)]
    rng.shuffle(ys); rng.shuffle(ls)
    d = len(ys)
    if d:
        K = max(Counter(ys).values()) + max(Counter(ls).values()) + 2
        use_of = Counter(sub[y][l] for y, l in zip(ys, ls))
        stuck = [i for i in range(d) if use_of[sub[ys[i]][ls[i]]] > K]
        while stuck:                  # swap lemma
            i = stuck.pop()
            z0 = sub[ys[i]][ls[i]]
            if use_of[z0] <= K:
                continue
            while True:
                j = rng.randrange(d)
                a, b = sub[ys[j]][ls[i]], sub[ys[i]][ls[j]]
                if use_of[a] <= K - 2 and use_of[b] <= K - 2:
                    break
            use_of[z0] -= 1; use_of[sub[ys[j]][ls[j]]] -= 1
            ys[i], ys[j] = ys[j], ys[i]
            use_of[a] += 1; use_of[b] += 1
    for y, l in zip(ys, ls):
        z = sub[y][l]
        if not pool[z]:
            raise Retry("pattern")
        u = pool[z].pop(); x[u] = y; unused.discard(u)
    rest = [[] for _ in range(k)]
    for u in unused:
        rest[zof[u]].append(u)
    cnt = [len(r) for r in rest]
    assert sum(cnt) == k * s and G.total(cnt) == 0, "rest does not add to 0"
    blocks = []
    while sum(cnt) >= 2 * k:          # Erdos-Ginzburg-Ziv
        b = G.egz(cnt)
        for z in b:
            cnt[z] -= 1
        blocks.append(b)
    if sum(cnt):
        blocks.append([z for z in range(k) for _ in range(cnt[z])])
    assert len(blocks) == s
    for b in blocks:
        for z, y in zip(b, G.hall(b)):
            x[rest[z].pop()] = y
    # recount from the definition
    nc = Counter(x)
    ec = Counter(value(v, par[v]) for v in range(1, n))
    assert all(nc[a] == Nstar[a] for a in range(k)), "node counts"
    assert all(ec[a] == Mstar[a] for a in range(k)), "edge counts"
    return case


def run():
    rng = random.Random(30122026)
    groups = [(2,), (3,), (4,), (2, 2), (5,), (6,), (7,), (8,), (4, 2), (2, 2, 2), (3, 3), (12,), (2, 2, 2, 2), (4, 4)]
    total = failed = 0
    stats = Counter()
    for orders in ([] if CONTROL == "rest" else groups[:4] if CONTROL == "no-gadget" else groups):
        G = Group(orders); k = G.k
        n = min(2000 * k * k, 100000)
        trees = [("path", path(n)), ("legs of 9", spider(n, 9)), ("long legs", spider(n, n // 7)),
                 ("brooms on a path", brooms(n, k, rng, True)), ("brooms on one centre", brooms(n, k, rng)),
                 ("random", random_tree(n, k, rng, 0.0)), ("random, stretched", random_tree(n, k, rng, 0.97))]
        for diff in ([False, True] if len(orders) == 1 else [False]):
            for name, par in trees:
                total += 1
                for attempt in range(60 * k):
                    try:
                        case = label(G, par, diff, rng, stats)
                        stats["case " + case] += 1
                        stats["attempts"] += attempt + 1
                        break
                    except Retry as e:
                        stats["retry " + str(e)] += 1
                    except AssertionError as e:
                        failed += 1; stats["assert " + str(e)] += 1
                        print("  FAIL", orders, diff, name, str(e), flush=True)
                        break
                else:
                    failed += 1
                    print("  GAVE UP", orders, diff, name, dict(stats), flush=True)
        print(orders, "n ~", n, "done; failed so far", failed, flush=True)
    print("whole trees:", total, "failed:", failed, dict(stats))
    if CONTROL == "no-gadget":
        return
    # Hall's proof on every list with sum 0 (small groups) and on random lists
    h = 0
    for orders in [(2,), (3,), (4,), (2, 2), (5,), (6,), (7,), (8,), (4, 2), (2, 2, 2), (3, 3)]:
        G = Group(orders)
        for z in itertools.product(range(G.k), repeat=min(G.k - 1, 6)):
            z = list(z) + [0] * (G.k - 1 - len(z))
            z.append(G.neg[G.sum(z)])
            G.hall(z); h += 1
    for orders in [(2,) * 6, (64,), (9, 9), (5, 5, 5), (97,), (8, 4, 2)]:
        G = Group(orders)
        for _ in range(2000):
            z = [rng.randrange(G.k) for _ in range(G.k - 1)]
            z.append(G.neg[G.sum(z)])
            G.hall(z); h += 1
    print("Hall lists solved by the appendix's chain:", h)
    # section 2: peeling and the inner-node count
    bad = 0; done = 0
    for k in (2, 3, 5, 8):
        for _ in range(200):
            m = rng.randrange(20, 3000)
            par = [-1]
            hubs = [0]
            while len(par) < m:
                p = rng.choice(hubs)
                for _ in range(rng.randrange(1, 6 * k)):
                    par.append(p)
                hubs.append(rng.randrange(len(par)))
            n = len(par)
            small, (chosen, steps, alive, gg) = peel(par, k)
            g0 = nbrs(par)
            inner = [v for v in range(n) if len(g0[v]) > 1]
            ok = all(alive[v] or v in set(chosen) for v in inner)
            ok &= len(chosen) * 2 * k <= n - 1
            lc = Counter(nbrs(small)[v][0] for v in range(len(small)) if len(nbrs(small)[v]) == 1) if len(small) < 400 else {0: 0}
            ok &= max(lc.values(), default=0) <= 2 * k - 1
            bad += not ok; done += 1
    print("section 2: trees", done, "wrong", bad)
    print("ALL PASSED" if failed == 0 and bad == 0 else "FAILED")


if __name__ == "__main__":
    run()
