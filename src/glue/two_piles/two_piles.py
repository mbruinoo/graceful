#!/usr/bin/env python3
"""Two giant piles p, q on any small tree, 0 on any node v that is no leaf: the list of cases of notes/zero_two_piles.md carried out.
For each tree the case, and so the row, is FIXED by the list (no second row is ever tried); only free numbers are drawn again after a clash.
usage: two_piles.py all n size [part parts] | two_piles.py trees seed | two_piles.py ways trees seed"""
import random, sys, collections, itertools
from core import Tree, Clash, Gap, Ends, Classes, test
from steps import shift1, shift2
EXCHANGE = PICK = F6 = None                                                  # set by written.py

def span(t, a, b):
    """a free distance between a and b times n; for small piles (only then) it is drawn from 1 upwards"""
    m = min(t.size.values()); n = t.n
    return random.randrange(a*n, b*n) if m >= 100*n else random.randrange(1, max(3, m))
def clean(t, K): return [y for y in K if not t.two(y) and not t.rest[y]]

def clean_tree(t0):
    """clean counting: a leaf of the rest at a pile belongs to the pile"""
    at = {x: h for h in t0.size for x in t0.adj[h] if len(t0.adj[x]) == 1 and x not in t0.size and x != t0.v}      # leaves of the rest at a pile belong to the pile
    keep = [x for x in range(t0.n) if x not in at]; name = {x: i for i, x in enumerate(keep)}
    t = Tree(len(keep), [(name[a], name[b]) for a, b in t0.E if a in name and b in name], {name[h]: c+sum(y == h for y in at.values()) for h, c in t0.size.items()}, name[t0.v])
    return t, at, keep

def solve(t0, rnd, stats=None, tries=4000):
    t, at, keep = clean_tree(t0)
    row = None; why = collections.Counter()
    for k in range(tries):
        try: row, (f, lv) = attempt(t, rnd)
        except Clash as c: why[str(c)] += 1; continue
        except ValueError:                                               # an empty range: the pile is too small for this draw
            if min(t.size.values()) >= 100*t.n: raise
            continue
        f = {keep[i]: a for i, a in f.items()}; lv = [(keep[h], a) for h, a in lv]
        for x, h in at.items(): j = next(j for j, c in enumerate(lv) if c[0] == h); f[x] = lv.pop(j)[1]
        test(t0, f, lv)
        if stats is not None: stats[row+getattr(t, 'note', '')] += 1
        return k+1
    return dict(why)

def attempt(t, rnd):
    v = t.v; p, q = sorted(t.size, key=lambda x: -len(t.up(x, {v})[0]))     # q is a nearest pile
    Q = [v]+t.up(q, {v})[0]; w, s = t.up(p, set(Q)); arm = w[:-1]; m = len(arm); D = len(w)+len(Q)-1-Q.index(s)
    inner = set(Q) | set(w); kids = lambda x: [y for y in t.ch[x] if y not in inner]
    if D == 2 and s != q:                                                # the node z between the piles lies on the way from v
        z = s; Q = Q[:-1]; offW = [x for x in t.W if x not in inner]
        if kids(z):
            if offW: return 'A1 steps, z has a branch', shift1(t, rnd, Q, {}, *rnd.sample([p, q], 2))
            return 'A2 class, z has a branch', rows(t, rnd, Q+[q], [], p, z, 'z')
        if z == v: return middle(t, rnd, z, p, q, offW, kids)
        return bare(t, rnd, Q, z, p, q, offW, kids)
    if D == 2 and not kids(arm[0]):
        if len(Q) > 1: return 'B2 class, mirror', rows(t, rnd, Q, arm, p, q, 'mirror')
        e = [y for y in kids(q) if kids(y)]
        if e: return 'B3 class, v = q with a deep branch', at_q(t, rnd, Q, arm[0], p, q, e, kids)
        return 'B4 v = q with leaves only', near(t, rnd, q, p, arm[0])
    if D == 1: return 'C1 class, piles adjacent', rows(t, rnd, Q, arm, p, q, 'edge')
    if s == q: return ('B1 class, helper' if D == 2 else 'C2 class, long arm at q'), rows(t, rnd, Q, arm, p, q, 'helper' if D == 2 else 'two')
    if D == 4 and m == 1 and not kids(arm[0]) and kids(Q[-2]):           # exchange the names, so that the inner node with a branch is on the arm
        x = Q[-2]; Q = Q[:-2]+w; arm = [x]; p, q = q, p
    return 'C3 class, twin', rows(t, rnd, Q, arm, p, s, 'twin')

# ---------------------------------------------------------------- class rows with P free
def rows(t, rnd, Q, arm, p, s, kind):
    """the piles are Q[-1] on 0 and p on P = M+1-T, T free. P is even, unless a 2 is left over at a low node: then P is odd and the parity is set there"""
    q = Q[-1]; v = Q[0]; inner = set(Q) | set(arm) | {p}; L = len(Q)-1; kids = lambda x: [y for y in t.ch[x] if y not in inner]
    low = lambda i: (L-i) % 2 == 0; push = collections.defaultdict(list); merged = []; how = {}; i0 = Q.index(s) if s in Q else None
    left = {i: t.plan(kids(x))[1] for i, x in enumerate(Q[:-1])}
    special = {'mirror': 0, 'twin': i0, 'z': i0}.get(kind)
    awk = [i for i in left if low(i) and i != special and any(isinstance(a, tuple) for a in left[i])]; odd = bool(awk)
    for i in left:
        if i == special: continue
        if left[i] and not isinstance(left[i][0], tuple): push[i] += left[i]
    start = None; j0 = rnd.choice(awk) if awk else None
    if kind == 'twin':
        x = arm[0]; K = t.plan(kids(s)+kids(x))[1]; one = len(K) == 1 and not isinstance(K[0], tuple); m = len(arm); sl = low(i0)
        if odd and sl:
            for y in left[i0]: push[i0].append(y[0] if isinstance(y, tuple) else y)
            if m >= 2: start = 's1 out'
            elif kids(x): start = 's1 out, child'
            else: start = 'twin'
            if start != 'twin': push[i0].append(x)
        elif one and not odd:
            ks = [y for y in K if y in kids(s)] or (clean(t, kids(s))[:1] if kids(s) else [])
            if kids(s):
                assert ks; push[i0].append(ks[0]); start = 'twin'
            elif m >= 2 and not t.plan(kids(arm[1]))[1]: start = '2 and 3'
            elif m >= 2: start = 's1 out'; push[i0].append(x)
            else: start = 's1 out, child'; push[i0].append(x)
        else: start = 'twin'
    if kind == 'z':                                                      # only used when no node off the way has even degree
        if odd or any(t.two(y) for y in kids(s)): raise Gap('z')
        e = rnd.choice(kids(s)); K = [y for y in kids(s) if y != e]
        if len(K) % 2: push[i0].append(K[0])
    plan = EXCHANGE(t, Q, left, awk, kind, start) if EXCHANGE and odd else None      # written.py: section 4 decides, nothing is drawn
    if plan:
        for i in awk: push[i] += [y[0] for y in left[i] if y[0] != plan.get('stay')]
    elif odd:                                                              # all 2s left over at low nodes go to the other end, but for one
        for i in awk:
            k = list(left[i])
            if i == j0 and (kind != 'mirror' or not low(0)) and rnd.randrange(2): k = k[1:]; how[Q[i]] = None
            push[i] += [y[0] for y in k]
    E = Ends(t, Q, push); n = t.n; T = span(t, 40, 80); M = E.M; P = M+1-T
    if PICK: P = PICK(t, M, odd, plan, -E.num[t.par[plan['stay']]] if plan and 'stay' in plan else 0)
    elif (P % 2 == 1) != odd: P -= 1
    C = Classes(t, rnd, E.num, M, P, q, p); c = 2*max(1, span(t, 2, 15)//2)+(odd and rnd.randrange(2)); g = C.num
    for x in how: how[x] = rnd.choice('BH' if start == 'twin' and low(i0) and g[x] == -3 else 'AB')
    t.note = (', '+start if start else '')+(', P odd '+''.join(how.values()) if odd else '')
    def near_p(a): return a+P if a < 0 else a-P
    if kind == 'two': C.put(arm[0], P+c, True); C.put(arm[1], c); merged.append([arm[0], arm[1]]); C.owed(c, arm[2:])
    elif kind == 'helper': e = rnd.choice(kids(arm[0])); C.put(arm[0], P+c, True); C.put(e, c); merged.append([arm[0], e])
    elif kind == 'z': C.put(e, near_p(g[s]), True); merged.append([s, e])
    elif kind == 'mirror':
        b = [y for y in t.ch[v] if y not in inner and y not in g]; f = rnd.choice(b); a = g[v]; r = a % P; C.put(f, near_p(a), True); merged.append([v, f])
        K = t.plan(C.off(v)+C.off(f))[1]
        if K and not isinstance(K[0], tuple) and not odd: C.put(K[0], 2*r); r = 2*r % P
        z = P-r
        if a < 0 and P+z <= M and not EXCHANGE and rnd.randrange(2): z += P                # two numbers for z of the two parities
        C.put(arm[0], z, True)
    elif kind == 'twin':
        x = arm[0]
        if start == 'twin': C.put(x, near_p(g[s]), True); merged.append([s, x]); C.owed(g[x] % P, arm[1:])
        elif start == '2 and 3': r = g[s] % P; C.put(x, near_p(g[s]), True); C.put(K[0], 2*r); C.put(arm[1], 3*r); merged.append([s, x]); C.owed(3*r % P, arm[2:])
        elif start == 's1 out': C.put(arm[1], near_p(g[x]), True); merged.append([x, arm[1]]); C.owed(g[arm[1]] % P, arm[2:])
        else: e = rnd.choice(kids(x)); C.put(e, near_p(g[x]), True); merged.append([x, e])
    if plan: C.exchange = dict(plan, z=arm[0] if kind == 'mirror' and a < 0 else None)
    return E.out(*C.fill(merged, how))

def at_q(t, rnd, Q, z, p, q, e, kids):
    E = Ends(t, Q); n = t.n; M = E.M; P = PICK(t, M, False, None, 0) if PICK else (M+1-span(t, 40, 80))//2*2; c = 2*max(1, span(t, 2, 15)//2); e = rnd.choice(e); f = rnd.choice(kids(e))
    C = Classes(t, rnd, E.num, M, P, q, p); C.put(e, P+c, True); C.put(f, c); C.put(z, P-c); return E.out(*C.fill([[e, f]]))

def near(t, rnd, q, p, z):
    """q on 0, p on 1, then everything at p, then z, then the leaves of q"""
    h = {}; num = {p: 0}; A = t.size[p]; X = t.N-2-t.size[q]-sum(y != z for y in t.ch[q])
    for a in reversed(t.order): h[a] = 1+max([h[b] for b in t.ch[a]], default=-1)
    todo = [p]; used = {0}; lens = set()
    while todo:
        x = todo.pop(); K = list(t.ch[x]); g = num[x]
        def put(ns, rs):
            ls = [abs(g-r) for r in rs]
            if used & set(rs) or len(set(rs)) < len(rs) or lens & set(ls) or len(set(ls)) < len(ls) or min(rs) < 1: raise Clash('taken')
            num.update(zip(ns, rs)); used.update(rs); lens.update(ls); todo.extend(ns)
        while K and x == p:
            y = K.pop()
            if not X >> h[y]: raise Clash('pile too small for halving')
            put([y], [rnd.randrange(1, (X >> h[y])+1) << h[y]])
        while len(K) > 1: a, b = K.pop(), K.pop(); k = max(h[a], h[b]); r = rnd.randrange(0, (g >> k)+1) << k; put([a, b], [r, g-r])
        if K: put(K, [g//2])
    lv = [(p, a+1) for a in range(1, X+1) if a not in used]; f = {x: a+1 for x, a in num.items()}; f[q] = 0; f[z] = X+2; c = X+3
    for y in t.ch[q]:
        if y != z: f[y] = c; c += 1
    return f, lv+[(q, a) for a in range(c, t.N+1)]

# ---------------------------------------------------------------- v itself is the node between the piles, and bare
def middle(t, rnd, z, p, q, offW, kids):
    deep = [h for h in (p, q) if any(kids(y) for y in kids(h))]; other = {p: q, q: p}
    if not deep: raise Gap('D(a,b)')
    if offW: h = rnd.choice(deep); return 'D1 steps', shift1(t, rnd, [z], {}, other[h], h)
    for h in deep:
        if t.N % 2 == 0 or h not in t.W: break                           # the deep pile on 0, a node with two children beside it
    else: return 'D2 steps, parity', shift1(t, rnd, [z], {}, other[h], h)
    k = span(t, 2, 20); P = t.N-2*k; p = other[h]; e = rnd.choice([y for y in kids(h) if kids(y)]); f, f2 = rnd.sample(kids(e), 2); E = Ends(t, [z, h])
    C = Classes(t, rnd, E.num, E.M, P, h, p); C.put(e, P+k, True); C.put(f, k); C.put(f2, 2*k); return 'D3 class, half', E.out(*C.fill([[e, f]], sure=True))

# ---------------------------------------------------------------- v further out, z bare
def bare(t, rnd, Q, z, p, q, offW, kids):
    l = len(Q)-1; n = t.n; other = {p: q, q: p}; top = lambda i: (l-i) % 2 == 0; N = t.N
    K = {i: kids(Q[i]) for i in range(l)}; lows = [i for i in K if K[i] and not top(i)]; tops = [i for i in K if K[i] and top(i)]
    deeps = [h for h in (p, q) if any(kids(y) for y in kids(h))]; inW = [h for h in (p, q) if h in t.W]
    def even(push, skip=()):
        """every other end node gets an even number of branches"""
        for i in K:
            if i not in skip and (len(K[i])-len(push[i])) % 2: push[i].append(next(y for y in K[i] if y not in push[i]))
    def low_row(x, two, push):
        """low node x with a child f on x+P; z = P-x (one child more, h, when two: z = P-2x)"""
        E = Ends(t, Q+[q], push); g = -E.num[x]; P = E.M+1-(2 if two else 1)*g
        ks = [y for y in K.get(Q.index(x), []) if y not in E.num] if x in Q else t.ch[x]
        f = next(y for y in ks if y in t.W) if offW else rnd.choice(ks)
        h = rnd.choice(t.ch[f] if offW else [y for y in ks if y != f]) if two else None
        a, b = p, q                                                       # a goes on P
        if P % 2 and len(inW) == 1: a = other[inW[0]] if offW else inW[0]; b = other[a]
        if b != q: E = Ends(t, Q+[b], push)
        C = Classes(t, rnd, E.num, E.M, P, b, a); C.put(f, P-g)
        if two: C.put(h, P-2*g)
        return E.out(*C.fill([[x, f]], sure=True))
    P0 = collections.defaultdict(list)
    if offW:
        if tops: return 'E1 steps, a top node has a branch', shift1(t, rnd, Q, {}, *rnd.sample([p, q], 2))
        if deeps: h = rnd.choice(deeps); return 'E2 steps, deep pile', shift1(t, rnd, Q, {}, other[h], h)
        ds = [(i, y) for i in lows for y in K[i] if t.ch[y] and any(x != y for x in offW)]
        if ds: i, y = rnd.choice(ds); return 'E3 steps, a deep child goes up', shift1(t, rnd, Q, {i: [y]}, *rnd.sample([p, q], 2))
        w = offW[0]; i = next(i for i in lows if w in K[i]); P0[i] = [y for y in K[i] if y != w]; even(P0, (i,))
        return 'E4 class, one node of even degree', low_row(Q[i], True, P0)
    c = [i for i in lows if len(K[i]) > 1]
    if c: i = rnd.choice(c); even(P0); return 'F1 class, low node with two branches', low_row(Q[i], True, P0)
    c = [(i, y) for i in tops for y in K[i] if t.ch[y]]
    if c:
        i, f = rnd.choice(c); P0[i] = [f]; even(P0); return 'F2 class, deep child of a top node', low_row(f, True, P0)
    cls = {}
    for i in lows:
        R = collections.defaultdict(list); even(R, (i,)); E = Ends(t, Q+[q], R); cls[i] = -E.num[Q[i]]
        if cls[i] % 2 or inW: return 'F3 class, low node with one branch', low_row(Q[i], False, R)
    alldeep = deeps or any(t.ch[y] for i in K for y in K[i]); push_all = {i: list(K[i]) for i in K}
    if not inW and not alldeep:
        E = Ends(t, Q+[q], push_all); Z = E.M+1; a = min(p, q, key=t.size.get)
        if Z % 2: raise Gap('2P')
        if a != p: E = Ends(t, Q+[other[a]], push_all)
        C = Classes(t, rnd, E.num, E.M, Z//2, other[a], a); return 'F4 class, z = 2P', E.out(*C.fill())
    J = max(tops, default=None); u = None if J is None else (l-J)//2
    if not lows and len(inW) == 2 and u % 2 == 0:
        f = K[J][0]; push_all[J] = K[J][1:]; h = rnd.choice([p, q]); return 'F5 steps of two', shift2(t, rnd, Q, push_all, other[h], h, f)
    # steps of one: some choice of pushes has a tuner and an even sum
    if F6: R, o = F6(t, rnd, Q, K, lows, tops, deeps, inW, p, q); return 'F6 steps, even sum (%d in W)' % len(inW), shift1(t, rnd, Q, R, *o)
    ok = []
    for c in itertools.product(*[range(len(K[i])+1) for i in K]):
        R = {}
        for i, k in zip(K, c): R[i] = sorted(K[i], key=lambda y: -len(t.ch[y]))[:k]
        tun = any(len(R[i]) < len(K[i]) for i in tops) or any(t.ch[y] for i in lows for y in R[i])
        for o in ([p, q], [q, p]):
            if tun or o[1] in deeps:
                E = Ends(t, Q+[o[1]], {**R, l: [o[0]]}, 1)
                if sum(E.num[x]+E.e for x in t.W) % 2 == 0: ok.append((R, o))
    if not ok: raise Gap('no even sum')
    R, o = rnd.choice(ok); return 'F6 steps, even sum (%d in W)' % len(inW), shift1(t, rnd, Q, R, *o)

def positions(n):
    import networkx as nx
    seen = set()
    for T in nx.nonisomorphic_trees(n):
        for p, q in itertools.combinations(range(n), 2):
            for v in range(n):
                if T.degree(v) == 1 and v not in (p, q): continue
                if sorted(T[v]) == [p, q] and all(T.degree(y) == 1 for y in range(n) if y not in (p, q, v)): continue     # D(a,b), v its middle
                nx.set_node_attributes(T, {x: '%d%s' % (x == v, 'p' if x in (p, q) else '-') for x in T}, 'c')
                key = nx.weisfeiler_lehman_graph_hash(T, node_attr='c', iterations=n)
                if key not in seen: seen.add(key); yield list(T.edges), p, q, v

def small(n, top, mx):
    """every position, piles from 2 leaves up: from which size on does the fixed row always work?"""
    rnd = random.Random(n); bad = collections.Counter(); tot = 0; worst = collections.Counter(); import time
    for E, p, q, v in positions(n):
        for A in range(2, top+1):
            for B in range(2, top+1):
                if min(A, B) > mx: continue
                t = Tree(n, E, {p: A, q: B}, v); tot += 1
                try: k = solve(t, rnd, None, 400); r = None
                except Gap as g: k = None; r = str(g)
                if not isinstance(k, int): bad[min(A, B)] += 1; worst[min(A, B)] += 1
    print('two_piles.py small', n, ':', tot, 'cases, both piles up to', top, '; not labelled, by the smaller pile:', dict(sorted(bad.items())))
def linear(tot, seed):
    """rests of 30 to 150 nodes, each pile 120 to 240 times as large: only the trees that fall to a class row (or to z = 2P)"""
    rnd = random.Random(seed); stats = collections.Counter(); done = bad = 0
    class Skip(Exception): pass
    def no(*a): raise Skip
    global shift1, shift2, near
    shift1 = shift2 = near = no
    while done < tot:
        n = rnd.randrange(30, 151); dp = rnd.choice((0, .5, .9, .97)); E = [((i-1 if rnd.random() < dp else rnd.randrange(i)), i) for i in range(1, n)]
        t0 = Tree(n, E, {}, rnd.randrange(n)); p = t0.v; at = lambda k: rnd.choice([y for y in range(n) if len(t0.up(y, {p})[0]) in k] or [p])
        q = at(rnd.choice(((1,), (2,), (2,), (3,), (4,), (5, 6, 7, 8, 9)))); v = at(range(rnd.choice((1, 2, 3, 6)))); deg = collections.Counter(x for e in E for x in e)
        if q == p or deg[v] == 1 and v not in (p, q): continue
        t = Tree(n, E, {p: n*rnd.randrange(120, 241)+rnd.randrange(4), q: n*rnd.randrange(120, 241)+rnd.randrange(4)}, v)
        try: k = solve(t, rnd, stats, 300)
        except Skip: continue
        done += 1
        if not isinstance(k, int): bad += 1; print('   not labelled', n, k)
    print('two_piles.py linear:', tot, 'trees, not labelled', bad, dict(sorted(stats.items())))
def some(tot, seed):
    """random rests with 6 to 24 nodes, v any node that is no leaf, the piles at distance 1 to 4, ratio up to 12"""
    rnd = random.Random(seed); done = 0
    while done < tot:
        n = rnd.choice((6, 8, 10, 12, 16, 24)); dp = rnd.choice((0, .5, .9)); E = [((i-1 if rnd.random() < dp else rnd.randrange(i)), i) for i in range(1, n)]
        p = rnd.randrange(n); t0 = Tree(n, E, {}, p); d = {x: len(t0.up(x, {p})[0]) for x in range(n) if x != p}; D = rnd.choice((1, 2, 2, 2, 3, 4)); far = [x for x in d if d[x] == D]
        if not far: continue
        q = rnd.choice(far); v = rnd.choice([x for x in range(n) if len(t0.adj[x]) > 1 or x in (p, q)])
        if sorted(t0.adj[v]) == sorted((p, q)) and all(len(t0.adj[x]) == 1 for x in range(n) if x not in (p, q, v)): continue
        b = 2000*(1+n//8)**2; done += 1; yield Tree(n, E, {p: b*rnd.choice((1, 1, 2, 5, 12))+rnd.randrange(8), q: b*rnd.choice((1, 1, 2, 5, 12))+rnd.randrange(8)}, v)
def ways(tot, seed):
    """long ways: v at one end, a pile near the other; each node of the way bare, or with leaves, a path of two nodes, a node with two leaves ... ; seeds from 100: z bare, leaves only, branches at the piles"""
    rnd = random.Random(seed); SH = {'0': [], 'l': [0], 'c': [0, 1, 1], '2': [0, 1], '3': [0, 1, 2], 'd': [0, 1, 1, 2, 2]}
    for _ in range(tot):
        l = rnd.randrange(1, 12); E = [(i, i+1) for i in range(l)]; n = l+1; where = rnd.choice(('z', 'z', 'z', 'q', 'far')) if seed < 100 else 'z'
        def add(x, par):
            nonlocal n
            ids = {0: x}
            for i, pa in enumerate(par): ids[i+1] = n; E.append((ids[pa], n)); n += 1
            return ids
        if where == 'z': a = add(l, [0, 0]); p, q = a[1], a[2]
        else: q = l; k = rnd.choice((1, 2, 2, 3, 4)) if where == 'q' else rnd.choice((2, 3)); a = add(l if where == 'q' else l-rnd.choice([x for x in (1, 2, 3) if x <= l]), list(range(k))); p = a[k]
        dens = rnd.choice((.15, .4, .8)); kinds = rnd.choice(('llllc', 'lc', 'lccd', '2', '223l', 'l2c3d')) if seed < 100 else 'l'; dens = dens if seed < 100 else .15; low = rnd.randrange(3); Z = l if where == 'z' else -1
        for x in range(n):
            if x == Z and rnd.random() < .9: continue
            if seed >= 100 and x in (p, q): add(x, SH[rnd.choice('00cd')]); continue
            if seed >= 100 and (x > l or x and low and (l-x) % 2 == low-1): continue          # seeds from 100: leaves only, often only at every second node
            while x == 0 and len([e for e in E if 0 in e]) < 2 or rnd.random() < dens*(.5 if x in (p, q) else 1):
                add(x, SH[rnd.choice(kinds)])
                if rnd.random() < .7: break
        b = 400*(1+n//6)**2; yield Tree(n, E, {p: b*rnd.choice((1, 1, 1, 2, 6))+rnd.randrange(6), q: b*rnd.choice((1, 1, 1, 2, 6))+rnd.randrange(6)}, 0)

if __name__ == '__main__':
    random.seed(1)                                                       # span() uses the global generator: every run is the same
    stats = collections.Counter(); tr = collections.Counter(); bad = 0
    if sys.argv[1] == 'all':
        n, size = int(sys.argv[2]), int(sys.argv[3]); part, parts = map(int, sys.argv[4:6]) if len(sys.argv) > 5 else (0, 1); rnd = random.Random(n); tot = 0
        for i, (E, p, q, v) in enumerate(positions(n)):
            if i % parts != part: continue
            for A, B in itertools.product(range(4), repeat=2):
                for ra, rb in ((1, 1), (1, 3), (3, 1)):
                    t = Tree(n, E, {p: 4*size*ra+A, q: 4*size*rb+B}, v); tot += 1
                    try: k = solve(t, rnd, stats)
                    except Gap as g: k = 'GAP '+str(g)
                    if isinstance(k, int): tr[k.bit_length()] += 1
                    else:
                        bad += 1
                        if bad < 12: print('   not labelled', E, t.size, 'v', v, k, flush=True)
        print('two_piles.py all', n, 'part', part, ':', tot, 'cases, not labelled', bad, '; tries 2^k', dict(sorted(tr.items())))
    elif sys.argv[1] == 'small': small(*map(int, sys.argv[2:5]))
    elif sys.argv[1] == 'linear': linear(int(sys.argv[2]), int(sys.argv[3]))
    elif sys.argv[1] == 'ways':
        tot = int(sys.argv[2]); rnd = random.Random(5)
        for t in ways(tot, int(sys.argv[3])):
            try: k = solve(t, rnd, stats, 1500)
            except Gap as g: k = 'GAP '+str(g)
            if isinstance(k, int): tr[k.bit_length()] += 1
            else: bad += 1; print('   not labelled', t.E, t.size, 'v', t.v, k, flush=True)
        print('two_piles.py ways:', tot, 'trees, not labelled', bad, '; tries 2^k', dict(sorted(tr.items())))
    else:
        rnd = random.Random(7); tot = int(sys.argv[1])
        for t in some(tot, int(sys.argv[2])):
            try: k = solve(t, rnd, stats, 1500)
            except Gap as g: k = 'GAP '+str(g)
            if isinstance(k, int): tr[k.bit_length()] += 1
            else: bad += 1; print('   not labelled', E, t.size, 'v', v, k, flush=True)
        print('two_piles.py random:', tot, 'trees, not labelled', bad, '; tries 2^k', dict(sorted(tr.items())))
    for r, c in sorted(stats.items()): print('   ', r, c)
