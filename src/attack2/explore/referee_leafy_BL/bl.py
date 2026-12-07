#!/usr/bin/env python3
"""Referee BL: independent brute-force tests of the leafy-report statements.
Placement = tuple of left endpoints a_d for d=1..m (bracket (a_d, a_d+d)), labels 0..m.
Usage: python3 bl.py NMAX
"""
import sys
from itertools import product
from collections import Counter, defaultdict

NMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 9


def placements(m):
    """all graceful labellings of trees with m edges (labels 0..m), by DFS over d = m..1."""
    res = []
    parent = list(range(m + 1))

    def find(x):
        while parent[x] != x:
            x = parent[x]
        return x

    def rec(d, chosen):
        if d == 0:
            res.append(tuple(chosen[::-1]))  # index 0 -> d=1
            return
        for a in range(0, m - d + 1):
            b = a + d
            ra, rb = find(a), find(b)
            if ra == rb:
                continue
            parent[ra] = rb
            chosen.append(a)
            rec(d - 1, chosen)
            chosen.pop()
            parent[ra] = ra  # undo (no path compression used)
    rec(m, [])
    return res


def edges(P):
    return [(a, a + d + 1) for d, a in enumerate(P)]


def from_edges(E):
    """edge list on labels 0..m -> placement tuple or None if not graceful tree."""
    m = len(E)
    P = [None] * m
    for a, b in E:
        if a > b:
            a, b = b, a
        d = b - a
        if d < 1 or d > m or P[d - 1] is not None:
            return None
        P[d - 1] = a
    return tuple(P)


def deg(E, m):
    dg = [0] * (m + 1)
    for a, b in E:
        dg[a] += 1
        dg[b] += 1
    return dg


def crossing(P, g):
    """lengths of brackets crossing the gap between labels g-1 and g."""
    return {d + 1 for d, a in enumerate(P) if a < g <= a + d + 1}


def upper(C, m):
    """return r if C == {r..m} (r=m+1 for empty) else None"""
    if not C:
        return m + 1
    r = min(C)
    return r if C == set(range(r, m + 1)) else None


def nl(x, g):
    return x if x < g else x + 1


def insert_bf(P, g, h):
    """brute-force insertion of a new leaf at new label g hanging on old label h; None if not graceful."""
    E = [(nl(a, g), nl(b, g)) for a, b in edges(P)] + [(g, nl(h, g))]
    E = [(min(x), max(x)) for x in E]
    return from_edges(E)


def removal_bf(P, v):
    """delete leaf v and close up; None if not graceful."""
    E = []
    for a, b in edges(P):
        if v in (a, b):
            continue
        E.append((a - (a > v), b - (b > v)))
    return from_edges(E)


def leaves(P):
    m = len(P)
    dg = deg(edges(P), m)
    return [v for v in range(m + 1) if dg[v] == 1]


def nbr(P, v):
    for a, b in edges(P):
        if a == v:
            return b
        if b == v:
            return a


def leaf_len(P, v):
    for a, b in edges(P):
        if v in (a, b):
            return b - a


def removable_bf(P, v):
    m = len(P)
    if m == 0:
        return False
    return removal_bf(P, v) is not None


def lr(P, v):
    r = leaf_len(P, v)
    over = {d + 1 for d, a in enumerate(P) if a < v < a + d + 1}
    return over == set(range(r + 1, len(P) + 1))


def removable_leaves(P):
    return [v for v in leaves(P) if removable_bf(P, v)]


def catalogue(P):
    """predicted set of (g, h, r)"""
    m = len(P)
    out = set()
    for g in range(m + 2):
        r = upper(crossing(P, g), m)
        if r is None:
            continue
        for h in (g - r, g + r - 1):
            if 0 <= h <= m:
                out.add((g, h, r))
    return out


def canon(E):
    """canonical form of unlabelled tree from edge list on arbitrary vertex ids"""
    adj = defaultdict(list)
    for a, b in E:
        adj[a].append(b)
        adj[b].append(a)
    vs = list(adj)
    # centres
    dg = {v: len(adj[v]) for v in vs}
    layer = [v for v in vs if dg[v] <= 1]
    rem = len(vs)
    while rem > 2:
        rem -= len(layer)
        nxt = []
        for v in layer:
            for w in adj[v]:
                dg[w] -= 1
                if dg[w] == 1:
                    nxt.append(w)
            dg[v] = 0
        layer = nxt
    cs = layer if rem <= 2 else layer

    def enc(v, p):
        return "(" + "".join(sorted(enc(w, v) for w in adj[v] if w != p)) + ")"
    return min(enc(c, None) for c in cs) if len(cs) else "()"


def is_caterpillar(E):
    adj = defaultdict(set)
    for a, b in E:
        adj[a].add(b)
        adj[b].add(a)
    core = {v for v in adj if len(adj[v]) > 1}
    return all(len(adj[v] & core) <= 2 for v in core)


ALL = {m: placements(m) for m in range(1, NMAX)}
print("placements per m (n=m+1):", {m + 1: len(ALL[m]) for m in ALL})
fails = Counter()


def fail(tag, *info):
    fails[tag] += 1
    if fails[tag] <= 3:
        print("FAIL", tag, *info)


# ---------------------------------------------------------------- LR sanity
cnt = 0
for m in ALL:
    for P in ALL[m]:
        for v in leaves(P):
            cnt += 1
            if lr(P, v) != removable_bf(P, v):
                fail("LR", P, v)
print("LR pairs", cnt, "fails", fails["LR"])

# ---------------------------------------------------------------- IC (i)-(iii)
nsets = nsets_chain = 0
usable_no_recv = 0
for m in ALL:
    chains = 0
    cat_seen = set()
    for P in ALL[m]:
        bf = set()
        for g in range(m + 2):
            for h in range(m + 1):
                Q = insert_bf(P, g, h)
                if Q is not None:
                    # r from bruteforce: new leaf's bracket length
                    r = abs(g - nl(h, g))
                    bf.add((g, h, r))
                    if removal_bf(Q, g) != P:
                        fail("IC-removal", P, g, h)
        cat = catalogue(P)
        nsets += 1
        if bf != cat:
            fail("IC", P, sorted(bf ^ cat))
        # every usable gap has >=1 receiver
        for g in range(m + 2):
            r = upper(crossing(P, g), m)
            if r is not None and not any(0 <= h <= m for h in (g - r, g + r - 1)):
                usable_no_recv += 1
        # (i)
        if (m + 1, 0, m + 1) not in cat or (0, m, m + 1) not in cat:
            fail("IC-i", P)
        # (ii) alpha
        E = edges(P)
        alpha = any(all(a < k <= b for a, b in E) for k in range(1, m + 1))
        r1 = any(r == 1 for g, h, r in cat)
        if alpha != r1:
            fail("IC-ii", P)
        if r1:
            gs = {g for g, h, r in cat if r == 1}
            for g in gs:
                if {h for gg, h, r in cat if gg == g and r == 1} != {g - 1, g}:
                    fail("IC-ii-hang", P, g)
        # (iii)
        allg = all(upper(crossing(P, g), m) is not None for g in range(m + 2))
        # nested chain: [a_L, b_L] inside [a_{L+1}, b_{L+1}]
        nested = all(P[d] <= P[d - 1] and P[d - 1] + d <= P[d] + d + 1 for d in range(1, m))
        if allg != nested:
            fail("IC-iii-iff", P)
        if allg:
            chains += 1
            if not is_caterpillar(E):
                fail("IC-iii-notcat", P)
            cat_seen.add(canon(E))
            # every leaf removable
            if not all(removable_bf(P, v) for v in leaves(P)):
                fail("IC-iii-leaf", P)
            # undone by end insertion removals: the vertex outside bracket m-1
    # end-insertion generation
    gen = {(0,)} if m == 1 else None
    if m >= 1:
        cur = {(0,)}
        for mm in range(1, m):
            nxt = set()
            for P in cur:
                for g in (0, mm + 1):
                    for h in range(mm + 1):
                        Q = insert_bf(P, g, h)
                        if Q is not None:
                            nxt.add(Q)
            cur = nxt
        chainset = {P for P in ALL[m] if all(upper(crossing(P, g), m) is not None for g in range(m + 2))}
        if cur != chainset:
            fail("IC-iii-gen", m)
    # every caterpillar on m+1 vertices occurs
    # enumerate all trees via placements' canon forms, filter caterpillars
    alltrees = {canon(edges(P)) for P in ALL[m]}
    # trees not graceful don't exist for n<=9 (conjecture verified), so all trees appear
    cats = {canon(edges(P)) for P in ALL[m] if is_caterpillar(edges(P))}
    print(f"n={m+1}: chains={chains} (2^(m-1)={2**(m-1) if m>=1 else 1}), chain trees={len(cat_seen)}, caterpillar shapes={len(cats)}, equal={cat_seen == cats}")
    if chains != 2 ** (m - 1) or cat_seen != cats:
        fail("IC-iii-count", m)
print("IC checked on", nsets, "placements; usable gaps with no receiver:", usable_no_recv, "fails:", {k: v for k, v in fails.items() if k.startswith("IC")})

# ---------------------------------------------------------------- ST, GP, end insertions
stn = stn_recv = gpn = 0
st_recv_bad = 0
for m in ALL:
    for P in ALL[m]:
        R = removable_leaves(P)
        for (g, h, s) in catalogue(P):
            Q = insert_bf(P, g, h)
            assert Q is not None
            nh = nl(h, g)
            lo, hi = min(g, nh), max(g, nh)
            EQ = edges(Q)
            dgq = deg(EQ, m + 1)
            for v in R:
                r = leaf_len(P, v)
                vv = nl(v, g)
                passes = lo < vv < hi
                pred = (passes == (r < s))
                actual = (dgq[vv] == 1) and removable_bf(Q, vv)
                if v == h:
                    stn_recv = 0
                    # v receives: no longer a leaf
                    if pred and not actual:
                        st_recv_bad += 1
                    assert not actual
                    continue
                stn += 1
                if pred != actual:
                    fail("ST", P, g, h, v)
            # GP: other gaps
            for g2 in range(m + 2):
                if g2 == g:
                    continue
                r = upper(crossing(P, g2), m)
                if r is None:
                    continue
                gpn += 1
                g3 = g2 if g2 < g else g2 + 1
                crosses = lo < g3 <= hi
                pred = not ((s < r and crosses) or (s > r and not crosses))
                r2 = upper(crossing(Q, g3), m + 1)
                if pred != (r2 is not None):
                    fail("GP", P, g, h, g2)
                if r2 is not None:
                    exp = r + 1 if (s <= r and not crosses) else r
                    if s == r and crosses:
                        exp = r
                    if r2 != exp:
                        fail("GP-newr", P, g, h, g2, r, r2)
            # the split gap: both halves usable (r' = s+1 left/ s right, or mirrored)
            left, right = upper(crossing(Q, g), m + 1), upper(crossing(Q, g + 1), m + 1)
            if left is None or right is None:
                fail("GP-split", P, g, h)
            # end insertions
            if g in (0, m + 1):
                for v in R:
                    if v in (0, m):
                        continue
                    if not removable_bf(Q, nl(v, g)):
                        fail("END-leaf", P, g, v)
                for g2 in range(1, m + 1):
                    r = upper(crossing(P, g2), m)
                    if r is None:
                        continue
                    g3 = g2 if g2 < g else g2 + 1
                    r2 = upper(crossing(Q, g3), m + 1)
                    if r2 != r:
                        fail("END-gap", P, g, g2)
                    else:
                        oldrec = {nl(x, g) for x in (g2 - r, g2 + r - 1) if 0 <= x <= m}
                        newrec = {x for x in (g3 - r2, g3 + r2 - 1) if 0 <= x <= m + 1}
                        if not oldrec <= newrec:
                            fail("END-recv", P, g, g2)
print(f"ST cases (v != receiver): {stn}; GP cases (g' != g): {gpn}; fails ST={fails['ST']} GP={fails['GP']} GP-newr={fails['GP-newr']} split={fails['GP-split']} END={fails['END-leaf']+fails['END-gap']+fails['END-recv']}")
print("ST as literally stated when v is the receiver: statement predicts 'stays removable' but v is no longer a leaf in", st_recv_bad, "cases")

# ---------------------------------------------------------------- twin lemma
twn = 0
twn_m1 = []
for m in ALL:
    for P in ALL[m]:
        R = removable_leaves(P)
        for l in R:
            u = nbr(P, l)
            r = abs(u - l)
            g = l + 1 if u > l else l
            if upper(crossing(P, g), m) != r or not (1 <= g <= m or m == 1):
                fail("TW-gap", P, l)
                continue
            Q = insert_bf(P, g, u)
            if Q is None:
                fail("TW-grace", P, l)
                continue
            twn += 1
            if leaf_len(Q, g) != r:
                fail("TW-len", P, l)
            dgq = deg(edges(Q), m + 1)
            if not (removable_bf(Q, g) and removable_bf(Q, nl(l, g))):
                fail("TW-both", P, l)
            for v in R:
                if v == l:
                    continue
                ok = dgq[nl(v, g)] == 1 and removable_bf(Q, nl(v, g))
                if not ok:
                    if m == 1:
                        twn_m1.append((P, l, v))
                    else:
                        fail("TW-others", P, l, v)
print("twin cases", twn, "fails", {k: v for k, v in fails.items() if k.startswith("TW")}, "m=1 exceptions:", twn_m1)

# ---------------------------------------------------------------- receivers
def receivers(P):
    m = len(P)
    return {h for (g, h, r) in catalogue(P)}


recv_n = 0
for m in ALL:
    for P in ALL[m]:
        rec = receivers(P)
        R = removable_leaves(P)
        need = {0, m} | {nbr(P, l) for l in R}
        recv_n += 1
        if not need <= rec:
            fail("RECV", P, need - rec)
print("receivers (all placements)", recv_n, "fails", fails["RECV"])

# buildable placements by brute-force leaf insertion
B = {1: {(0,)}}
for m in range(2, NMAX):
    S = set()
    for P in B[m - 1]:
        for g in range(m + 1):
            for h in range(m):
                Q = insert_bf(P, g, h)
                if Q is not None:
                    S.add(Q)
    B[m] = S
print("buildable placements per n:", {m + 1: len(B[m]) for m in B})
print("buildable trees per n:", {m + 1: len({canon(edges(P)) for P in B[m]}) for m in B}, " all trees w/ placement:", {m + 1: len({canon(edges(P)) for P in ALL[m]}) for m in ALL})
# cross-check: buildable by removal recursion
memo = {(0,): True}
def build_rem(P):
    if P in memo:
        return memo[P]
    ok = any(removal_bf(P, v) is not None and build_rem(removal_bf(P, v)) for v in leaves(P))
    memo[P] = ok
    return ok
for m in B:
    if {P for P in ALL[m] if build_rem(P)} != B[m]:
        fail("BUILD-cross", m)
print("buildable cross-check (insertion vs removal recursion) fails:", fails["BUILD-cross"])

classes = {"RL": None, "NL": None, "NB": None, "I": None}
for m in sorted(B):
    for P in sorted(B[m]):
        R = set(removable_leaves(P))
        rec = receivers(P)
        lv = set(leaves(P))
        recnb = {nbr(P, l) for l in R}
        for v in range(m + 1):
            if v in rec:
                continue
            if v in R:
                c = "RL"
            elif v in lv:
                c = "NL"
            elif v in recnb or v in (0, m):
                fail("RECV-guar", P, v)
                continue
            else:
                nb0 = any(v in (a, b) and (0 in (a, b) or m in (a, b)) for a, b in edges(P))
                c = "NB" if nb0 else "I"
            if classes[c] is None:
                classes[c] = (m + 1, [(a, b) for a, b in edges(P)], v)
print("smallest non-receiving vertex by class among buildable placements n<=%d:" % NMAX)
for c, x in classes.items():
    print("  ", c, x)
# table placements
table = {"RL": ([(0, 1), (0, 2), (0, 3)], 2), "NL": ([(0, 1), (2, 4), (0, 3), (0, 4)], 3),
         "NB": ([(3, 4), (0, 2), (1, 4), (0, 4), (0, 5)], 4), "I": ([(1, 2), (3, 5), (1, 4), (0, 4), (0, 5)], 1)}
for c, (E, v) in table.items():
    P = from_edges(E)
    m = len(P)
    print("  table", c, "graceful", P is not None, "buildable", P in B.get(m, ()), "v receives", v in receivers(P),
          "removable leaves", removable_leaves(P), "leaves", leaves(P))

# W(P) on one path?  smallest n with buildable placement whose W is not on a path
def on_one_path(E, S):
    adj = defaultdict(list)
    for a, b in E:
        adj[a].append(b)
        adj[b].append(a)
    # S lies on a path iff the minimal subtree spanning S is a path
    S = list(S)
    if len(S) <= 2:
        return True
    # steiner subtree: repeatedly prune leaves not in S
    deg_ = {v: len(adj[v]) for v in adj}
    alive = set(adj)
    stack = [v for v in adj if deg_[v] <= 1 and v not in S]
    while stack:
        v = stack.pop()
        if v not in alive:
            continue
        alive.discard(v)
        for w in adj[v]:
            if w in alive:
                deg_[w] -= 1
                if deg_[w] <= 1 and w not in S:
                    stack.append(w)
    return all(sum(1 for w in adj[v] if w in alive) <= 2 for v in alive)
first = None
for m in sorted(B):
    bad = [P for P in B[m] if not on_one_path(edges(P), {nbr(P, l) for l in removable_leaves(P)})]
    print(f"  n={m+1}: buildable placements with W(P) not on a path: {len(bad)}")
    if bad and first is None:
        first = (m + 1, edges(bad[0]))
print("first:", first)

# ---------------------------------------------------------------- Theorem G, constructive
class Pl:
    """placement with vertex ids"""
    def __init__(self, E):
        m = len(E)
        self.lab = {x: x for x in range(m + 1)}
        self.E = [(a, b) for a, b in E]  # ids == initial labels
        self.next = m + 1

    def m(self):
        return len(self.E)

    def labels_ok(self):
        L = sorted(self.lab.values())
        if L != list(range(self.m() + 1)):
            return False
        ds = sorted(abs(self.lab[a] - self.lab[b]) for a, b in self.E)
        return ds == list(range(1, self.m() + 1))

    def tolab(self):
        return [tuple(sorted((self.lab[a], self.lab[b]))) for a, b in self.E]

    def vertex_at(self, x):
        return [v for v, l in self.lab.items() if l == x][0]

    def adjv(self, v):
        return [b if a == v else a for a, b in self.E if v in (a, b)]

    def insert(self, g, h):
        new = self.next
        self.next += 1
        for v in self.lab:
            if self.lab[v] >= g:
                self.lab[v] += 1
        self.lab[new] = g
        self.E.append((h, new))
        assert self.labels_ok(), "not graceful after insertion"
        # new leaf removable
        P = from_edges(self.tolab())
        assert removable_bf(P, g)
        return new

    def removable_leaf_of(self, w):
        P = from_edges(self.tolab())
        for v in self.adjv(w):
            if len(self.adjv(v)) == 1 and removable_bf(P, self.lab[v]):
                return v
        return None

    def twin(self, w):
        l = self.removable_leaf_of(w)
        assert l is not None, "no removable leaf at w"
        x, y = self.lab[l], self.lab[w]
        g = x + 1 if y > x else x
        assert 1 <= g <= self.m()
        P = from_edges(self.tolab())
        assert upper(crossing(P, g), self.m()) == abs(x - y)
        return self.insert(g, w)

    def top(self):
        return self.m()


Gtests = 0
Gfail = 0
nonCat = 0
seedmax = min(NMAX, 8)
for m in range(1, seedmax):
    for P in sorted(B[m]):
        Wv = sorted({nbr(P, l) for l in removable_leaves(P)})
        if m == 1:
            continue
        E0 = edges(P)
        # extras: up to 2 extra leaves total on W vertices
        extras = [()] + [(w,) for w in Wv] + [(w1, w2) for i, w1 in enumerate(Wv) for w2 in Wv[i:]]
        for ex in extras:
            for spine in [(), (0,), (1,), (2,), (0, 0), (1, 0), (0, 1), (1, 1), (0, 0, 0), (0, 2, 0), (2, 0, 1), (1, 1, 1)]:
                # spine counts c_0..c_k (k = len(spine)); caterpillar attached at z=v0
                cs = (spine if spine else ())
                # interpret: c0 = leaves of z, then spine length = len(cs): v_i for i = 1..len(cs)-1 ... encode directly
                if len(P) + 1 + len(ex) + sum(cs) + max(0, len(cs) - 1) > 12:
                    continue
                if not cs:
                    cs = (0,)
                Q = Pl(E0)
                z = Q.vertex_at(0)
                for w in ex:
                    Q.twin(w)
                try:
                    assert Q.lab[z] == 0
                    # target tree built directly
                    T = [tuple(e) for e in Q.E]  # includes extras
                    # caterpillar
                    k = len(cs) - 1
                    cur = z
                    for i in range(k + 1):
                        even = (i % 2 == 0)
                        if even:
                            assert Q.lab[cur] == 0
                        else:
                            assert Q.lab[cur] == Q.m()
                        last = None
                        for j in range(cs[i] + (1 if i < k else 0)):
                            if even:
                                last = Q.insert(Q.m() + 1, cur)
                            else:
                                last = Q.insert(0, cur)
                        if i < k:
                            cur = last
                    # expected tree
                    X = list(edges(P)) if False else list(E0)
                    nid = 100
                    ids = list(range(m + 1))
                    for w in ex:
                        X.append((w, nid)); nid += 1
                    c = z
                    for i in range(k + 1):
                        for j in range(cs[i]):
                            X.append((c, nid)); nid += 1
                        if i < k:
                            X.append((c, nid)); c = nid; nid += 1
                    # tree of Q uses ids; compare canon forms
                    Gtests += 1
                    if canon(Q.E) != canon(X):
                        Gfail += 1
                        print("G tree mismatch", E0, ex, cs)
                    if not is_caterpillar(Q.E):
                        nonCat += 1
                except AssertionError as e:
                    Gfail += 1
                    if Gfail < 4:
                        print("G FAIL", E0, ex, cs, e)
print("Theorem G constructive tests:", Gtests, "failures:", Gfail, "of which resulting tree not a caterpillar:", nonCat)

# ---------------------------------------------------------------- worked examples
print("--- IC worked example")
P = from_edges([(1, 2), (1, 3), (0, 3)])
for g, h, r in sorted(catalogue(P)):
    print("  gap", g, "r", r, "hang on", h)
print("--- graft example")
seed = [(4, 5), (1, 3), (2, 5), (2, 6), (2, 7), (1, 7), (0, 7), (0, 8)]
P = from_edges(seed)
print("  graceful", P is not None, "buildable", P in B.get(8, ()) if 8 in B else "n/a(NMAX)")
print("  removable leaves", removable_leaves(P), "W =", sorted({nbr(P, l) for l in removable_leaves(P)}))
Q = Pl(seed)
steps = []
def rec_step(name):
    Pq = from_edges(Q.tolab())
    steps.append((name, Pq is not None, is_caterpillar(Q.E), Pq in B.get(Q.m(), ()) if Q.m() in B else None))
Q.insert(6, 2); rec_step("insert gap 6 on 2 (twin at 2)")
Q.insert(3, 1); rec_step("insert gap 3 on 1 (twin at 1)")
Q.insert(Q.m() + 1, Q.vertex_at(0)); rec_step("top insertion")
Q.insert(0, Q.vertex_at(Q.m())); rec_step("bottom insertion")
Q.insert(Q.m() + 1, Q.vertex_at(0)); rec_step("top insertion")
for s in steps:
    print("  ", s)
print("  gap 6 / gap 3 forced: crossing set at gap 6 in seed ->", upper(crossing(P, 6), 8), " (receiver 2? ", 2 in (6 - upper(crossing(P, 6), 8), 6 + upper(crossing(P, 6), 8) - 1), ")")
print("ALL FAIL COUNTS:", dict(fails))
