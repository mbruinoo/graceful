"""Runs the construction of SMALLER.md (cyclic groups, differences and sums) on whole trees and recounts.
A tree is its core (the non-leaf nodes, parent[r] < r) and t[r], the number of leaves at core node r.
python3 check_inner.py        (about two minutes; SEED=n for other trees)"""
import os, sys, random
from collections import Counter, defaultdict
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "gracious"))
from check_hall import hall, zero_block

def blocks(items, k, rng, memo):
    """items = [z, ...] of length = 0 mod k, sum 0: yields lists of (z, y), y and y - z each once"""
    pool = items[:]; rng.shuffle(pool); held = []
    while pool or held:
        while pool and len(held) < 2 * k - 1: held.append(pool.pop())
        if len(held) >= 2 * k - 1:
            bl, held = zero_block([(j, z) for j, z in enumerate(held)], k)
            zs = [z for _, z in bl]; held = [z for _, z in held]
        else: zs, held = held, []
        assert len(zs) == k and sum(zs) % k == 0
        key = tuple(sorted(zs))
        if key not in memo: memo[key] = hall(list(key), k, rng)
        yield list(zip(key, memo[key]))

def swap_until(ys, ls, cap, k, rng, free=None):
    """reorder ys (positions in free) until the pattern y - l = z is used at most cap[z] times"""
    free = list(range(len(ys))) if free is None else free
    use = Counter((y - l) % k for y, l in zip(ys, ls))
    at = defaultdict(set)
    for p in free: at[(ys[p] - ls[p]) % k].add(p)
    over = [z for z in use if use[z] > cap[z]]; tries = 0
    while over:
        z = over[-1]
        if use[z] <= cap[z]: over.pop(); continue
        p = next(iter(at[z]))
        while True:
            tries += 1; assert tries < 10 ** 6, "swaps stuck"
            q = rng.choice(free)
            a, b = (ys[q] - ls[p]) % k, (ys[p] - ls[q]) % k
            if use[a] + (a == b) < cap[a] and use[b] < cap[b]: break
        for r in (p, q):
            w = (ys[r] - ls[r]) % k; use[w] -= 1; at[w].discard(r)
        ys[p], ys[q] = ys[q], ys[p]
        for r in (p, q):
            w = (ys[r] - ls[r]) % k; use[w] += 1; at[w].add(r)

def label(parent, t, k, rng, sums=False, control=False):
    i = len(parent); leaves = sum(t); n = i + leaves
    adj = [[] for _ in range(i)]
    for r in range(1, i): adj[r].append(parent[r]); adj[parent[r]].append(r)
    col = [0] * i
    for r in range(1, i): col[r] = 1 - col[parent[r]]
    tn = [len(range(a, n, k)) for a in range(k)]; tl = [len(range(l or k, n, k)) for l in range(k)]
    if sums:                                        # counts for A-cordial: one 0 fewer on the edges
        tn = [(n + k - 1 - a) // k for a in range(k)]; tl = tn[:]; tl[0] -= 1
    bear = [r for r in range(i) if t[r]]; case = "A" if len(bear) > i / 20 else "B"
    sg = -1 if sums else 1                          # z = sg * (number of the neighbour)
    sigma = k * (k - 1) // 2 % k
    gad, merged, shift = [], {}, [0] * i            # free nodes with two neighbours
    if case == "A":
        topcol = 0
        if not sums:                                # colour of the leaves of the commoner bearers
            topcol = 1 - max((0, 1), key=lambda c: sum(col[r] == c for r in bear))
    else:
        topcol = 1 - col[bear[0]]
        X = {r for r in range(i) if t[r] or len(adj[r]) != 2}
        good = [r for r in range(i) if r not in X and not any(w in X for w in adj[r]) and (sums or col[r] == topcol)]
        used = set()
        for u in good:
            nb = {u, *adj[u]}
            if not nb & used: used |= nb; gad.append(u)
    if not sums and topcol == 1: col = [1 - c for c in col]; topcol = 0    # colour 0 is "top" from here on
    isgad = set(gad); q = len(gad)
    n1 = k * max(1, q // (4 * k)) if case == "B" else 0
    for j, u in enumerate(gad):
        v, w = adj[u]; h = int(j < n1)
        merged[w] = v; shift[w] = sg * h            # x(w) = x(v) + sg*h
        merged.setdefault(v, v)
    cls = {adj[u][0]: int(j < n1) for j, u in enumerate(gad)}
    rep = [merged.get(r, r) for r in range(i)]
    # leaves kept in the core ("spare") and leaves finished in blocks, by colour of the leaf
    colours = (0,) if sums else (0, 1)
    lcol = lambda r: 0 if sums else 1 - col[r]
    per = k if case == "A" else 2 * k
    spare = Counter()
    for c in colours:
        ps = [r for r in bear if lcol(r) == c]; total = sum(t[r] for r in ps)
        if case == "A" and (sums or c == topcol): continue
        want = total % per
        if case == "B" and (sums or c == topcol) and want == 0: want = per
        for r in ps:
            d = min(want, t[r]); spare[r] += d; want -= d
    E = [r for r in bear for _ in range(spare[r])]  # parent of each spare leaf
    topped = (lambda r: True) if sums else (lambda r: lcol(r) == topcol)
    val = lambda a, xa, xb: (xa + xb) % k if sums else ((xa - xb) if col[a] == 0 else (xb - xa)) % k
    leafval = lambda r, y, xr: (y + xr) % k if sums else ((y - xr) if lcol(r) == 0 else (xr - y)) % k
    S = sum(a * tn[a] for a in range(k)) % k
    nodes = [r for r in range(i) if r not in isgad]
    free_nodes = [r for r in nodes if rep[r] == r]
    J = [r for r in bear if topped(r)]
    for attempt in range(40 * k ** 3):
        x = [None] * i
        for r in free_nodes: x[r] = rng.randrange(k)
        for r in nodes: x[r] = (x[rep[r]] + shift[r]) % k
        xe = [rng.randrange(k) for _ in E]
        ok = True
        for c in colours:                           # conditions: the block leaves of each colour sum to 0
            if case == "A" and (sums or c == topcol): continue
            if sum((t[r] - spare[r]) * x[r] for r in bear if lcol(r) == c) % k: ok = False
        if not ok: continue
        N, M = tn[:], tl[:]
        for r in nodes: N[x[r]] -= 1
        for r in range(1, i):
            p = parent[r]
            if r not in isgad and p not in isgad: M[val(r, x[r], x[p])] -= 1
        for r, y in zip(E, xe): N[y] -= 1; M[leafval(r, y, x[r])] -= 1
        for c in colours:
            if case == "A" and (sums or c == topcol): continue
            blocksc = sum(t[r] - spare[r] for r in bear if lcol(r) == c) // k
            for a in range(k): N[a] -= blocksc; M[a] -= blocksc
        sN = sum(a * N[a] for a in range(k)); sM = sum(a * M[a] for a in range(k))
        if case == "A":
            if bool((sum(t[r] * sg * x[r] for r in J) - sN + sM) % k) != control: continue
            have = Counter(sg * x[r] % k for r in J)
            off = 0
        else:
            zs = [sg * x[adj[u][0]] % k for u in gad]
            if bool((2 * sum(zs) - 2 * sN + sM) % k) != control: continue
            have = Counter((z, int(j < n1)) for j, z in enumerate(zs))
            off = 6
        dlt = 1 if case == "A" else 2
        s = min(min(N), min(M) // dlt) - off
        if s < 0: continue
        a = [N[v] - s for v in range(k)]; b = [M[l] - dlt * s for l in range(k)]
        break
    else: raise AssertionError("no numbering of the core")
    xl = defaultdict(list)                          # numbers of the leaves at r
    for r, y in zip(E, xe): xl[r].append(y)
    memo = {}
    if case == "A":
        ys = [v for v in range(k) for _ in range(a[v])]; ls = [l for l in range(k) for _ in range(b[l])]
        rng.shuffle(ys)
        swap_until(ys, ls, have, k, rng)
        left = {r: t[r] - spare[r] for r in bear}
        bucket = defaultdict(list)
        for r in J: bucket[sg * x[r] % k].append(r)
        for y, l in zip(ys, ls):
            r = bucket[(y - l) % k].pop(); xl[r].append(y); left[r] -= 1
    else:
        left = {r: t[r] - spare[r] for r in bear}
        zs_of = Counter()
        join, pr = [], 0
        for j in range(k - 1):
            pr ^= b[j] & 1
            if pr: join.append(j)
        S1 = sum(z for j, z in enumerate(zs) if j < n1) % k; Sz = sum(zs) % k
        for m in range(k, 3 * k):
            if (len(join) + 2 * m - n1) % k: continue
            ones = [(j + 1) % k for j in join] + [(u % k + 1) % k for u in range(m) for _ in (0, 1)]
            rem = b[:]
            for top in ones: rem[top] -= 1; rem[(top - 1) % k] -= 1
            assert min(rem) >= 0 and all(v % 2 == 0 for v in rem), "not enough excess"
            zeros = [l for l in range(k) for _ in range(rem[l] // 2)]
            if (sum(v * a[v] for v in range(k)) - sum(ones) - sum(zeros) - Sz) % k == 0: break
        else: raise AssertionError("no number of moves")
        avail = a[:]
        y1 = [v for v in range(k) for _ in range(min(5, avail[v]))]; rng.shuffle(y1); y1 = y1[:len(ones) - 1]
        for v in y1: avail[v] -= 1
        last = (S1 - sum(y1) + sum(ones)) % k
        assert avail[last] > 0; avail[last] -= 1; y1.append(last)
        y0 = [v for v in range(k) for _ in range(avail[v])]; rng.shuffle(y0)
        cap1 = Counter({z: have[z, 1] for z in range(k)}); cap0 = Counter({z: have[z, 0] for z in range(k)})
        swap_until(y1, ones, cap1, k, rng); swap_until(y0, zeros, cap0, k, rng)
        pool = defaultdict(list)
        for j, u in enumerate(gad): pool[zs[j], int(j < n1)].append(u)
        xg = {}
        for h, ys, tops in ((1, y1, ones), (0, y0, zeros)):
            for y, top in zip(ys, tops): xg[pool[(y - top) % k, h].pop()] = y
        for h in (0, 1):
            us = defaultdict(list)
            for (z, hh), l in pool.items():
                if hh == h: us[z] += l
            for bl in blocks([z for z in us for _ in us[z]], k, rng, memo):
                for z, y in bl: xg[us[z].pop()] = y
        assert len(xg) == q
    for c in colours:                               # the leaves still without a number, in blocks
        ps = defaultdict(list)
        for r in bear:
            if lcol(r) == c: ps[sg * x[r] % k] += [r] * left[r]
        for bl in blocks([z for z in ps for _ in ps[z]], k, rng, memo):
            for z, y in bl: xl[ps[z].pop()].append(y)
    # recount the whole tree from the definition
    for u in gad: x[u] = xg[u]
    cn, cl = Counter(x), Counter(val(r, x[r], x[parent[r]]) for r in range(1, i))
    for r in bear:
        assert len(xl[r]) == t[r]
        for y in xl[r]: cn[y] += 1; cl[leafval(r, y, x[r])] += 1
    assert all(cn[a] == tn[a] and cl[a] == tl[a] for a in range(k)), "recount"
    return case, attempt + 1, n

# ---- families: core shapes and bunches ----
def path(i, rng): return [max(r - 1, 0) for r in range(i)]
def binary(i, rng): return [max((r - 1) // 2, 0) for r in range(i)]
def randtree(i, rng): return [rng.randrange(r) if r else 0 for r in range(i)]

def bunches(parent, kind, k, i, rng):
    deg = [0] * len(parent)
    for r in range(1, len(parent)): deg[r] += 1; deg[parent[r]] += 1
    t = [int(deg[r] <= 1) for r in range(len(parent))]     # every core leaf needs a leaf
    if kind == "all sizes":
        for r in range(i): t[r] += rng.randrange(2 * k)
    elif kind == "k-1 everywhere":
        for r in range(i): t[r] = k - 1
    elif kind == "one giant":
        for r in range(0, i, 7): t[r] += rng.randrange(1, k)
        t[i // 3] += 12 * i
    elif kind == "few huge":
        for r in range(0, i, i // 50): t[r] += rng.randrange(i)
    elif kind == "rare small":
        for r in range(0, i, 97): t[r] += rng.randrange(1, k + 2)
    return t

if __name__ == "__main__":
    rng = random.Random(int(os.environ.get("SEED", 1)))
    runs = Counter()
    for k in (2, 3, 4, 5, 6, 8):
        for sums in (False, True):
            for shape in (path, binary, randtree):
                for kind in ("all sizes", "k-1 everywhere", "one giant", "few huge", "rare small"):
                    i = 1500 + 500 * k
                    par = shape(i, rng)
                    case, tries, n = label(par, bunches(par, kind, k, i, rng), k, rng, sums)
                    runs[case] += 1
        print(f"k={k}: all 30 trees labelled and recounted", flush=True)
    print("trees by case:", dict(runs))
    failed = 0                                  # control: the sum condition of the rest deliberately broken
    for k in (3, 4, 5):
        for sums in (False, True):
            par = path(3000, rng)
            for kind in ("all sizes", "rare small"):
                try: label(par, bunches(par, kind, k, 3000, rng), k, rng, sums, control=True)
                except AssertionError: failed += 1
    print(f"control (sum condition broken): {failed} of 12 fail"); assert failed == 12
    print("done")
