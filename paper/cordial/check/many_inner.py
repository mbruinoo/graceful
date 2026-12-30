"""The proof of ../draft.md (many inner nodes): random labels on the inner nodes, one supply leaf per parent,
other leaves in blocks, gadgets on long bare runs.  python3 many_inner.py   (control: python3 many_inner.py no-gadget)"""
import random, sys
from collections import Counter
from short_proof import Group, nbrs, path, spider, random_tree
from short_proof import Retry

CONTROL = sys.argv[1] if len(sys.argv) > 1 else ""


def label(G, par, diff, rng, stats):
    k, add, sub, neg = G.k, G.add, G.sub, G.neg
    n = len(par); g = nbrs(par)
    deg = [len(v) for v in g]
    col = [0] * n
    for v in range(1, n):
        col[v] = 1 - col[par[v]]
    inner = [v for v in range(n) if deg[v] > 1]
    i = len(inner)
    R = {v: [u for u in g[v] if deg[u] > 1] for v in inner}
    bunch = {}
    for v in range(n):
        if deg[v] == 1:
            bunch.setdefault(g[v][0], []).append(v)
    gadgets, singles = [], []
    if 20 * len(bunch) > i:                      # case A
        case = "A"; delta = 1
        side = Counter(col[v] for v in bunch)
        top = 1 - side.most_common(1)[0][0]
        J = [bunch[v][0] for v in bunch if col[v] != top]
        bottom = [u for v in bunch if col[v] == top for u in bunch[v]]
        E = bottom[:len(bottom) % k]
        blocked = [bottom[len(bottom) % k:]]     # free leaves done in blocks, by colour
        free = [u for v in bunch if col[v] != top for u in bunch[v]]
        supply = J
    else:                                        # case B
        case = "B"; delta = 2
        w0 = next(iter(bunch.values()))[0]
        top = col[w0]
        deep = {v: True for v in inner}
        front = [v for v in inner if len(R[v]) != 2 or v in bunch]
        for v in front:
            deep[v] = False
        for _ in range(2):
            nxt = []
            for v in front:
                for u in R[v]:
                    if deep[u]:
                        deep[u] = False; nxt.append(u)
            front = nxt
        seen = set(); centres = []
        for v in inner:
            if deep[v] and col[v] != top and v not in seen:
                centres.append(v)
                ball = {v}; fr = [v]
                for _ in range(4):
                    fr = [u for w in fr for u in R[w] if u not in ball]
                    ball.update(fr)
                seen |= ball
        assert 40 * len(centres) >= i, "too few centres"
        for m in centres[::2]:
            u1, u2 = R[m]
            v = R[u1][0] if R[u1][1] == m else R[u1][1]
            w = R[u2][0] if R[u2][1] == m else R[u2][1]
            gadgets.append((v, u1, m, u2, w))
        singles = [R[m][0] for m in centres[1::2]]
        tl = [u for v in bunch for u in bunch[v] if col[u] == top]
        bl = [u for v in bunch for u in bunch[v] if col[u] != top]
        et = (len(tl) - 1) % k + 1
        assert tl[0] == w0
        E = tl[:et] + bl[:len(bl) % k]
        blocked = [tl[et:], bl[len(bl) % k:]]
        free = singles + [u for gd in gadgets for u in (gd[1], gd[3])]
        supply = singles
    assert all(col[u] == top for u in free)
    out = set(free)
    for b in blocked:
        assert len(b) % k == 0
        out.update(b)
    merged = list(range(n))
    for u in singles:
        a, b = R[u]; merged[b] = a
    for v, u1, m, u2, w in gadgets:
        merged[m] = v; merged[w] = v

    def pat(a):
        return a if diff else neg[a]

    def value(a, b):
        if not diff:
            return add[x[a]][x[b]]
        t, o = (a, b) if col[a] == top else (b, a)
        return sub[x[t]][x[o]]

    Nstar = [n // k + (a < n % k) for a in range(k)]
    Mstar = list(Nstar); Mstar[0] -= 1
    x = [None] * n
    for v in range(n):
        if v not in out and merged[v] == v:
            x[v] = rng.randrange(k)
    for v in range(n):
        if v not in out:
            x[v] = x[merged[v]]
    A = list(Nstar); B = list(Mstar)
    for v in range(n):
        if v not in out:
            A[x[v]] -= 1
    for v in range(1, n):
        if v not in out and par[v] not in out:
            B[value(v, par[v])] -= 1
    for b in blocked:                            # (C1): patterns of each blocked colour add to 0
        t = len(b) // k
        if G.sum(pat(x[g[u][0]]) for u in b) != 0:
            raise Retry("C1")
        A = [a - t for a in A]; B = [l - t for l in B]
    zof = {u: pat(x[g[u][0]]) for u in free}
    lhs = G.total(B); rhs = sub[G.total(A)][G.sum(zof[u] for u in free)]
    if delta == 2:
        rhs = add[rhs][rhs]
    if lhs != rhs:
        raise Retry("Phi")
    if min(A) < 0 or min(B) < 0:
        raise Retry("flat")
    unused = set(free)
    Bh = B
    if case == "B":
        by_z = [[] for _ in range(k)]
        for gd in gadgets:
            by_z[pat(x[gd[0]])].append(gd)
        role = [Counter() for _ in range(4)]

        def use(h, l1, l2, careful):
            for z in rng.sample(range(k), k):
                z2 = add[z][h]; y1, y2 = add[z][l1], add[z][l2]
                if by_z[z] and (not careful or all(role[j][a] < 9 for j, a in enumerate((y1, y2, z, z2)))):
                    break
            else:
                raise Retry("gadget")
            for j, a in enumerate((y1, y2, z, z2)):
                role[j][a] += 1
            v, u1, m, u2, w = by_z[z].pop()
            A[x[m]] += 1
            x[m] = z2 if diff else neg[z2]
            A[x[m]] -= 1
            for u, y in ((u1, y1), (u2, y2)):
                x[u] = y; A[y] -= 1; unused.discard(u)
            for l in (l1, sub[l1][h], l2, sub[l2][h]):
                B[l] -= 1

        O = [l for l in range(k) if B[l] % 2]
        F = [1] * k
        for l in O[:len(O) // 2]:
            F[l] = 2
        for l in O[len(O) // 2:]:
            F[l] = 0
        Fl = [l for l in range(k) for _ in range(F[l])]
        s0 = sub[G.sum(Fl)][G.sum(range(k))]
        e = next(e for e in range(k) if add[e][e] == s0)
        d = [sub[Fl[j]][j] for j in range(k)]
        d[0] = sub[d[0]][s0]
        p2 = G.hall(d)
        p1 = [sub[p2[j]][d[j]] for j in range(k)]
        for j in range(k):
            use(sub[p1[j]][p2[j]], p1[j], j, True)
        use(e, Fl[0], sub[Fl[0]][e], False)
        use(neg[e], 0, 0, False)
        assert all(l % 2 == 0 for l in B), "lengths not all even"
        Bh = [l // 2 for l in B]
        tau = sub[sub[G.total(A)][G.sum(zof[u] for u in unused)]][G.total(Bh)]
        assert add[tau][tau] == 0
        stats["tau"] += tau != 0
        if CONTROL == "no-gadget":
            use(0, 0, 0, False)
        else:
            use(tau, 0, neg[tau], False)
        Bh = [l // 2 for l in B]
    pool = [[] for _ in range(k)]
    for u in supply:
        if u in unused:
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
        uses = Counter(sub[a][b] for a, b in zip(ys, ls))
        for j0 in range(d):
            z0 = sub[ys[j0]][ls[j0]]
            if uses[z0] <= K:
                continue
            while True:
                j = rng.randrange(d)
                a, b = sub[ys[j]][ls[j0]], sub[ys[j0]][ls[j]]
                if uses[a] <= K - 2 and uses[b] <= K - 2:
                    break
            uses[z0] -= 1; uses[sub[ys[j]][ls[j]]] -= 1
            ys[j0], ys[j] = ys[j], ys[j0]
            uses[a] += 1; uses[b] += 1
    for y, l in zip(ys, ls):
        z = sub[y][l]
        if not pool[z]:
            raise Retry("pattern")
        u = pool[z].pop(); x[u] = y; unused.discard(u)

    def blocks(nodes, zz):
        rest = [[] for _ in range(k)]
        for u in nodes:
            rest[zz(u)].append(u)
        cnt = [len(r) for r in rest]
        assert sum(cnt) % k == 0 and G.total(cnt) == 0, "rest does not add to 0"
        out = []
        while sum(cnt) >= 2 * k:
            b = G.egz(cnt)
            for z in b:
                cnt[z] -= 1
            out.append(b)
        if sum(cnt):
            out.append([z for z in range(k) for _ in range(cnt[z])])
        for b in out:
            for z, y in zip(b, G.hall(b)):
                yield rest[z].pop(), z, y

    for u, z, y in blocks(unused, zof.__getitem__):
        x[u] = y
    for bl in blocked:
        for u, z, y in blocks(bl, lambda u: pat(x[g[u][0]])):
            # y - z is the value from the free node's side; a bottom leaf under differences reads it negated
            x[u] = y
    nc = Counter(x)
    ec = Counter(value(v, par[v]) for v in range(1, n))
    assert all(nc[a] == Nstar[a] for a in range(k)), "node counts"
    assert all(ec[a] == Mstar[a] for a in range(k)), "edge counts"
    return case


def bunches(core, k, rng, kind):
    """hang leaves on the inner tree `core` (a parent array)."""
    par = list(core); m = len(core)
    deg = [len(v) for v in nbrs(core)]
    for v in range(m):
        if kind == "all k-1":
            c = k - 1
        elif kind == "giant":
            c = 30 * m if v == 0 else int(deg[v] == 1)
        elif kind == "mixed":
            c = rng.randrange(0, 3 * k)
        else:                                     # few: leaves only where the core needs them, and a few more
            c = rng.randrange(1, 2 * k) if deg[v] == 1 or rng.random() < 0.01 else 0
        if deg[v] == 1:
            c = max(c, 1)
        par += [v] * c
    return par


def run():
    rng = random.Random(3012)
    groups = [(2,), (3,), (4,), (2, 2), (5,), (6,), (8,), (2, 2, 2), (3, 3)]
    total = failed = 0; stats = Counter()
    for orders in groups:
        G = Group(orders); k = G.k
        m = 1200 * k
        cores = [("path", path(m)), ("legs", spider(m, m // 6)), ("stretched", random_tree(m, 10 ** 9, rng, 0.97)),
                 ("random", random_tree(m, 10 ** 9, rng, 0.0))]
        for diff in ([False, True] if len(orders) == 1 else [False]):
            for cname, core in cores:
                for kind in ["all k-1", "giant", "mixed", "few"]:
                    par = bunches(core, k, rng, kind)
                    total += 1
                    for attempt in range(40 * k ** 3):
                        try:
                            case = label(G, par, diff, rng, stats)
                            stats["case " + case] += 1
                            break
                        except Retry as e:
                            stats["retry " + str(e)] += 1
                        except AssertionError as e:
                            failed += 1; stats["assert " + str(e)] += 1
                            break
                    else:
                        failed += 1; stats["gave up"] += 1
        print(orders, "inner nodes ~", m, "failed so far", failed, flush=True)
    print("whole trees:", total, "failed:", failed, dict(stats))
    print("ALL PASSED" if failed == 0 else "FAILED")


run()
