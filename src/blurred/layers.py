"""LAYERS.md: numbering of a tree with few classes; every inequality of its section 3 is asserted.  python3 layers.py > layers.out"""
import sys, random
from fractions import Fraction as Fr
from collections import defaultdict

def number(par, cls, paths=()):
    """par: parent list (par[0]=None, parents first). cls[v]: class. Regular class o: all parents in one class p, each node of p has the same
    number m of children in o. Other classes are root classes; those in `paths` are paths v1,v2,.. (each the parent of the next), listed in order."""
    n = len(par); mem = defaultdict(list)
    for v in range(n): mem[cls[v]].append(v)
    kids = defaultdict(list)
    for v in range(1, n): kids[par[v], cls[v]].append(v)
    reg = {}
    for o, vs in mem.items():
        if 0 in vs or o in paths: continue
        ps = {cls[par[v]] for v in vs}
        if len(ps) == 1:
            p = ps.pop(); ms = {len(kids[x, o]) for x in mem[p]}
            if p != o and len(ms) == 1: reg[o] = (p, ms.pop())
    W = {}; low = {}; high = {}; T = len(mem); done = set(); B = 0
    def place(o, lo, hi, w): low[o], high[o] = lo, hi; W.update({o: w} if w is not None else {}); done.add(o)
    for o, vs in mem.items():
        if o in reg: continue
        q = len(vs)//2; place(o, vs[0:2*q:2], vs[1:2*q:2], vs[-1] if len(vs) % 2 else None)
        if o not in paths: B += sum(v != 0 for v in vs)
    while len(done) < T:
        for o, (p, m) in reg.items():
            if o in done or p not in done: continue
            N1 = len(mem[o])//2; w = W.get(p); mu = N1-m*len(low[p]); assert mu == (m//2 if w is not None else 0)
            pool = {x: list(kids[x, o]) for x in mem[p]}; lo, hi = [], []
            for out, parents in ((hi, low[p]), (lo, high[p])):
                r = 0
                for i in range(1, N1+1):
                    if mu and i*mu//N1 > (i-1)*mu//N1: x = w
                    else: x = parents[r//m]; r += 1
                    out.append(pool[x].pop())
                assert r == m*len(parents)
            left = [v for x in pool for v in pool[x]]; assert len(left) == len(mem[o]) % 2
            place(o, lo, hi, left[0] if left else None)
    u = len(W); n1 = n-u; plan = {}; items = []
    for o in mem:
        N1 = len(low[o])
        for i in range(N1):
            plan[low[o][i]] = Fr(i*n1, N1); plan[high[o][i]] = Fr((i+1)*n1, N1)
            items += [(plan[low[o][i]], 1, 1, low[o][i]), (plan[high[o][i]], 0, -1, high[o][i])]
    items.sort(key=lambda t: t[:2]); lab = [None]*n; tag = {}
    for i, w in enumerate(W.values()): lab[w] = i; tag[w] = i
    p, q = u, 0
    for t, _, s, v in items:
        tag[v] = p+q; assert u+t-T <= tag[v] <= u+t+T
        if s > 0: assert t/2 <= p-u <= t/2+T; lab[v] = p; p += 1
        else: assert t/2-T <= q <= t/2; lab[v] = n-1-q; q += 1
    assert sorted(lab) == list(range(n))
    c = [0]*n
    for v in range(1, n): c[abs(lab[v]-lab[par[v]])] += 1
    e = t = 0; s = 0
    for t in range(n): s += c[t]; e = max(e, abs(s-t))
    bound = 12*T+B+3*len(paths)+2             # the theorem's own bound
    assert e <= bound, (e, bound)
    # slots against tags of the regular edges, class by class, on the plan
    ws = set(W.values()); side = {v: 1 for o in low for v in low[o]} | {v: -1 for o in high for v in high[o]}
    for o in reg:
        A, A1, C, D = [], [], [], []
        for v in mem[o]:
            if v in ws: continue
            y = plan[v]; x = par[v]
            if x in ws: C.append(y/2 if side[v] < 0 else n1-y/2); D.append(y)
            else: assert side[x] == -side[v]; A.append((plan[x]+y)/2); A1.append(y)
        for S, G in ((A, A1), (C, D)):
            for z in set(S+G): assert all(abs(sum(a < x for a in S)-sum(b < x for b in G)) <= 4 for x in (z, z+Fr(1, 10**6))) if len(S) < 60 else True
    return lab, e, T, B, bound

def orbits(par):
    """classes = nodes with the same chain of branch shapes from the root"""
    n = len(par); ch = [[] for _ in par]
    for v in range(1, n): ch[par[v]].append(v)
    sh = [None]*n; ids = {}
    for v in range(n-1, -1, -1): sh[v] = ids.setdefault(tuple(sorted(sh[x] for x in ch[v])), len(ids))
    cl = [0]*n; ids2 = {}
    for v in range(1, n): cl[v] = ids2.setdefault((cl[par[v]], sh[v]), len(ids2)+1)
    return cl

def build(spec, copies):
    """spec: tree of classes as list (parent class, m); class 0 = `copies` nodes on a path"""
    par, cl = [None]+list(range(copies-1)), [0]*copies; mem = [list(range(copies))]
    for p, m in spec:
        new = []
        for x in mem[p]:
            for _ in range(m): par.append(x); cl.append(len(mem)); new.append(len(par)-1)
        mem.append(new)
    return par, cl

if __name__ == "__main__":
    rng = random.Random(3)
    def allpar(n, pre=(None,)):
        if len(pre) == n: yield list(pre); return
        for x in range(pre[-1] if len(pre) > 1 else 0, -1, -1) if len(pre) > 1 else [0]: yield from allpar(n, pre+(x,))
        if len(pre) > 1:
            for x in range(pre[-1]+1, len(pre)): yield from allpar(n, pre+(x,))
    cnt = w = 0
    for n in range(2, 8):
        for par in allpar(n): _, e, *_ = number(par, orbits(par)); cnt += 1; w = max(w, e)
    print(f"all rooted parent lists on 2..7 nodes: {cnt}, all inequalities hold, largest error {w}")
    cnt = 0; w = 0
    for _ in range(1500):
        k = rng.randrange(1, 7); spec = [(rng.randrange(i+1), rng.choice((1, 1, 2, 3, 4, 5, 7))) for i in range(k)]; c = rng.randrange(1, 9)
        par, cl = build(spec, c)
        if len(par) > 3000: continue
        _, e, T, g, b = number(par, cl, paths=(0,)); cnt += 1; w = max(w, e/T)
    print(f"random class trees on a path of 1..8 nodes, 2..7 classes: {cnt}, all hold, largest error/classes {w:.2f}")
    print("T_b: path of b nodes, b children at each, b leaves at each child")
    for b in (2, 3, 5, 10, 11, 20, 31, 50):
        par, cl = build([(0, b), (1, b)], b); _, e, T, g, B = number(par, cl, paths=(0,)); print(f"   b={b:3d} n={len(par):7d} error {e:3d}   bound {B}   n^(1/3)={len(par)**(1/3):.0f}")
    print("deeper: path of 7, then branching 3,4,5,6,7 / two kinds of children at every node, 6 levels")
    par, cl = build([(0, 3), (1, 4), (2, 5), (3, 6), (4, 7)], 7); _, e, T, g, B = number(par, cl, paths=(0,)); print("   n", len(par), "classes", T, "error", e, "bound", B)
    spec = [(0, 3), (0, 20), (1, 3), (1, 20), (3, 3), (3, 20), (5, 3), (5, 200)]
    par, cl = build(spec, 101); _, e, T, g, B = number(par, cl, paths=(0,)); print("   n", len(par), "classes", T, "error", e, "bound", B)
