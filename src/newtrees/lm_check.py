"""Can a tree of Theorems 1 to 4 (notes/new_trees_from_placement_26dec.md) be one of the trees that Lapierre and McGuinness 2015
label with the strongly graceful trees their paper names (fans; even and quasi-even trees: in all of these every leaf is equally far from the root)?

A = good caterpillar (colour condition dropped) or lobster of Theorem 4, x = the joined node, H = their inner tree, S = H inside A.
Tested for every A, x and every connected S (also empty): conditions that MUST hold if the whole tree is one of theirs, whatever B is.
  leaves: all leaves of A outside S (x is no leaf) are equally far from S (from x if S is empty)
  Thm 1.2: every node of H has at least 2 edges outside H, one node at least 1
  Thm 3.1: a node with h >= 2 edges in H has at least 2(h-1) edges outside H
Both parity conditions are ignored, so a pass is only "not excluded". python3 lm_check.py (half a minute)

python3 lm_check.py labels   (needs ./place): small trees of their Corollary 1.3; is there a graceful labelling that keeps the numbers of H as printed?
"""
import itertools
def build(w):
    """letters: 0 bare, 1 one leaf, 2 two leaves, L one leg of 2 nodes"""
    g, sp = [], []
    def new(p):
        g.append([]); v = len(g)-1
        if p is not None: g[p].append(v); g[v].append(p)
        return v
    for c in w:
        v = new(sp[-1] if sp else None); sp.append(v)
        for _ in range(int(c) if c in "12" else 0): new(v)
        if c == "L": new(new(v))
    return g, sp
def connected_sets(g, k):
    cur = {frozenset([v]) for v in range(len(g))}; yield from cur
    for _ in range(k-1):
        cur = {s | {u} for s in cur for v in s for u in g[v] if u not in s}; yield from cur
def level(g, S, x):
    d = {v: 0 for v in S}; q = list(S)
    for v in q:
        for u in g[v]:
            if u not in d: d[u] = d[v]+1; q.append(u)
    return len({d[v] for v in range(len(g)) if len(g[v]) == 1 and v != x and v not in S}) <= 1
def passes(g, xs, k=6):
    out = {x: 'S empty' for x in xs if level(g, [x], x)}
    for S in connected_sets(g, k):
        dS = {v: sum(u in S for u in g[v]) for v in S}
        for x in xs:
            for ext in ((0, 1) if x in S else (0,)):
                h = dict(dS); G = {v: len(g[v]) + (v == x) for v in S}
                if ext: h[x] += 1
                size = len(S) + ext
                mu = [G[v]-h[v] for v in S]
                t12 = size == 1 or (min(mu) >= 1 and sum(m < 2 for m in mu) <= 1)
                t31 = all(h[v] < 2 or G[v]-h[v] >= 2*(h[v]-1) for v in S)
                if (t12 or t31) and level(g, S, x): out[x] = (sorted(S), ext); big[0] = max(big[0], len(S))
    return out
big = [0]
def labels():
    """H = zigzag caterpillars of 2 to 7 nodes, fans with 2 or 4 leaves (the node numbered k: 1 to 4), sum over X at least 2|Y|, |X| <= |Y|"""
    import random; from join import ask, sides, graceful
    random.seed(1); ok = bad = 0
    for _ in range(60):
        m = random.randint(2, 7); i, j, e = 0, m-1, []
        while i < j:                                   # e = edges between numbers, lengths m-1, ..., 1
            e.append((i, j))
            if random.random() < .5: i += 1
            else: j -= 1
        k = max(a for a, b in e); X, Y = k+1, m-k-1
        if X > Y: e = [(m-1-b, m-1-a) for a, b in e]; k = max(a for a, b in e); X, Y = k+1, m-k-1
        mu = [random.choice((2, 4)) for _ in range(m)]; mu[k] = random.randint(1, 4)
        if sum(mu[:k+1]) < 2*Y or m+sum(mu) > 26: continue
        M, n, E = sum(mu), m, list(e)
        for v in range(m):
            for _ in range(mu[v]): E.append((v, n)); n += 1
        f = ask("0", n, E, [(v, v if v <= k else v+M) for v in range(m)])
        if f and graceful(n, E, f): ok += 1
        else: bad += 1
    print("Corollary 1.3, numbers of H kept: found", ok, "not found", bad)
if __name__ == "__main__" and __import__("sys").argv[1:] == ["labels"]: labels()
elif __name__ == "__main__":
    cnt, last = {}, {}
    for r in range(2, 13):
        for mid in itertools.product("01", repeat=r-2):
            if "000" in "".join(mid): continue
            for a, b in ("11", "12", "21", "22"):
                w = a + "".join(mid) + b; g, sp = build(w); n = len(g)
                if n > 20: continue
                c = cnt.setdefault(n, [0, 0]); p = passes(g, range(n)); c[0] += n; c[1] += len(p)
    print("caterpillars: nodes, (tree, x) pairs, not excluded; largest S that passed", big[0])
    for n in sorted(cnt): print(n, *cnt[n])
    g = [[]]                                           # README 36: three unlike limbs at one root, 36 nodes
    for w in ("01010101", "0101020", "01020100"):
        p = 0
        for c in w:
            v = len(g); g.append([p]); g[p].append(v)
            for _ in range(int(c)): g[v].append(len(g)); g.append([v])
            p = v
    print("36-node tree of README 36:", len(g), "nodes,", "not excluded" if passes(g, [-1], 8) else "excluded")
    cnt = {}
    for r in range(3, 13):
        for t in itertools.product("01L", repeat=r):
            w = "".join(t)
            if "000" in w: continue
            n = r + w.count("1") + 2*w.count("L")
            if n > 14 and r > 9 : continue
            g, sp = build(w); c = cnt.setdefault((n), [0, 0]); p = passes(g, [sp[0]], 5); c[0] += 1; c[1] += len(p)
    print("lobsters, x = spine end (sizes above 14: spines of at most 9 nodes only)")
    for n in sorted(cnt): print(n, *cnt[n])
