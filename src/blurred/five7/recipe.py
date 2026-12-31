#!/usr/bin/env python3 -u
"""The whole recipe of FIVE_SEVENTHS.md, run on real trees; every numbering is re-checked.  python3 recipe.py"""
import random, subprocess, sys, math
from check import lengths, need, alpha, T, D, all_trees

def best(par, root=-1, mode=0):
    inp = "x %d %s %d\n" % (len(par)+1, " ".join(map(str, par)), root)
    out = subprocess.run(["./best", str(mode), "60", "400000"], input=inp, capture_output=True, text=True, check=True).stdout.split()
    return [int(a) for a in out[3:]]

# A tree is a dict node -> set of neighbours. A numbering is a dict node -> 0..n-1.
def colour(adj):
    s = next(iter(adj)); col = {s: 0}; st = [s]
    while st:
        v = st.pop()
        for u in adj[v]:
            if u not in col: col[u] = 1-col[v]; st.append(u)
    return col

def side(adj, start, block):
    seen = [start]; st = [(start, block)]
    while st:
        v, up = st.pop()
        for u in adj[v]:
            if u != up: seen.append(u); st.append((u, v))
    return seen

def induced(adj, S): S = set(S); return {v: adj[v] & S for v in S}

def as_list(adj, first):
    order = [first]; idx = {first: 0}; par = []
    for v in order:
        for u in sorted(adj[v]):
            if u not in idx: idx[u] = len(order); order.append(u); par.append(idx[v])
    return order, par

def certificate(adj, root=None, mode=0):
    order, par = as_list(adj, root if root is not None else next(iter(adj)))
    return dict(zip(order, best(par, 0 if root is not None else -1, mode)))

# Rosa-Siran, Lemma 1: two trees joined by an edge (or simply placed one around the other)
def nest(f1, f2, col):
    lo = col[min(f1, key=f1.get)]
    if col[min(f2, key=f2.get)] != lo: f2 = {v: len(f2)-1-l for v, l in f2.items()}
    a1 = sum(col[v] == lo for v in f1)
    out = {v: l if col[v] == lo else l+len(f2) for v, l in f1.items()}
    out.update({v: l+a1 for v, l in f2.items()})
    return out

def reverse(f, col):
    lo = col[min(f, key=f.get)]; a = sum(col[v] == lo for v in f)
    return {v: a-1-l if col[v] == lo else len(f)+a-1-l for v, l in f.items()}

# Rosa-Siran, Lemma 2: two trees sharing the node z, both numbering z with 0
def amalgam(f1, f2, z, col):
    assert f1[z] == 0 == f2[z]
    a1 = sum(col[v] == col[z] for v in f1)
    g = reverse(f1, col)
    out = {v: l if col[v] == col[z] else l+len(f2)-1 for v, l in g.items() if v != z}
    out.update({v: l+a1-1 for v, l in f2.items()})
    return out

def star(z, leaves):                         # z numbered 0
    f = {z: 0}
    for i, v in enumerate(leaves, 1): f[v] = i
    return f

def comet(z, paths, col):                    # Rosa-Siran, Proposition 3, reversed: z numbered 0
    m = len(paths)
    if m == 0: return {z: 0}
    t, d = divmod(m, 3); f = {z: m}
    for i, (v, w) in enumerate(paths, 1):
        f[v] = 2*m+1-i
        f[w] = i+t if i <= t else (i-t-1 if i <= 2*t+1 else i-1)
    g = reverse(f, col)
    assert len({abs(g[v]-g[z]) for v, w in paths} | {abs(g[v]-g[w]) for v, w in paths}) >= T(m)
    return g

def rs_tree(z, cherries, ends, col):         # Rosa-Siran, Proposition 5, reversed: z numbered 0
    q, r = len(cherries), len(ends)
    if q+r == 0: return {z: 0}
    f = {z: 2*q+r}
    for i, (x, a, b) in enumerate(cherries, 1):
        f[x] = 2*q+r+i; f[a] = 2*q+r-(2*i-1); f[b] = 2*q+r-2*i
    for i, (y, v, w) in enumerate(ends, 1):   # z - y - v - w
        f[y] = 3*q+r+i; f[v] = r-i
    for i, (y, v, w) in enumerate(ends, 1):   # the second end of v_i is y_{r+i}, swapped for r even
        j = i
        if r % 2 == 0: j = i+1 if i < r else 1
        f[ends[i-1][2]] = 3*q+r+r+j
    g = reverse(f, col)
    used = set()
    for x, a, b in cherries: used |= {abs(g[x]-g[z]), abs(g[x]-g[a]), abs(g[x]-g[b])}
    for y, v, w in ends: used |= {abs(g[y]-g[z]), abs(g[y]-g[v]), abs(g[v]-g[w])}
    assert len(used) >= alpha(q, r), (q, r, len(used), alpha(q, r))
    return g

def branches(adj, z):
    """sort the branches at z: (comets, cherries, ends, paths2, leaves)"""
    K, Q, R, S, L = [], [], [], [], []
    for y in sorted(adj[z]):
        B = side(adj, y, z); kids = [u for u in adj[y] if u != z]
        if len(B) == 1: L.append(y)
        elif len(B) == 2: S.append((y, kids[0]))
        elif len(B) == 3 and len(kids) == 2: Q.append((y, kids[0], kids[1]))
        elif len(B) == 3:
            v = kids[0]; R.append((y, v, next(u for u in adj[v] if u != y)))
        else:
            assert len(B) == 7 and len(kids) == 3 and all(len(side(adj, v, y)) == 2 for v in kids), "not the shape"
            K.append((y, [(v, next(u for u in adj[v] if u != y)) for v in kids]))
    return K, Q, R, S, L

def d_tree(z, K, S):                         # section 3, z numbered 0
    par, lab = D(len(K), len(S))
    names = [z]
    for v, w in S: names += [v, w]
    for c, paths in K:
        names.append(c)
        for v, w in paths: names += [v, w]
    return dict(zip(names, lab))

def centre_tree(adj, z, col):
    K, Q, R, S, L = branches(adj, z); n = len(adj); k, q, r, s, t = map(len, (K, Q, R, S, L))
    if k == 0:                               # an end tree
        if alpha(q, r)+T(s)+t >= need(n):
            st = amalgam(star(z, L), comet(z, S, col), z, col)
            return amalgam(st, rs_tree(z, Q, R, col), z, col)
        return certificate(adj)
    if q+r == 0:
        if k in (2, 4):
            Sk = certificate(induced(adj, [z]+[v for c, _ in K for v in side(adj, c, z)]), z)
        else: Sk = d_tree(z, K, [])
        st = amalgam(star(z, L), comet(z, S, col), z, col)
        return amalgam(Sk, st, z, col)
    D_ = d_tree(z, K, S); P = amalgam(star(z, L), rs_tree(z, Q, R, col), z, col)
    cand = amalgam(D_, P, z, col)
    if size(adj, cand) >= need(n): return cand
    assert k <= 9
    if 5*k+alpha(q, r)+T(s)+t >= need(n):
        st = amalgam(star(z, L), comet(z, S, col), z, col)
        f = amalgam(st, rs_tree(z, Q, R, col), z, col)
        for c, paths in K: f = nest(comet(c, paths, col), f, col)
        return f
    core = induced(adj, [v for v in adj if v not in L])
    return amalgam(star(z, L), certificate(core, z), z, col)

def size(adj, f): return len({abs(f[v]-f[u]) for v in adj for u in adj[v]})

def sizes(adj):
    s = next(iter(adj)); order = [s]; up = {s: None}
    for v in order:
        for u in adj[v]:
            if u != up[v]: up[u] = v; order.append(u)
    sz = {v: 1 for v in adj}
    for v in reversed(order[1:]): sz[up[v]] += sz[v]
    return order, up, sz

def is7(adj, S):
    if len(S) != 7: return False
    A = induced(adj, S)
    c = [v for v in S if len(A[v]) == 3]
    return len(c) == 1 and all(len(A[v]) == 2 for v in A[c[0]])

def number(whole, verbose=False):
    """the recipe; returns a numbering of the tree (iterative, pieces nested by Lemma 1)"""
    col = colour(whole)
    sys.setrecursionlimit(100000)
    def go(adj):
        n = len(adj)
        assert not is7(adj, list(adj))
        if n <= 14: return certificate(adj)
        order, up, sz = sizes(adj)
        good = []
        for v in order[1:]:
            a, b = sz[v], n-sz[v]
            if a < 4 or b < 4: continue
            if a == 7 and is7(adj, side(adj, v, up[v])): continue
            if b == 7 and is7(adj, side(adj, up[v], v)): continue
            good.append((min(a, b), v))
            if min(a, b) > n//8: break
        if good:
            v = max(good)[1]; u = up[v]
            return nest(go(induced(adj, side(adj, v, u))), go(induced(adj, side(adj, u, v))), col)
        # no good edge: find the centre z
        def big(z): return [y for y in adj[z] if (sz[y] if up[y] == z else n-sz[z]) >= 4]
        for z in order:
            ok = True
            for y in big(z):
                B = side(adj, y, z)
                if not is7(adj, B) or sum(u != z for u in adj[y]) != 3: ok = False; break
            if ok: return centre_tree(adj, z, col)
        raise AssertionError("no centre: the case analysis is wrong")
    f = go(whole)
    par_order, par = as_list(whole, next(iter(whole)))
    c = lengths(par, [f[v] for v in par_order])
    assert c >= need(len(whole)), (len(whole), c)
    return c

def mk(par):
    adj = {i: set() for i in range(len(par)+1)}
    for i, p in enumerate(par, 1): adj[i].add(p); adj[p].add(i)
    return adj

def randtree(n, kind):
    if kind == 0: return mk([random.randrange(i) for i in range(1, n)])
    if kind == 1: return mk([random.randrange(max(0, i-3), i) for i in range(1, n)])
    if kind == 2: return mk([0 if random.random() < .5 else random.randrange(i) for i in range(1, n)])
    par = []                                  # small branches hung at few nodes
    hubs = [0]
    while len(par)+1 < n:
        h = random.choice(hubs); c = len(par)+1; par.append(h)
        ty = random.randrange(8)
        if ty == 0:
            for _ in range(3): v = len(par)+1; par.append(c); par.append(v)
        elif ty == 1: par += [c, c]
        elif ty == 2: par += [c, len(par)+1]
        elif ty == 3: par.append(c)
        elif ty == 4 and random.random() < .1: hubs.append(c)
    return mk(par)

if __name__ == "__main__":
    from check import build
    random.seed(1)
    worst = 9
    # centre trees with every mix, small and large
    cnt = 0
    for _ in range(1500):
        big = random.random() < .1
        k = random.randrange(1, 40 if big else 7)
        q, r, s, t = (random.randrange(0, 40 if big else 5) if random.random() < .6 else 0 for _ in range(5-1))
        adj = mk(build(k, q, r, s, t))
        if len(adj) < 15: continue
        c = number(adj); worst = min(worst, c/len(adj)); cnt += 1
    print("centre trees:", cnt, "lowest share", round(worst, 4))
    worst = 9
    for q in range(0, 9):
        for r in range(0, 9):
            for s in range(0, 9):
                for t in (0, 1, 2, 5, 9):
                    if 1+3*q+3*r+2*s+t < 15: continue
                    adj = mk(build(0, q, r, s, t)); c = number(adj); worst = min(worst, c/len(adj))
    print("end trees with q, r, s <= 8: lowest share", round(worst, 4))
    for n, trees in all_trees(16):
        if n >= 15:
            w = min(number(mk(p))/n for p in trees)
            print("all %d trees on %d nodes: lowest share %.4f" % (len(trees), n, w))
    for n in (30, 100, 1000, 20000):
        for kind in range(4):
            w = 9
            for _ in range(40 if n <= 100 else (5 if n <= 1000 else 1)):
                adj = randtree(n, kind); w = min(w, number(adj)/len(adj))
            print("random kind %d, about %d nodes: lowest share %.4f" % (kind, n, w))
    for m in (2, 10, 300):                    # chains of 7-node trees joined middle to middle
        par = []; prev = None
        for _ in range(m):
            c = 0 if prev is None else len(par)+1
            if prev is not None: par.append(prev)
            for _ in range(3): v = len(par)+1; par.append(c); par.append(v)
            prev = c
        print("chain of %d copies: share %.4f" % (m, number(mk(par))/len(mk(par))))
    seven = mk(build(0, 0, 0, 3, 0))
    f = certificate(seven, mode=1); print("the 7-node tree, any numbering:", size(seven, f), "lengths")
    g = certificate(seven); print("the 7-node tree, bipartite:", size(seven, g), "lengths (search)")
    print("RECIPE HOLDS")
