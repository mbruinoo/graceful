#!/usr/bin/env python3 -u
"""Checks for CLIMB.md: at least ceil(10n/13) different lengths.
  g++ -O3 -pthread -o box box.cpp && ./box > box.out
  g++ -O3 -o best13 best13.cpp && python3 climb.py
best13.cpp only searches; every numbering is re-checked here."""
import itertools, subprocess, random, sys, math
sys.path.insert(0, "../five7")
from check import lengths, all_trees
from recipe import colour, side, induced, as_list, nest, amalgam, star, comet, sizes, mk, randtree
from branch import R, size, edges, unrooted, BAD

need = lambda n: (10*n+12)//13
T = lambda s: (5*s+1)//3 if s else 0
BADU = {unrooted(t): k for k, t in BAD.items()}

def certify(items, what, mode=0):
    inp = "".join("%s %d %s -1\n" % (i, len(p)+1, " ".join(map(str, p))) for i, p in items)
    out = subprocess.run(["./best13", str(mode), "60", "400000"], input=inp, capture_output=True, text=True, check=True).stdout.split("\n")
    labs = []
    for (name, p), line in zip(items, out):
        t = line.split(); assert t[0] == name
        lab = [int(a) for a in t[3:]]
        n = len(p)+1
        c = lengths(p, lab) if mode == 0 else len({abs(lab[i]-lab[p[i-1]]) for i in range(1, n)})
        assert c >= min(n-1, need(n)), (what, name, c)
        labs.append(lab)
    return labs

# ---------- the branches ----------
irr = []
for n in range(1, 9):
    for t in R[n]:
        if all(c in irr for c in t) and (n < 4 or unrooted(t) in BADU): irr.append(t)

def table(t):
    """for each depth of the root: the best bipartite numbering with the root's colour high"""
    E, col = edges(t); n = len(col)
    hi = [v for v in range(n) if col[v] == 0]; lo = [v for v in range(n) if col[v] == 1]
    res = {}; lab = [0]*n
    for P in itertools.permutations(range(len(lo), n)):
        for v, x in zip(hi, P): lab[v] = x
        d = n-1-lab[0]
        for Q in itertools.permutations(range(len(lo))):
            for v, x in zip(lo, Q): lab[v] = x
            c = len({abs(lab[u]-lab[v]) for u, v in E})
            if d not in res or c > res[d][0]: res[d] = (c, lab[:])
    return res
TAB = {t: table(t) for t in irr}
def wbl(t):
    w = size(t); col = edges(t)[1]; b = col.count(0); s = {TAB[t][d][0] for d in range(b)}
    assert len(TAB[t]) == b and len(s) == 1          # every depth, same number of lengths
    return w, b, w-s.pop()
# the eight classes of box.cpp, in its order
CLASSES = [(3,1,1), (3,2,1), (4,1,1), (4,2,1), (4,3,1), (7,4,2), (8,4,2), (8,5,2)]
assert {wbl(t) for t in irr if size(t) >= 3} == set(CLASSES)

# the order in which the classes of box.cpp are nested: 0 = as listed (small branches first); the others are
# only used to shorten the finite list, and are just as valid
ORDERS = [list(range(8))]
for key in (lambda i: (-CLASSES[i][1]/CLASSES[i][0], CLASSES[i][0]), lambda i: (CLASSES[i][1]/CLASSES[i][0], CLASSES[i][0]),
            lambda i: (CLASSES[i][1], CLASSES[i][0]), lambda i: (CLASSES[i][0], -CLASSES[i][1])):
    ORDERS.append(sorted(range(8), key=key))
ORDERS += [list(range(7, -1, -1))] + [random.Random(j).sample(range(8), 8) for j in range(40)]

def H_value(mix, order=0):
    """nesting with z numbered 0; mix = how many of each class"""
    seq = [i for i in ORDERS[order] for _ in range(mix[i])]
    W = sum(CLASSES[i][0] for i in seq)
    S = set(itertools.accumulate(CLASSES[i][0] for i in seq[:-1]))
    C = h = loss = 0
    for i in seq:
        w, b, l = CLASSES[i]; loss += l
        h += any(C+d in S for d in range(b)); C += b
    return W-loss+h

def H_best(mix):
    return max((H_value(mix, o), -o) for o in range(len(ORDERS)))

def H_number(branches, order=0):
    """branches: list of (rooted tree shape, list of node names in the order of edges(shape)). z numbered 0."""
    key = lambda br: ORDERS[order].index(CLASSES.index(wbl(br[0])))
    branches = sorted(branches, key=key)
    W = sum(size(t) for t, _ in branches)
    S = set(itertools.accumulate(size(t) for t, _ in branches[:-1]))
    lab = {}; C = D = 0; low = 1                      # C: high numbers used, D: low numbers used
    for t, names in branches:
        w, b, _ = wbl(t); a = w-b
        d = next((d for d in range(b) if C+d in S), 0)
        f = TAB[t][d][1]
        for v, x in zip(names, f):
            lab[v] = 1+D+x if x < a else (W-C-b+1)+(x-a)
        C += b; D += a
    return lab

# ---------- the finite box ----------
SHAPES = [[t for t in irr if size(t) >= 3 and wbl(t) == c] for c in CLASSES]

def trees_of(mix, s, t):
    """all trees with this mix: a class may hold branches of more than one shape"""
    per = [list(itertools.combinations_with_replacement(SHAPES[i], mix[i])) for i in range(8)]
    for pick in itertools.product(*per):
        yield tree_of([sh for c in pick for sh in c], s, t)

def tree_of(shapes, s, t):
    par = []
    def add(shape, up):
        par.append(up); me = len(par)
        for c in shape: add(c, me)
    for sh in shapes: add(sh, 0)
    for _ in range(s): add(((),), 0)
    for _ in range(t): add((), 0)
    return par

def bound_check():
    """section 4: the hand bound on the number of caught lengths, on random mixes"""
    for _ in range(20000):
        mix = [random.choice([0, 0, 1, 2, 3, 7, 20, 60]) for _ in range(8)]
        nc, ns, G = mix[0]+mix[1], sum(mix[2:5]), sum(mix[5:])
        W = sum(m*c[0] for m, c in zip(mix, CLASSES)); L = sum(m*c[2] for m, c in zip(mix, CLASSES))
        assert H_value(mix)-(W-L) >= nc/3+ns/4+G/2-2.5, mix
    print("hand bound of section 4: holds on 20,000 random mixes")

def cherry_check():
    """section 7: z and q (odd) branches 'node with two leaves': (5q+1)/2 lengths"""
    for q in range(1, 400, 2):
        par, lab, a = [], [2*q], 2*q+1                 # z first; z's colour takes a-1-x, the roots a+y
        for i in range(q):
            y = (q-1)//2+i if i <= (q-1)//2 else i-(q+1)//2
            par.append(0); c = len(par); lab.append(a+y)
            for x in (i+1, q+i+1): par.append(c); lab.append(a-1-x)
        assert lengths(par, lab) == (5*q+1)//2, q
    print("section 7: z with q two-leaf branches, q odd < 400: (5q+1)/2 lengths")

def box_check():
    rows = [list(map(int, l.split())) for l in open("box.out")]
    fail = []
    for r in rows:
        assert need(1+r[8])-r[9] < 9        # so no s >= 70 or t >= 40 can be short
        mix, W, H = r[:8], r[8], r[9]
        assert H == H_value(mix) and W == sum(m*c[0] for m, c in zip(mix, CLASSES))
        for s in range(0, 80):
            for t in range(0, 40):
                n = 1+W+2*s+t
                if n >= 17 and H+T(s)+t < need(n) and H_best(mix)[0]+T(s)+t < need(n):
                    assert s < 70 and t < 30
                    fail.append((mix, s, t))
    print("short mixes:", len(rows), "-> (mix, s, t) on 17 nodes or more still short after trying other nesting orders:", len(fail),
          "largest nodes", max(1+sum(m*c[0] for m, c in zip(mix, CLASSES))+2*s+t for mix, s, t in fail))
    items = [("b%d_%d" % (i, j), p) for i, f in enumerate(fail) for j, p in enumerate(trees_of(*f))]
    print("   as trees (every shape in every class):", len(items))
    for i in range(0, len(items), 2000): certify(items[i:i+2000], "box")
    print("   all reach ceil(10n/13)")

# ---------- the whole recipe ----------
def rooted_shape(adj, v, up):
    """(shape, names) with names in the order of edges(shape)"""
    kids = sorted((rooted_shape(adj, u, v) for u in adj[v] if u != up), key=lambda k: k[0])
    return tuple(k[0] for k in kids), [v]+[x for k in kids for x in k[1]]

def is_bad(adj, S):
    if len(S) not in (4, 7, 8): return False
    A = induced(adj, S)
    canon = lambda v, up: tuple(sorted(canon(u, v) for u in A[v] if u != up))
    return min(canon(v, None) for v in A) in BADU

def as_cert(adj):
    order, par = as_list(adj, next(iter(adj)))
    return dict(zip(order, certify([("x", par)], "piece")[0]))

stats = {"joins": 0, "stars": 0, "star certificates": 0}
def number(whole):
    col = colour(whole); sys.setrecursionlimit(100000)
    def go(adj):
        n = len(adj)
        assert not is_bad(adj, list(adj))
        if n <= 16: return as_cert(adj)
        order, up, sz = sizes(adj)
        good = []
        for v in order[1:]:
            a, b = sz[v], n-sz[v]
            if a < 4 or b < 4: continue
            if a <= 8 and is_bad(adj, side(adj, v, up[v])): continue
            if b <= 8 and is_bad(adj, side(adj, up[v], v)): continue
            good.append((min(a, b), v))
            if min(a, b) > n//8: break
        if good:
            v = max(good)[1]; u = up[v]; stats["joins"] += 1
            return nest(go(induced(adj, side(adj, v, u))), go(induced(adj, side(adj, u, v))), col)
        z = next(z for z in order if all((sz[y] if up[y] == z else n-sz[z]) <= 8 for y in adj[z]))
        br = [rooted_shape(adj, y, z) for y in adj[z]]
        assert all(sh in TAB for sh, _ in br), "a branch is not in the list"
        big = [b for b in br if size(b[0]) >= 3]
        paths = [tuple(b[1]) for b in br if size(b[0]) == 2]
        leaves = [b[1][0] for b in br if size(b[0]) == 1]
        mix = [0]*8
        for sh, _ in big: mix[CLASSES.index(wbl(sh))] += 1
        stats["stars"] += 1
        H_, o = H_best(mix); o = -o
        if H_value(mix) + T(len(paths)) + len(leaves) >= need(n): H_, o = H_value(mix), 0
        if H_+T(len(paths))+len(leaves) < need(n):
            stats["star certificates"] += 1
            return as_cert(adj)
        hcol = dict(col)
        P = amalgam(star(z, leaves), comet(z, paths, hcol), z, hcol)
        if not big: return P
        H = H_number(big, o); H[z] = 0
        return amalgam(P, H, z, col)
    f = go(whole)
    order, par = as_list(whole, next(iter(whole)))
    c = lengths(par, [f[v] for v in order])
    assert c >= need(len(whole)), (len(whole), c)
    return c

def random_star(n):
    """a centre with random small branches from the list"""
    par = []
    def add(shape, up):
        par.append(up); me = len(par)
        for c in shape: add(c, me)
    kinds = random.sample(irr, random.randrange(1, 5))
    while len(par)+1 < n: add(random.choice(kinds), 0)
    return mk(par)

if __name__ == "__main__":
    random.seed(3)
    print("irreducible branches:", len(irr), "in", len(set(wbl(t) for t in irr)), "classes of (nodes, root's colour, lost)")
    for n, trees in all_trees(16):
        if n < 4: continue
        good, bad = [], []
        for i, p in enumerate(trees):
            (bad if is_bad(mk(p), list(range(n))) else good).append(("%d_%d" % (n, i), p))
        certify(good, "base")
        if bad: certify(bad, "bad trees, any numbering", mode=1)
        print("all %d trees on %d nodes: ok; %d of them on the list of five (graceful)" % (len(trees), n, len(bad)))
    bound_check()
    cherry_check()
    box_check()
    w = 9
    for _ in range(3000):
        adj = random_star(random.choice([17, 18, 20, 25, 30, 50, 100, 300]))
        w = min(w, number(adj)/len(adj))
    print("3000 random centre trees: lowest share %.4f" % w, stats)
    for n in (17, 30, 100, 1000, 20000):
        for kind in range(4):
            w = 9
            for _ in range(60 if n <= 100 else (5 if n <= 1000 else 1)):
                adj = randtree(n, kind)
                if len(adj) >= 4 and not is_bad(adj, list(adj)): w = min(w, number(adj)/len(adj))
            print("random kind %d, about %d nodes: lowest share %.4f" % (kind, n, w))
    print(stats)
    print("ALL CHECKS PASSED")
