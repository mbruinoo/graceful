# Referee A, Theorem G, section 3. Written from the page; the writer's starts.py was not opened.
# All trees on n<=NMAX nodes with >=5 piles (nodes with a leaf neighbour), every v that is no leaf,
# EVERY admissible choice of w,t1,t2 (and of b,c,...). Also random larger trees.
import sys, random, itertools, collections
import networkx as nx

stats = collections.Counter()
bad = []

def check_start(T, W, low, high, edges, yhigh, ypl, label):
    """low/high: dict node->place (y excluded from the dict if abstract, its place is ypl)."""
    nodes = list(low) + list(high)
    assert len(set(nodes)) == len(nodes), ("nodes repeat", label, low, high)
    lp = list(low.values()); hp = list(high.values())
    (hp if yhigh else lp).append(ypl)
    assert len(set(lp)) == len(lp) and len(set(hp)) == len(hp), ("place twice", label)
    defs = []
    for a, b in edges:
        assert T.has_edge(a, b), ("no edge", label, a, b)
        assert (a in low) != (b in low), ("not low-high", label)
        defs.append(low.get(a, low.get(b)) + high.get(a, high.get(b)))
    D = len(defs)
    assert sorted(defs) == list(range(D)), ("deficits", label, defs)
    l = max(lp) + 1; h = max(hp) + 1
    assert sorted(lp) == list(range(l)) and sorted(hp) == list(range(h)), ("gap in places", label)
    assert D == (l + ypl if yhigh else h + ypl), ("y does not continue", label, D, l, h, ypl)

def parity(W, low, high, label):
    N = 10**6 + ((len(W) + 1) % 2)
    s = sum(low[x] for x in low if x in W) + sum(N - high[x] for x in high if x in W)
    assert s % 2 == 0, ("odd sum", label, low, high, W)

def pref(T, cands):
    nl = [x for x in cands if T.degree(x) > 1]
    return nl if nl else list(cands)

def handle(T, v):
    deg = T.degree
    W = {x for x in T if deg(x) % 2 == 0}
    nb = lambda x, *ex: [u for u in T[x] if u not in ex]
    for w in [x for x in T[v] if deg(x) > 1]:
        for t1 in pref(T, nb(v, w)):
            for t2 in pref(T, nb(w, v)):
                dispatch(T, v, w, t1, t2, W, nb, deg)

def S1(T, v, w, t1, t2, W, nb, label, outside, need_spare_at=None):
    low = {v: 0, t2: 1}; high = {w: 0, t1: 2}
    check_start(T, W, low, high, [(v, w), (w, t2), (v, t1)], True, 1, label)
    sp = [s for x in (v, t2) for s in nb(x, v, w, t1, t2)]
    assert sp, ("no spare", label)
    if not outside:
        # y on high 1 is abstract, it has odd degree here (not in W)
        parity(W, low, high, label)
    stats[label] += 1

def S2(T, v, w, t1, t2, W, nb, label, outside):
    low = {v: 0, t2: 2}; high = {w: 0, t1: 1}
    check_start(T, W, low, high, [(v, w), (v, t1), (w, t2)], False, 1, label)
    sp = [s for x in (w, t1) for s in nb(x, v, w, t1, t2)]
    assert sp, ("no spare", label)
    if not outside:
        parity(W, low, high, label)
    stats[label] += 1

def dispatch(T, v, w, t1, t2, W, nb, deg, depth=0):
    core = {v, w, t1, t2}
    if W - core:
        sp1 = [s for x in (v, t2) for s in nb(x, *core)]
        sp2 = [s for x in (w, t1) for s in nb(x, *core)]
        assert sp1 or sp2
        if sp1: S1(T, v, w, t1, t2, W, nb, "S1-outside", True)
        if sp2: S2(T, v, w, t1, t2, W, nb, "S2-outside", True)
        return
    names = frozenset(n for n, x in (("v", v), ("w", w), ("t1", t1), ("t2", t2)) if x in W)
    F = lambda *a: frozenset(a)
    if {"t1", "t2"} <= names:
        assert depth == 0
        # exchange names w,t1; new t2 = another neighbour of the new w
        assert deg(t1) > 1, "new w is a leaf"
        for nt2 in pref(T, nb(t1, v)):
            assert nt2 not in W or nt2 == t2, "unexpected"
            stats["rename"] += 1
            dispatch(T, v, t1, w, nt2, W, nb, deg, depth + 1)
        return
    if names in (F(), F("w"), F("t1"), F("w", "t1"), F("w", "t2")):
        assert len(list(T[v])) >= 3, ("v needs 3", names)
        S1(T, v, w, t1, t2, W, nb, "S1", False)
    elif names in (F("v"), F("t2"), F("v", "t1"), F("v", "t2")):
        assert deg(w) >= 3, ("w needs 3", names)
        S2(T, v, w, t1, t2, W, nb, "S2", False)
    elif names == F("v", "w", "t1"):
        if not nb(v, *core) and not nb(t2, *core):
            w, t1 = t1, w
            assert deg(w) > 1
            for nt2 in pref(T, nb(w, v)):
                assert deg(nt2) > 1, "exchange: t2 is a leaf"
                assert nt2 not in W
                S1(T, v, w, t1, nt2, W, nb, "S1-vwt1-x", False)
        else:
            S1(T, v, w, t1, t2, W, nb, "S1-vwt1", False)
    elif names == F("v", "w"):
        xs = [x for x in nb(v, w) if deg(x) > 1]
        if xs:
            for x in xs:
                for nt2 in pref(T, nb(x, v)):
                    assert W == {v, w}
                    S2(T, v, x, w, nt2, W, nb, "S2-vw", False)
            return
        t1s = nb(v, w); assert t1s and all(deg(x) == 1 for x in t1s)
        pairs = [(b, c) for b in nb(w, v) for c in nb(b, w) if deg(c) > 1]
        if pairs:
            for b, c in pairs:
                for c2 in nb(b, w, c):
                    for d in nb(c, b):
                        for t in t1s:
                            low = {v: 0, b: 1, d: 3}; high = {t: 0, w: 1, c: 2, c2: 3}
                            check_start(T, W, low, high, [(v,t),(v,w),(w,b),(b,c),(b,c2),(c,d)], False, 2, "S3")
                            assert nb(c, b, d), "S3 no spare"
                            parity(W, low, high, "S3"); stats["S3"] += 1
                    break
                assert nb(b, w, c), "S3 no c'"
        else:
            bs = [b for b in nb(w, v) if deg(b) > 1]
            assert len(bs) >= 3, ("S4 needs three", len(bs))
            b, b1 = bs[0], bs[1]
            for c in nb(b, w):
                low = {v: 0, b: 1, b1: 3}; high = {t1s[0]: 0, w: 1, c: 2}
                check_start(T, W, low, high, [(v,t1s[0]),(v,w),(w,b),(b,c),(w,b1)], False, 2, "S4")
                assert nb(w, v, b, b1), "S4 no spare"
                parity(W, low, high, "S4"); stats["S4"] += 1
    elif names == F("v", "w", "t2"):
        if nb(w, *core) or nb(t1, *core):
            S2(T, v, w, t1, t2, W, nb, "S2-vwt2", False); return
        assert deg(t1) == 1
        pairs = [(r, d) for r in nb(t2, w) for d in nb(r, t2) if deg(d) > 1]
        if pairs:
            for r, d in pairs:
                assert deg(r) >= 3
                for d1 in nb(r, t2, d):
                    for e in nb(d, r):
                        low = {v: 0, t2: 1, d: 2, d1: 3}; high = {t1: 0, w: 1, r: 2, e: 4}
                        check_start(T, W, low, high, [(v,t1),(v,w),(w,t2),(t2,r),(r,d),(r,d1),(d,e)], True, 3, "S5")
                        assert nb(d, r, e), "S5 no spare"
                        parity(W, low, high, "S5"); stats["S5"] += 1
        else:
            rs = [r for r in nb(t2, w) if deg(r) > 1]
            assert len(rs) >= 3, ("S6 needs three", len(rs))
            r, r1 = rs[0], rs[1]
            for l in nb(r, t2):
                low = {v: 0, t2: 1, l: 2}; high = {t1: 0, w: 1, r: 2, r1: 4}
                check_start(T, W, low, high, [(v,t1),(v,w),(w,t2),(t2,r),(r,l),(t2,r1)], True, 3, "S6")
                assert nb(t2, w, r, r1), "S6 no spare"
                parity(W, low, high, "S6"); stats["S6"] += 1
    else:
        raise AssertionError(("W pattern not in table", names))

def piles(T):
    return len({next(iter(T[x])) for x in T if T.degree(x) == 1})

# zigzag path Q with free shift: brute force over k
def qstart(T, v, Q, W):
    K = len(Q) - 1
    N = 10**6 + ((len(W) + 1) % 2)
    def run(k, r):
        pos = {x: (i % 2, i // 2) for i, x in enumerate(Q)}
        if k is not None:
            # free shift: r takes the number of q_k; q_k, q_(k+2), ... move up by one on their own end
            pos[r] = pos[Q[k]]
            for i in range(k, K + 1, 2):
                pos[Q[i]] = (pos[Q[i]][0], pos[Q[i]][1] + 1)
        assert len(set(pos.values())) == len(pos), "place twice"
        for end in (0, 1):
            ps = sorted(p for e, p in pos.values() if e == end)
            assert ps == list(range(len(ps))), ("gap in places", ps)
        s = sum((p if e == 0 else N - p) for x, (e, p) in pos.items() if x in W)
        # edges: path edges, r hangs at Q[k-1]
        es = [(Q[i], Q[i+1]) for i in range(K)] + ([] if k is None else [(Q[k-1], r)])
        defs = sorted(pos[a][1] + pos[b][1] for a, b in es)
        assert all(pos[a][0] != pos[b][0] for a, b in es), "ends"
        assert defs == list(range(len(es))), ("Q deficits", defs)
        assert pos[Q[K]][0] == K % 2, "y changes end"
        h_other = sum(1 for x in pos if pos[x][0] != pos[Q[K]][0])
        assert len(es) == h_other + pos[Q[K]][1], "y does not continue"
        return s % 2
    if run(None, None) == 0:
        stats["Q-even"] += 1; return
    for k in range(1, K + 1):
        for r in T[Q[k-1]]:
            if r not in Q and r not in W and run(k, r) == 0:
                stats["Q-shift"] += 1; return
    raise AssertionError(("no free shift", Q, W))

def qcases(T, v):
    W = {x for x in T if T.degree(x) % 2 == 0}
    for y, path in nx.single_source_shortest_path(T, v, cutoff=7).items():
        if len(path) >= 2 and T.degree(y) > 1 and W <= set(path):
            qstart(T, v, path, W)

def run_tree(T):
    if piles(T) < 5: return
    for v in T:
        if T.degree(v) > 1:
            stats["cases"] += 1
            try:
                handle(T, v); qcases(T, v)
            except AssertionError as e:
                bad.append((sorted(T.edges()), v, str(e)))
                if len(bad) > 5: raise

def planted(rng):
    # random tree in which only chosen nodes near the root have even degree
    evenset_mode = rng.randrange(6)
    T = nx.Graph(); T.add_node(0); q = [(0, 0)]; n = 1
    want_even = {0: rng.random() < .5}
    nleafcap = rng.randrange(25, 70)
    while q:
        x, d = q.pop(0)
        parent = 0 if x == 0 else 1
        even = want_even.get(x, False)
        if d >= 6 or n > nleafcap: kids = 0
        elif d == 0: kids = rng.choice([2, 2, 3, 4])
        else:
            kids = rng.choice([0, 0, 1, 2, 2, 3, 4])
        deg = kids + parent
        if deg and (deg % 2 == 0) != even:
            kids += 1
        if x == 0 and kids < 2: kids += 2
        for i in range(kids):
            T.add_edge(x, n)
            pe = .45 if d == 0 else (.3 if d == 1 else .05)
            want_even[n] = rng.random() < pe
            q.append((n, d + 1)); n += 1
    return T

if __name__ == "__main__":
    mode = sys.argv[1]
    if mode == "all":
        for n in range(6, int(sys.argv[2]) + 1):
            for T in nx.nonisomorphic_trees(n):
                run_tree(T)
            print(n, stats["cases"], flush=True)
    else:
        rng = random.Random(int(sys.argv[3]))
        for i in range(int(sys.argv[2])):
            run_tree(planted(rng))
    print(dict(stats))
    print("failures:", len(bad))
    for b in bad[:5]: print(b)
