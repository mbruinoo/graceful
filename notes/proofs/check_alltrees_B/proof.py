"""Sections 1, 2, 3 of the proof, on random trees, from the definitions."""
import math, random
from collections import Counter
from common import *

def random_tree(n, inner):
    """a tree with n nodes and at most `inner` inner nodes."""
    i = random.randint(1, max(1, min(inner, n - 2)))
    edges = [(v, random.randrange(v)) for v in range(1, i)]
    edges += [(v, random.randrange(i)) for v in range(i, n)]
    return edges

def number_sums(g, n, edges):
    col, adj = colours(n, edges)
    inner = [v for v in range(n) if len(adj[v]) > 1]
    N = wanted(n, g.k)
    N[0] -= len(inner); assert N[0] >= 0
    pool = [a for a in range(g.k) for _ in range(N[a])]
    random.shuffle(pool)
    x = [0] * n
    for v in range(n):
        if len(adj[v]) == 1: x[v] = pool.pop()
    assert not pool
    return x

def number_diff(k, n, edges, spoil=False):
    col, adj = colours(n, edges)
    leaves = [v for v in range(n) if len(adj[v]) == 1]
    if sum(col[v] == 0 for v in leaves) * 2 < len(leaves):
        col = [1 - c for c in col]
    top = [v for v in leaves if col[v] == 0]; bot = [v for v in leaves if col[v] == 1]
    N = wanted(n, k); N[0] -= n - len(leaves)
    assert N[0] >= 0
    s = n // k
    b = len(bot); lab = []
    if b % 2:
        assert N[0] >= 1; lab.append(0); N[0] -= 1; b -= 1
    for y in range(1, (k + 1) // 2):
        z = k - y
        take = min(s, b // 2)
        lab += [y] * take + [z] * take; N[y] -= take; N[z] -= take; b -= 2 * take
    if k % 2 == 0:
        take = min(s - s % 2, b)
        lab += [k // 2] * take; N[k // 2] -= take; b -= take
    assert b == 0, "no room on the bottom leaves"
    assert min(N) >= 0
    rest = [a for a in range(k) for _ in range(N[a])]
    if spoil:                                   # control: one bottom number traded with a top number
        i = next((i for i in range(len(lab)) if 2 * lab[i] % k), None)
        j = next((j for j in range(len(rest)) if i is not None and rest[j] not in (lab[i], (-lab[i]) % k)), None)
        if j is None: return None
        lab[i], rest[j] = rest[j], lab[i]
    x = [0] * n
    for v, a in zip(bot, lab): x[v] = a
    assert len(rest) == len(top)
    for v, a in zip(top, rest): x[v] = a
    return x, col

def section2():
    cnt = 0
    for ds in [(2,), (3,), (4,), (7,), (2, 2), (2, 4), (3, 3), (2, 2, 2), (9, 3), (5, 5)]:
        g = G(ds); k = g.k
        for _ in range(150):
            n = random.randint(6 * k, 14 * k)
            e = random_tree(n, n // k - 3)
            assert cordial(g, e, number_sums(g, n, e)); cnt += 1
    print("sums: %d trees right" % cnt)
    cnt = spoiled = 0
    for k in range(2, 16):
        for trial in range(150):
            n = 6 * k if trial < 30 else random.randint(6 * k, 14 * k)
            e = random_tree(n, max(1, n // k - 3))
            if sum(1 for c in Counter(v for ed in e for v in ed).values() if c > 1) > n / k - 3: continue
            x, col = number_diff(k, n, e)
            assert gracious(k, e, x, col), (k, n); cnt += 1
            if k >= 3:
                r = number_diff(k, n, e, spoil=True)
                if r: assert not gracious(k, e, r[0], r[1]); spoiled += 1
    print("differences: %d trees right; control (symmetry broken): %d of %d fail" % (cnt, spoiled, spoiled))
    # worst case for the room: every leaf-pair budget, b = floor(n/2)
    c = 0
    for k in range(3, 200):
        for n in range(6 * k, 10 * k):
            s = n // k
            room = 2 * s * ((k - 1) // 2) + (s - s % 2 if k % 2 == 0 else 0)
            assert room >= n // 2 - (n // 2) % 2; c += 1
    print("room for the bottom leaves: %d pairs (k, n) right" % c)
    g = G((3,)); n, e = caterpillar([10, 10])
    x = number_sums(g, n, e); x2 = [1 if v < 2 else x[v] for v in range(n)]
    assert not cordial(g, e, x2)
    print("control: spine on 1 is not cordial")

def section1():
    cnt = 0
    for ds in [(2,), (3,), (4,), (2, 2), (2, 3), (3, 3)]:
        g = G(ds); k = g.k
        for _ in range(100):
            n = random.randint(1, 3 * k)
            e = [(v, random.randrange(v)) for v in range(1, n)]
            for _t in range(3000):
                x = [a % k for a in range(n)]; random.shuffle(x)
                if cordial(g, e, x): break
            else: continue
            v = random.randrange(n)
            assert cordial(g, e + [(v, n + j) for j in range(k)], x + list(range(k))); cnt += 1
    print("section 1, sums: %d extensions right" % cnt)
    cnt = 0
    for k in range(2, 7):
        for _ in range(100):
            n = random.randint(1, 8)
            e = [(v, random.randrange(v)) for v in range(1, n)]
            col, _a = colours(n, e)
            for _t in range(5000):
                x = [a % k for a in range(n)]; random.shuffle(x)
                if gracious(k, e, x, col): break
            else: continue
            v = random.randrange(n)
            e2 = e + [(v, n + j) for j in range(k)]
            assert gracious(k, e2, x + list(range(k)), col + [1 - col[v]] * k); cnt += 1
    print("section 1, differences: %d extensions right" % cnt)

def peel(n, edges, k, C, K, rng):
    """section 3: while more than K edges, take k at a time at a node with > m/C leaves. C, K by hand."""
    adj = [set() for _ in range(n)]
    for a, b in edges: adj[a].add(b); adj[b].add(a)
    alive = [True] * n; m = n - 1; chosen = set(); rounds = 0
    nleaf = [sum(len(adj[w]) == 1 for w in adj[v]) for v in range(n)]
    while m > K:
        cand = [v for v in range(n) if alive[v] and nleaf[v] > m / C]
        if not cand: break
        v = rng.choice(cand)
        ls = [w for w in adj[v] if len(adj[w]) == 1]
        take = len(ls) // k * k
        rng.shuffle(ls)
        before = m
        for w in ls[:take]:
            adj[v].remove(w); adj[w].clear(); alive[w] = False; m -= 1
        assert before - m >= before / (2 * C) if before / C > 2 * k else True
        chosen.add(v); rounds += 1
        nleaf = [sum(len(adj[w]) == 1 for w in adj[u]) if alive[u] else 0 for u in range(n)]
    return alive, m, chosen, rounds

def grow(rng, target, bunch):
    """many bunches hung one after another; often on a node hung in the last bunch."""
    edges = []; n = 1; last = [0]
    while n < target:
        r = rng.random()
        v = rng.choice(last) if r < 0.7 else rng.randrange(n)
        sz = max(1, int(bunch(n)))
        last = list(range(n, n + sz)); edges += [(v, w) for w in last]; n += sz
    return n, edges

def section3():
    rng = random.Random(5)
    runs = stopped = 0
    for k in (2, 3, 4):
        for C in (3, 6, 12):
            K = max(2 * k * C, 40)
            for _ in range(12):
                n, e = grow(rng, (2 * k + 2) * K + rng.randint(1, 800), lambda s: rng.uniform(.5, 2.5) * s / C + 2 * k)
                alive, m, chosen, rounds = peel(n, e, k, C, K, rng)
                if m > K: stopped += 1; continue
                _c, adj = colours(n, e)
                inner = [v for v in range(n) if len(adj[v]) > 1]
                assert all(alive[v] or v in chosen for v in inner)
                assert rounds <= 1 + 2 * C * math.log((n - 1) / K)
                assert len(inner) <= K + 1 + rounds and len(inner) <= n / k - 3, (len(inner), n)
                g = G((k,)); assert cordial(g, e, number_sums(g, n, e))
                x, col = number_diff(k, n, e); assert gracious(k, e, x, col)
                runs += 1
    assert runs >= 40
    print("section 3: %d trees peeled to K edges, inner nodes accounted for and bound holds (%d stopped early: the (S) case)" % (runs, stopped))
    # control: K far below 2kC
    broke = tot = 0
    for _ in range(20):
        k, C, K = 4, 30, 8
        n, e = grow(rng, (2 * k + 2) * K + 60, lambda s: 1 if rng.random() < .8 else 2)
        _c, adj = colours(n, e)
        tot += 1; broke += sum(len(a) > 1 for a in adj) > n / k - 3
    assert broke > 0
    print("control: without K >= 2kC and large bunches the bound n/k-3 breaks, %d of %d" % (broke, tot))

def inequality():
    c = 0
    for k in list(range(2, 2000)) + [10**6, 10**12]:
        for g in (1, max(1, int(math.log2(k)))):
            C = 144 * k * math.log(8 * k * k)
            K = max(5e4 * k * math.log(32 * k * k), 576 * g * k * math.log(16 * g * k * k), 2 * k * C)
            for t in (2 * k + 2, 2 * k + 3, 10 * k, 10 * k * k):
                m = math.ceil(t * K)
                J = 1 + 2 * C * math.log(m / K)
                assert K + 1 + J <= (m + 1) / k - 3, (k, t); c += 1
    print("inequality of section 3 with the real constants: %d cases right" % c)
    k = 4; C = 144 * k * math.log(8 * k * k); K = 5e4 * k * math.log(32 * k * k); t = k
    assert not K + 2 + 2 * C * math.log(t) <= t * K / k - 3
    print("control: t = k is too small")
    print("(2k+2)K: k=4 %.4g, k=8 %.4g" % (10 * 5e4 * 4 * math.log(512), 18 * 5e4 * 8 * math.log(2048)))

if __name__ == "__main__":
    random.seed(1)
    section1(); section2(); section3(); inequality()
