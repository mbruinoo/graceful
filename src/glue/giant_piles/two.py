#!/usr/bin/env python3
"""Theorem U of notes/zero_giant_piles.md, carried out: two large piles p, q on any small tree, 0 on any node v that is no leaf.
The tree is given first, then numbered by the rows of section 8 of the page (the row is drawn among those that fit), then tested from its edges.
usage: two.py all n scale [part parts] | two.py trees seed"""
import random, sys, collections, itertools
from three import Tree, Clash, FORM, flat, plan_all, test
from next import next_row

def rows(t, q, p):
    """which rows fit; q is a pile nearest to v (or v)"""
    v = t.v; S = {v}; Q = [v]+t.up(q, S)[0]; L = len(Q)-1; qs = set(Q)
    w, s = t.up(p, qs); arm = w[:-1]; m = len(arm); i = Q.index(s); inner = qs | set(w)
    kids = lambda x: [y for y in t.adj[x] if y not in inner]
    R = []
    if s == q:
        if m == 0: R = ['edge']
        elif m >= 2: R = ['two']
        else:
            if kids(arm[0]): R.append('helper')
            if L: R.append('mirror')                                  # v has a further branch
            elif any(len(t.adj[y]) > 1 for y in kids(q)): R.append('at q')
            elif not kids(arm[0]): R.append('near')                                     # v = q with leaves only, and one bare node between the piles
    elif m: R = ['twin']
    elif i == L-1:                                                     # both piles next to z = s
        if kids(s): R.append('helper z')
        if any(len(t.adj[y]) > 1 for y in kids(q)): R.append('deep q')
        if any(len(t.adj[y]) > 1 for y in kids(p)): R.append('deep p')
        if any(len(t.adj[y]) > 2 for y in kids(q)): R.append('half')

        lows = [x for j, x in enumerate(Q[:-1]) if (L-j) % 2 == 0]; tops = [x for j, x in enumerate(Q[:-2]) if (L-j) % 2]
        if any(kids(x) for x in lows) or any(len(t.adj[y]) > 1 for x in tops for y in kids(x)): R.append('low branch')
        elif not R and L > 1: R.append('leaves')                       # every branch is a leaf at a top node (one on the side of v)
        if L > 1 and not L % 2 and not any(kids(x) for x in tops+[s]) and all(len(t.adj[y]) == 1 for x in Q+[p] for y in kids(x)): R.append('leaves')
    if s == q and m == 1 or s != q and m == 0 and i == L-1: R.append('next')
    return Q, L, arm, m, s, i, inner, kids, R

def attempt(t, q, p, rnd, stats, rowset=None):
    Q, L, arm, m, s, i0, inner, kids, R = rows(t, q, p); v, N = t.v, t.N
    if rowset: R = [r for r in R if r in rowset]
    if not R: raise Clash('no row')
    row = rnd.choice(R); num = {}; sign = {}
    if row == 'near': stats[row] += 1; return near(t, q, p, arm[0], rnd)
    if row == 'next': f = next_row(t, q, p, rnd); stats[row] += 1; return f
    first = None
    if s != q and arm and rnd.random() < .5:                           # the first node of the arm goes to the opposite end as well
        first, arm = (i0+1, arm[0]), arm[1:]; s = first[1]; m -= 1
        R = ['twin'] if m else ['helper z'] if kids(s) else []
        if rowset: R = [r for r in R if r in rowset]
        if not R: raise Clash('no row')
        row = rnd.choice(R)
    if row == 'leaves': stats[row] += 1; return leaves_row(t, Q, rnd)
    # ends: the way Q in zigzag; some children of its nodes go to the opposite end, before the next node
    seq = []; side = [i % 2 for i in range(L+1)]; onend = []
    for i, x in enumerate(Q):
        if i:
            k = [y for y in kids(Q[i-1]) if y not in t.size]; c = rnd.sample(k, min(len(k), rnd.choice((0, 0, 1, 1, 2))))
            if row == 'mirror' and i == 1 and len(c) == len(kids(v)): c = c[1:]
            if row == 'helper z' and Q[i-1] == s and len(c) == len(kids(s)): c = c[1:]
            if first and first[0] == i: c = c+[first[1]]; rnd.shuffle(c)
            seq += [(y, side[i]) for y in c]; onend += [y for y in c if y != s]
        seq.append((x, side[i]))
    sq = side[L]; low = [x for x, b in seq if b == sq]; top = [x for x, b in seq if b != sq]; e = len(low)-1
    for i, x in enumerate(low): num[x] = i-e
    for i, x in enumerate(top): num[x] = N-e-i
    M = N-e-len(top); tau = len(seq)+3; T = rnd.randrange(8*tau, 16*tau); P = M-T; g0 = None
    off = lambda x: [y for y in kids(x) if y not in num]
    def setn(x, a):
        if a in num.values() or x in num or not 1 <= a <= M: raise Clash('taken')
        num[x] = a
    groups_at = []                                                     # (list of (child, sign)), class)
    merged = set()
    def merge(nodes, g):
        """nodes with class +g or -g: their branches are grouped together"""
        merged.update(nodes); groups_at.append((nodes, g))
    c = rnd.randrange(2*tau, 6*tau)
    if row == 'low branch':
        cand = [(x, y) for x in num if num[x] < 0 for y in t.adj[x] if y not in num and y not in inner and y not in t.size]
        if not cand: raise Clash('low')
        k2 = rnd.choice((1, 2)); v2, f = rnd.choice(cand); P = num[s]+k2*num[v2]      # class of z = class of v2, or twice that
    elif row == 'deep q': P = rnd.randrange(52*N//100, 64*N//100)
    elif row == 'deep p': P = (N-T)//2-rnd.randrange(3)
    elif row == 'half': k0 = rnd.randrange(2, 12*tau); P = num[s]-2*k0
    if P <= 20*tau or t.size[p] > P-2*tau: raise Clash('p too large')
    num[p] = P
    def owed(h, ns, g=None):
        """the last node has class h, not paid. A node with something left over takes a free t and one of its own children t-h"""
        i = 0
        while i < len(ns):
            x = ns[i]; r = rest[x]
            if r:
                for _ in range(200):
                    a = rnd.randrange(P); k = list(r[0]) if isinstance(r[0], tuple) else [r[0]]
                    vals = [a, (a-h) % P]+([half((a-h) % P)] if len(k) == 2 else [])
                    if None not in vals and free(vals): break
                else: raise Clash('arm')
                for y, b in zip([x]+k, vals): setn(y, b)
                rest[x] = r[1:]; h = a; i += 1
            elif len(ns)-i >= 3 and not rest[ns[i+1]] and not rest[ns[i+2]] and rnd.random() < .7:
                for _ in range(200):
                    a = rnd.randrange(P); vals = [a, (a-h) % P, (2*a-h) % P]
                    if free(vals): break
                else: raise Clash('triple')
                for y, b in zip(ns[i:i+3], vals): setn(y, b)
                h = vals[2]; i += 3
            else: h = 2*h % P; setn(x, h); i += 1
    half = lambda g: g//2 if g % 2 == 0 else (g+P)//2 if P % 2 else None
    def free(vals):
        cl = [min(a, P-a) for a in vals]; old = {min(a % P, -a % P) for a in num.values()}
        return 0 not in cl and len(set(cl)) == len(cl) and not old & set(cl) and all(2*a != P for a in cl)
    allk = {x: [y for y in t.adj[x] if t.par[y] == x] for x in range(t.n)}
    groups, rest = plan_all(list(reversed(t.order)), {x: [y for y in allk[x] if y not in inner and y not in onend] for x in range(t.n)})
    def twice(v, f, g):
        """one child of v or f with nothing left over gets twice the class of v"""
        k = [(y, x) for x in (v, f) for y in allk[x] if y not in num and y not in inner and y not in onend and not rest[y]]
        if not k: raise Clash('twice')
        y, x = rnd.choice(k); h = 2*g % P; setn(y, h); stats[row+', twice'] += 1; return h
    if row == 'two': setn(arm[0], P+c); setn(arm[1], c); merge([arm[0], arm[1]], c); owed(c, arm[2:])
    elif row == 'helper':
        e1 = rnd.choice(kids(arm[0])); setn(arm[0], P+c); setn(e1, c); merge([arm[0], e1], c)
    elif row == 'mirror':
        f = rnd.choice(off(v)); g = num[v]; setn(f, g+P if g < 0 else g-P)
        if rnd.random() < .5: setn(arm[0], -g if g < 0 else 2*P-g)
        else: h = twice(v, f, g); setn(arm[0], P-h)
        merge([v, f], g % P)
    elif row == 'at q':
        e1 = rnd.choice([y for y in kids(q) if len(t.adj[y]) > 1]); z1 = rnd.choice([y for y in t.adj[e1] if y != q])
        setn(e1, P+c); setn(z1, c); setn(arm[0], P-c); merge([e1, z1, arm[0]], c)
    elif row == 'twin':
        g = num[s]; setn(arm[0], g+P if g < 0 else g-P); merge([s, arm[0]], g % P); k = off(arm[0])
        if m > 1 and k and rnd.random() < .5: setn(rnd.choice(k), 2*g % P); setn(arm[1], 3*g % P); owed(3*g % P, arm[2:]); stats['twin, 2 and 3'] += 1
        else: owed(g % P, arm[1:])
    elif row == 'helper z':
        g = num[s]; e1 = rnd.choice(off(s)); setn(e1, g+P if g < 0 else g-P); merge([s, e1], g % P)
    elif row == 'low branch':
        g = num[v2]; setn(f, g+P)
        if k2 == 2: twice(v2, f, g)
        merge([v2, f], g % P)
    elif row == 'half':                                                # z = P+2k, a node e beside q at P+k, two of its children at k and 2k
        e1 = rnd.choice([a for a in kids(q) if len(t.adj[a]) > 2]); f, f2 = rnd.sample([a for a in t.adj[e1] if a != q], 2)
        setn(e1, P+k0); setn(f, k0); setn(f2, 2*k0); merge([e1, f], k0); merge([s, f2], 2*k0)
    elif row in ('deep q', 'deep p'):
        h = q if row == 'deep q' else p; y = num[s]-P if h == q else num[s]-2*P
        e1 = rnd.choice([a for a in kids(h) if len(t.adj[a]) > 1]); f = rnd.choice([a for a in t.adj[e1] if a != h])
        l = [a for a in t.adj[f] if a != e1]
        if l and rnd.random() < .5:
            setn(e1, 3*P-2*y if h == q else 2*y); setn(f, P-y if h == q else y); l = rnd.choice(l); setn(l, 2*P-y if h == q else P+y); merge([f, l], y)
            stats[row+', longer'] += 1
        else: setn(e1, 2*P-y if h == q else P+y); setn(f, P-y if h == q else y); merge([e1, f], y)
    # the branches
    inv = lambda a: pow(a, -1, P) if P % a else None
    i3, i5 = inv(3), inv(5); used = set(num.values()); E = t.E
    if len(used) < len(num): raise Clash('core')
    ul = [abs(num[a]-num[b]) for a, b in E if a in num and b in num]
    if len(set(ul)) < len(ul) or 0 in ul: raise Clash('core')
    ul = set(ul); M2 = M
    def lf(R, g):
        if not R: return [], []
        if len(R) == 2: return flat(R), [None]*4 if i5 is None else [3*g*i5, 2*g*i5, g*i5, 4*g*i5]
        if isinstance(R[0], tuple): return list(R[0]), [None]*2 if i3 is None else [g*i3, 2*g*i3]
        return [R[0]], [half(g % P)]
    def put(ns, rs):
        loc = {}
        for x, r in zip(ns, rs):
            if r is None: return False
            r = r*sign.get(x, 1) % P
            if r in used or r in loc.values() or r == 0 or 2*r == P: return False
            loc[x] = r
        Ls = []
        for x in ns:
            y = t.par[x]; l = abs(loc[x]-(loc[y] if y in loc else num[y])); Ls.append(l)
            if not 0 < l <= M2 or 2*l == P or l == P: return False
        if len(set(Ls)) < len(Ls) or ul & set(Ls): return False
        used.update(loc.values()); ul.update(Ls); num.update(loc); return True
    todo = []
    def joint(make):
        for _ in range(300):
            ns, rs = make(rnd.randrange(1, P), rnd.randrange(1, P))
            if put(ns, rs): todo.extend(ns); return
        raise Clash('no free number')
    def mk(G, g):
        def make(a, y):
            ns = flat(G[1:]); rs = FORM[G[0]](g, a, y)
            for w, r in list(zip(ns, rs)):
                m2 = lf([a2 for a2 in rest[w] if (a2[0] if isinstance(a2, tuple) else a2) not in ns], r % P); ns = ns+m2[0]; rs = rs+m2[1]
                for b in m2[0]: sign[b] = sign.get(w, 1)
            return ns, rs
        return make
    core = list(num)
    for nodes, g in groups_at:                                         # branches of nodes of class g, -g together
        ks = [y for x in nodes for y in t.adj[x] if y not in num and y not in inner and t.par[y] == x]
        sg = {y: (1 if num[x] % P == g % P else -1) for x in nodes for y in ks if t.par[y] == x}
        def spread(y, a):
            sign[y] = a
            for b in allk[y]: spread(b, a)
        for y in ks: spread(y, sg[y])
        fake = {x: allk[x] for x in range(t.n)}; fake['*'] = ks
        G2, R2 = plan_all([x for x in reversed(t.order)]+['*'], {x: [y for y in k if y not in inner and y not in num] for x, k in fake.items()})
        for G in G2['*']: joint(mk(G, g))
        if R2['*']: joint(lambda a, y: lf(R2['*'], g))
    for x in core:
        if x in merged: continue
        g = num[x]
        if g % P == 0:
            for y in allk[x]:
                if y not in num: joint(lambda a, b: (lambda m2: ([y]+m2[0], [a]+m2[1]))(lf(rest[y], a)))
        else:
            fake = {y: [b for b in allk[y] if b not in inner and b not in num] for y in range(t.n)}; fake['*'] = [y for y in allk[x] if y not in num and y not in inner]
            G2, R2 = plan_all(list(reversed(t.order))+['*'], fake); r = R2['*']
            for G in G2['*']: joint(mk(G, g))
            if r: joint(lambda a, b: lf(r, g))
    while todo:
        x = todo.pop()
        for G in groups[x]:
            if flat(G[1:])[0] not in num: joint(mk(G, num[x]))
    if len(num) < t.n: raise Clash('forgotten')
    # the leaves: number x has length x at q and |x-P| at p
    fn = [x not in used for x in range(M+1)]; fl = [x not in ul for x in range(M+1)]; fn[0] = fl[0] = False
    assert sum(fn) == sum(fl); byn = {}; byl = {}
    bad = [l for l in range(1, M+1) if fl[l] and not fn[l]]; fr = {x for x in range(1, M+1) if fn[x] and not fl[x]}
    for l0 in bad:
        prev = {l0: None}; st = [l0]; end = None
        while st and end is None:
            l = st.pop()
            for who, x in (('p', P-l), ('p', P+l), ('q', l)):
                if not 1 <= x <= M or not fn[x]: continue
                if x in fr: end = (l, x, who); break
                l2 = byn.get(x, x)
                if l2 not in prev: prev[l2] = (l, x, who); st.append(l2)
        if end is None: raise Clash('no matching')
        l, x, who = end; fr.discard(x)
        while True:
            byl[l] = (x, who); byn[x] = l
            if prev[l] is None: break
            l, x, who = prev[l]
    leaves = []; isq = set()
    for l in range(1, M+1):
        if fl[l]:
            x, who = byl.get(l, (l, 'q')); leaves.append((who, x)); 
            if who == 'q': isq.add(x)
    need = t.size[p]-sum(w == 'p' for w, x in leaves)
    if need < 0: raise Clash('p too small')
    flip = set()
    if need % 2:
        if P % 2 or P//2 not in isq: raise Clash('odd sum')
        flip.add(P//2); need -= 1
    for a in range(1, (P+1)//2):
        if need and a in isq and P-a in isq: flip |= {a, P-a}; need -= 2
    if need: raise Clash('p too large')
    stats[row] += 1
    fin = [(p if w == 'p' or x in flip else q, x) for w, x in leaves]
    return {x: (a+e if sq == 0 else N-a-e) for x, a in num.items()}, [(h, x+e if sq == 0 else N-x-e) for h, x in fin]

def leaves_row(t, Q, rnd):
    """z = the node before q on Q is next to both piles; everything else is leaves at v, x2, x4, ... By hand: three formulas"""
    L = len(Q)-1; i = (L-1)//2; lo = L % 2; v, z = t.v, Q[-2]; N = t.N; own = {x: [y for y in t.adj[x] if y not in Q and y not in t.size] for x in t.size}
    (P1, a), (P2, b) = sorted([(x, c+len(own[x])) for x, c in t.size.items()], key=lambda c: (c[1], c[0]))
    lvs = {x: [y for y in t.adj[x] if y not in Q and y not in t.size] for x in Q[:-1]}; free = None
    if a % 2 == b % 2 == 0 or L % 2 == 0: A, B, d = (P1, a), (P2, b), None
    elif i % 2 == 0 and b == a+1: A, B, d = (P1, a), (P2, b), 0; A, B = (A, B) if a % 2 == 0 or (a+b+3)//2 % 2 == 0 else (B, A)
    elif i % 2: (A, B) = ((P1, a), (P2, b)) if a % 2 else ((P2, b), (P1, a)); d = 1
    else: A, B, d = (P1, a), (P2, b), 2
    if d is not None: free = lvs[v][0]
    seq = []
    for j, x in enumerate(Q[:-1]): seq += [(y, j % 2) for y in (lvs[Q[j-1]] if j else []) if y != free]+[(x, j % 2)]
    low = [x for x, s in seq if s == lo]+[B[0]]; top = [x for x, s in seq if s != lo]; e = len(low)-1
    num = {x: j-e for j, x in enumerate(low)}; num.update({x: N-e-j for j, x in enumerate(top)}); Z = num[z]; lv = []
    a = A[1]
    if not d:
        if Z % 2 or a % 2 and Z % 4: raise Clash('leaves')
        P = Z//2; num[A[0]] = P                       # Z = 2P; pairs x, P-x
        lv += [(A[0], x) for c in range(1, a//2+1) for x in (c, P-c)]
        if a % 2: lv.append((A[0], P//2))
        if free is not None: num[free] = P+i//2                          # as long as its own number
    else:
        if d == 1: f = Z+(i-2-a)//2; ch = [(Z-1, f), (Z+i-f, 1)]
        else:
            f = Z+i//2-2-a
            if (Z-f) % 2: f += 1; lv.append((A[0], 1))
            ch = [(Z-2, f), (Z+i-f, 2)]
        num[A[0]] = d; num[free] = f; lv += [(A[0], x) for s0, s1 in ch for x in range(s0, s1, -d)]
    got = {x for _, x in lv} | set(num.values()); lv += [(B[0], x) for x in range(1, Z) if x not in got]
    for h in own:                                                     # leaves of the small tree at the two piles
        for y in own[h]: j = next(j for j, c in enumerate(lv) if c[0] == h); num[y] = lv.pop(j)[1]
    return {x: (N-e-c if top[0] == v else c+e) for x, c in num.items()}, [(h, N-e-x if top[0] == v else x+e) for h, x in lv]
def near(t, q, p, x, rnd):
    """q on 0, p on 1, the rest at p numbered from p as origin with the same set of numbers and lengths, x after it, then the leaves of q"""
    kids = {a: [b for b in t.adj[a] if t.par[b] == a] for a in range(t.n)}; X = t.N-2-t.size[q]-sum(a != x for a in kids[q])
    h = {}
    for a in reversed(t.order): h[a] = 1+max([h[b] for b in kids[a]], default=-1)
    num = {p: 0}; used = {0}; lens = set(); todo = []
    def put(par, vals):
        L = [abs(a-num[par[b]]) for b, a in vals]; A = [a for b, a in vals]
        if min(A) <= 0 or max(A) > X or len(set(A)) < len(A) or len(set(L)) < len(L) or used & set(A) or lens & set(L): return False
        num.update(vals); used.update(A); lens.update(L); todo.extend(b for b, a in vals); return True
    for b in kids[p]:
        if not X >> h[b]: raise Clash('near')
        for _ in range(300):
            if put(t.par, [(b, rnd.randrange(1, (X >> h[b])+1) << h[b])]): break
        else: raise Clash('near')
    while todo:
        a = todo.pop(); k = kids[a]; g = num[a]
        for i in range(0, len(k)-1, 2):
            w = max(h[k[i]], h[k[i+1]])
            for _ in range(300):
                y = rnd.randrange(0, (g >> w)+1) << w
                if put(t.par, [(k[i], y), (k[i+1], g-y)]): break
            else: raise Clash('near')
        if len(k) % 2 and not put(t.par, [(k[-1], g//2)]): raise Clash('near')
    assert used-{0} == lens
    f = {a: c+1 for a, c in num.items()}; f[q] = 0; f[x] = X+2; lv = [(p, a+1) for a in range(1, X+1) if a not in used]; c = X+3
    for b in kids[q]:
        if b != x: f[b] = c; c += 1
    return f, lv+[(q, a) for a in range(c, t.N+1)]
def solve(t, rnd, stats, tries=5000, rowset=None):
    d = min(t.dist[x] for x in t.size); near = sorted(x for x in t.size if t.dist[x] == d); why = collections.Counter()
    for k in range(tries):
        q = rnd.choice(near); p = next(x for x in t.size if x != q)
        try: f, lv = attempt(t, q, p, rnd, stats, rowset)
        except Clash as c: why[str(c)] += 1; continue
        try: test(t, f, lv)
        except AssertionError: print('BUG', t.E, t.size, 'v', t.v, 'q', q, f if len(f) < 20 else '', len(lv), dict(stats)); raise
        return k+1
    return dict(why)
def exhaustive(n, scale, part=0, parts=1, mod=4):
    import networkx as nx
    rnd = random.Random(n); stats = collections.Counter(); tr = collections.Counter(); seen = set(); fails = collections.defaultdict(list); tot = 0
    for i0, T0 in enumerate(nx.nonisomorphic_trees(n)):
        if i0 % parts != part: continue
        for p, q in itertools.combinations(range(n), 2):
            for v in range(n):
                if T0.degree(v) == 1 and v not in (p, q): continue
                if sorted(T0[v]) == sorted((p, q)) and all(T0.degree(y) == 1 for y in range(n) if y not in (p, q, v)): continue     # D(a,b), v its middle
                for A, B in itertools.product(range(mod), repeat=2):
                    nx.set_node_attributes(T0, {x: '%d%s' % (x == v, A if x == p else B if x == q else '-') for x in T0}, 'c')
                    key = nx.weisfeiler_lehman_graph_hash(T0, node_attr='c', iterations=n)
                    if key in seen: continue
                    seen.add(key); b = int(scale*400)*mod
                    for ra, rb in ((1, 1), (1, 3), (3, 1)):
                        t = Tree(n, T0.edges, {p: ra*b+A, q: rb*b+B}, v); tot += 1; k = solve(t, rnd, stats)
                        if isinstance(k, dict): fails[tuple(T0.edges), p, q, v].append((A, B, ra, rb, k))
                        else: tr[min(k.bit_length(), 9)] += 1
    print(f'two.py all {n}'+(f' (part {part+1} of {parts})' if parts > 1 else '')+f': {tot} cases, not labelled {sum(map(len, fails.values()))} in {len(fails)} positions; attempts (2^k)', dict(sorted(tr.items())), dict(stats))
    for k, x in fails.items(): print('   ', k, len(x), [y[:4] for y in x][:6], x[0][4], rows(Tree(n, k[0], {k[1]: 1, k[2]: 1}, k[3]), *sorted((k[1], k[2]), key=lambda a: Tree(n, k[0], {}, k[3]).dist[a]))[-1])
def many(runs, seed):
    """random rests with 6 to 24 nodes, two piles, v any node that is no leaf; ratio of the piles up to 12"""
    rnd = random.Random(seed); stats = collections.Counter(); tr = collections.Counter(); bad = done = 0; dist = collections.Counter()
    while done < runs:
        n = rnd.choice((6, 8, 10, 12, 16, 24)); deep = rnd.choice((0, .5, .9)); E = [((i-1 if rnd.random() < deep else rnd.randrange(i)), i) for i in range(1, n)]
        deg = collections.Counter(x for e in E for x in e); p = rnd.randrange(n); t0 = Tree(n, E, {}, p); D = rnd.choice((1, 2, 2, 2, 3, 4)); far = [x for x in range(n) if t0.dist[x] == D]
        if not far: continue
        q = rnd.choice(far); v = rnd.choice([x for x in range(n) if deg[x] > 1 or x in (p, q)])
        if t0.dist[q] == 2 and deg[v] == 2 and p in t0.adj[v] and q in t0.adj[v] and all(deg[x] == 1 for x in range(n) if x not in (p, q, v)): continue     # D(a,b)
        b = 2000*(1+n//8)**2; t = Tree(n, E, {p: b*rnd.choice((1, 1, 2, 5, 12))+rnd.randrange(8), q: b*rnd.choice((1, 1, 2, 5, 12))+rnd.randrange(8)}, v)
        k = solve(t, rnd, stats, 3000); done += 1; dist[t0.dist[q]] += 1
        if isinstance(k, dict): bad += 1; print('not labelled', E, t.size, v, k, rows(t, *sorted((p, q), key=lambda x: t.dist[x]))[-1], flush=True)
        else: tr[k.bit_length()] += 1
    print(f'two.py: labelled {runs-bad} of {runs}; distance of the piles', dict(sorted(dist.items())), 'attempts (2^k)', dict(sorted(tr.items())), dict(stats))
if __name__ == '__main__':
    if sys.argv[1] == 'all': exhaustive(int(sys.argv[2]), float(sys.argv[3]), *map(int, sys.argv[4:]))
    else: many(int(sys.argv[1]), int(sys.argv[2]))
