#!/usr/bin/env python3
"""Theorem T of notes/zero_giant_piles.md, carried out: three or more large piles on any small tree, 0 on any node v that is no leaf.
The tree is given first (random), then numbered by the recipe of the page (sections 3 to 6), then tested from its edge list alone.
usage: three.py all n scale | three.py trees seed (rests to 40 nodes) | three.py linear seconds seed (rests of 50 to 200 nodes, 25 and 50 with more than three; k = 3 to 5 piles,
each 2500(k-2)^2 to three times that, times the rest)"""
import random, sys, collections
sys.setrecursionlimit(100000)
class Clash(Exception): pass

# ---------- the branches that hang at a number (Theorem P, section 4): groups with a free parameter, and fractions mod P
FORM = {'11': lambda g, x, y: [x, g-x], '12': lambda g, x, y: [2*x, x, g-2*x], '222': lambda g, x, y: [2*x, x, y, y-2*x, g-y, g-2*x],
        '1+1': lambda g, x, y: [x, g-x, g-2*x], '1+2': lambda g, x, y: [2*x, x, 2*x-g, x-g, -x-g]}
def flat(t): return [z for a in t for z in (a if isinstance(a, tuple) else (a,))]
def plan_all(order, kids):
    """order: leaves first. rest[x] = [] | [a] | [(c,l)] | two of these; groups[x] = groups solved with a free parameter"""
    groups, rest = {}, {}
    for x in order:
        one = [k for k in kids[x] if len(rest[k]) != 1 or isinstance(rest[k][0], tuple)]; s1 = set(one)
        two = [(k, rest[k][0]) for k in kids[x] if k not in s1]; G = []
        if len(one) % 2 and two: G.append(('12', two.pop(), one.pop()))
        while len(two) >= 3: G.append(('222', two.pop(), two.pop(), two.pop()))
        while len(one) >= 2: G.append(('11', one.pop(), one.pop()))
        out = []
        for r in one+two:
            if isinstance(r, tuple) or not rest[r]: out.append(r)
            else: G.append(('1+%d' % len(rest[r]), r, *rest[r]))
        groups[x], rest[x] = G, out
    return groups, rest

class Tree:
    def __init__(t, n, E, size, v):
        """n nodes 0..n-1 of the rest, edges E, size = {pile node: number of leaves}"""
        t.E, t.v, t.size = list(E), v, dict(size); t.n = n; t.extra = {}
        t.adj = [[] for _ in range(n)]
        for a, b in E: t.adj[a].append(b); t.adj[b].append(a)
        t.par = {v: None}; t.order = [v]
        for x in t.order:
            for y in t.adj[x]:
                if y not in t.par: t.par[y] = x; t.order.append(y)
        t.dist = {}
        for x in t.order: t.dist[x] = 0 if x == v else t.dist[t.par[x]]+1
        t.N = len(E)+sum(size.values()); t.deg = [len(a) for a in t.adj]
        for p in size: t.deg[p] += size[p]
        t.W = {x for x in range(n) if t.deg[x] % 2 == 0}
    def up(t, x, S):
        r = []
        while x not in S: r.append(x); x = t.par[x]
        return r[::-1], x            # nodes from the first one outside S down to x, and the node of S

def attempt(t, q, p, u, rnd, stats):
    N, v, W = t.N, t.v, t.W; num = {}
    # ---- 1. the way Q from v to the pile q, in zigzag; perhaps a free shift
    Q = [v]+t.up(q, {v})[0]; L = len(Q)-1; Qs = set(Q); side = [(i % 2) for i in range(L+1)]; shift = None
    if W <= Qs | {u}:
        def places(k):
            cnt = [0, 0]; f = {}
            for i, x in enumerate(Q):
                if i == k: cnt[side[i]] += 1
                f[x] = (side[i], cnt[side[i]]); cnt[side[i]] += 1
            return f
        def absnum(f, x): s, c = f[x]; return c if s == 0 else N-c
        def tot(k):
            f = places(k); s = sum(absnum(f, x) for x in W & Qs)
            return s+(absnum(f, q)+1 if u in W else 0)
        if tot(None) % 2:
            for k in range(1, L+1):
                c = [y for y in t.adj[Q[k-1]] if y not in Qs and y not in t.size]
                if c and tot(k) % 2 == 0: shift = (k, rnd.choice(c)); break
            else: raise Clash('parity')
            stats['free shift'] += 1
    seq = []
    for i, x in enumerate(Q):
        if shift and i == shift[0]: seq.append((shift[1], side[i]))
        seq.append((x, side[i]))
    sq = side[L]; low = [x for x, s in seq if s == sq]; top = [x for x, s in seq if s != sq]
    e = len(low)-1
    for i, x in enumerate(low): num[x] = i-e          # q gets 0
    for i, x in enumerate(top): num[x] = N-e-i
    M = N-e-len(top)                                  # numbers 1..M are free, lengths 1..M are free
    jm = max(e, len(top))+2
    S = set(num)
    # ---- 2. the ways to p and u
    wp, sp = t.up(p, S); wu, su = t.up(u, S); z = None
    if p in wu: kind = 'pu'; wu2 = wu[wu.index(p)+1:-1]; wp2 = wp[:-1]
    elif u in wp: kind = 'up'; wp2 = wp[wp.index(u)+1:-1]; wu2 = wu[:-1]
    elif wp[0] == wu[0]:
        kind = 'Y'; i = 0
        while wp[i] == wu[i]: i += 1
        z = wp[i-1]; w0 = wp[:i-1]; wp2 = wp[i:-1]; wu2 = wu[i:-1]
    else: kind = 'sep'; wp2, wu2 = wp[:-1], wu[:-1]
    inner = set(wp+wu) | S
    off = lambda x: [y for y in t.adj[x] if y not in inner and y not in t.size]
    # sizes: tiny < mid < low << T (all bounded by the rest); P = (largest free number) - T
    tau = jm; r = lambda a, b: rnd.randrange(a*tau, b*tau); T = r(300, 330); P = M-T
    others = [x for x in t.size if x not in (p, q, u)]
    while P % 3 == 0 or P % 5 == 0: P -= 1; T += 1
    if P < 12*T: raise Clash('too small')
    num[p] = P; U = 1; topk = lambda s: num[s] > P
    used_t = set()
    # stops: further piles, one node of even degree off the ways (sometimes), and the nodes where the ways to them part. They get numbers near 0
    goal = list(others); far = [x for x in W if x not in inner]
    if far and rnd.random() < .5: goal.append(rnd.choice(far)); stats['even node near 0'] += 1
    stops = set(goal); seen = set(inner)
    for x in goal:
        w, y = t.up(x, seen) if x not in seen else ([], x)
        stops.add(y); seen |= set(w)
    stops -= S; Kmax = [3*T]
    def near0(g):
        g = min(g % P, -g % P); K = Kmax[0]+g+r(8, 20); Kmax[0] = K
        if K > P//6: raise Clash('lows')
        return K
    def tiny(a=2, b=6):
        while True:
            x = r(a, b)
            if not used_t & set(range(x-1, x+2)): used_t.add(x); return x
    def generic(xs, ls=()):
        g = [min(c % P, -c % P) for c in xs]; old = [min(c % P, -c % P) for c in num.values()]; gl = [min(c % P, -c % P) for c in ls]
        return all(c > 2*T for c in g) and len(set(g)) == len(g) and min([abs(a-c) for a in g for c in old] or [99*jm]) > 8*jm and all(c > 9*jm for c in gl)
    def owed(h, ns):
        """the last node has number h, not paid; the next edge has to pay it (section 3): nodes ns, one after another"""
        i = 0
        while i < len(ns):
            if ns[i] in stops and min(h % P, -h % P) > 2*Kmax[0]: h = near0(0); num[ns[i]] = h; i += 1
            elif len(ns)-i >= 3 and not stops & set(ns[i:i+3]) and rnd.random() < .8:
                for _ in range(300):
                    x = rnd.randrange(P); xs = [x, (x-h) % P, (2*x-h) % P]
                    if generic(xs): break
                else: raise Clash('triple')
                for y, c in zip(ns[i:i+3], xs): num[y] = c
                h = xs[2]; i += 3
            else: h = (2*h-1) % P; num[ns[i]] = h; i += 1          # the length is h-1, one step from h
        return h
    def small(ns, i):
        """first node x free and paid, then x+i with length i, then owed. Pays i only"""
        if stops & set(ns[:2]): x = near0(T+i)
        else:
            for _ in range(300):
                x = rnd.randrange(2*T, P//2-2*T)
                if generic([x]): break
            else: raise Clash('x')
        num[ns[0]] = x; num[ns[1]] = x+i; owed(x+i, ns[2:])
    def cause(ns, l, d): num[ns[0]] = P+l+d; num[ns[1]] = l; owed(l, ns[2:])    # high, low: pays P+d
    def down(ns, l): num[ns[0]] = l; owed(l, ns[1:])
    def kindof(s, m): return ('top' if topk(s) else 'low')+str(min(m, 2))
    if kind == 'sep':
        kp, ku = kindof(sp, len(wp2)), kindof(su, len(wu2)); es = off(wp2[0]) if kp == 'low1' else []
        uup = ku in ('top0', 'top2', 'top1', 'low1'); good = kp in ('top1', 'top2', 'low0', 'low2') or es
        if not uup and not good and ku == 'low0':
            if su != q: raise Clash('role')
            U = P+1
        num[u] = U; stats['apart, p %s, u %s' % (kp, ku)] += 1
        if kp[:3] == 'top' and wp2: down(wp2, num[sp]-P-tiny())
        elif kp == 'low1':
            if es and not uup: l = r(20, 25); num[wp2[0]] = P+l+tiny(); num[rnd.choice(es)] = l; stats['helper branch'] += 1
            else: num[wp2[0]] = P-tiny()
        elif kp == 'low2':
            if uup: small(wp2, tiny())
            else: cause(wp2, r(20, 25), tiny())
        if ku[:3] == 'top' and wu2: down(wu2, num[su]-P-tiny() if kp != 'top0' else r(20, 25))
        elif ku == 'low1': num[wu2[0]] = P+tiny()
        elif ku == 'low2':
            if good: small(wu2, tiny())
            else: cause(wu2, r(20, 25), tiny())
    elif kind == 'pu':
        num[u] = U; kp = kindof(sp, len(wp2)); es = off(wp2[0]) if kp == 'low1' else []; stats['v..p..u, p %s, u %d' % (kp, min(len(wu2), 2))] += 1
        if kp == 'top0' or kp == 'low1' and not es: raise Clash('role')
        if kp[:3] == 'top': down(wp2, num[sp]-P-tiny())
        elif kp == 'low1': l = r(20, 25); num[wp2[0]] = P+l+tiny(); num[rnd.choice(es)] = l; stats['helper branch'] += 1
        elif kp == 'low2': cause(wp2, r(20, 25), tiny())
        if len(wu2) == 1: num[wu2[0]] = tiny()
        elif wu2: small(wu2, tiny())
    elif kind == 'up':
        ku = kindof(su, len(wu2)); stats['v..u..p, u %s, p %d' % (ku, min(len(wp2), 2))] += 1
        if ku == 'low0':
            if su != q: raise Clash('role')
            U = P+1
        num[u] = U
        if ku[:3] == 'top' and wu2: down(wu2, num[su]-P-tiny())
        elif ku == 'low1': num[wu2[0]] = P+tiny()
        elif ku == 'low2': cause(wu2, r(20, 25), tiny())
        if len(wp2) == 1: num[wp2[0]] = tiny()
        elif wp2: small(wp2, tiny())
    else:
        num[u] = U; s = sp; a, b = min(len(wp2), 2), min(len(wu2), 2); stats['fork, %s%d, p %d, u %d' % ('top' if topk(s) else 'low', min(len(w0), 2), a, b)] += 1
        if not topk(s) and not w0:
            if (a, b) in ((0, 0), (0, 1), (0, 2), (2, 0), (2, 1)):
                K = r(17, 19); num[z] = P+K
                if b == 1: num[wu2[0]] = tiny()
                if (a, b) == (0, 2): down(wu2, tiny())
                if a == 2: small(wp2, tiny(7, 11))
            else:
                l = r(20, 25); num[z] = P+l+tiny(); down(wp2, l)
                if b == 1: num[wu2[0]] = tiny(7, 11)
                elif b: small(wu2, tiny())
        else:
            Z = r(20, 25); num[z] = Z
            if topk(s):
                if w0: down(w0, num[s]-P-3*Z)
            elif len(w0) == 1: num[w0[0]] = P+5*Z+r(0, 9)
            else: cause(w0, 8*Z+r(0, 9), 3*Z)
            if a == 1: num[wp2[0]] = P-tiny(12, 17) if b == 1 else P+Z+tiny()
            elif a: small(wp2, Z+tiny())
            if b == 1: num[wu2[0]] = P+Z+tiny()
            elif b: small(wu2, tiny())
    # ---- 3. further piles, and one node of even degree off the way, get numbers near 0 too
    for x in goal:
        if x in num: continue
        w, g = t.up(x, set(num)); i = 0
        while i < len(w):
            j = i
            while w[j] not in stops: j += 1
            ns = w[i:j]; m = j-i; K = near0(num[g])
            if m == 1: Kmax[0] += K; num[ns[0]] = 2*K-1
            elif m: small(ns, K)
            num[w[j]] = K; g = w[j]; i = j+1
    # ---- 4. the rest: every first node c at a placed node is free; below c the groups of Theorem P, mod P
    core = list(num); placed = set(core); kids = {x: [y for y in t.adj[x] if t.par[y] == x] for x in range(t.n)}
    groups, rest = plan_all([x for x in reversed(t.order)], kids) if any(x not in placed for x in range(t.n)) else ({}, {})
    used = set(num.values()); ul = [abs(num[a]-num[c]) for a, c in t.E if a in num and c in num]
    if len(used) < len(num) or len(set(ul)) < len(ul): raise Clash('core')
    ul = set(ul); i3 = pow(3, -1, P); i5 = pow(5, -1, P); occ = set()
    step = 1; near = {min(c % P, -c % P) for c in used}
    def lf(R, g):
        if not R: return [], []
        if len(R) == 2: return flat(R), [3*g*i5, 2*g*i5, g*i5, 4*g*i5]
        if isinstance(R[0], tuple): return list(R[0]), [g*i3, 2*g*i3]
        return [R[0]], [g//2 if g % 2 == 0 else (g+P)//2 if P % 2 else None]
    def put(ns, rs, root=None, width=None):
        loc = {}
        for x, r in zip(ns, rs):
            if r is None: return False
            r %= P
            if r in used or r in loc.values() or r == 0 or 2*r == P: return False
            loc[x] = r
        L = []
        for x in ns:
            y = t.par[x]; l = abs(loc[x]-(loc[y] if y in loc else num[y])); L.append(l)
            if l > P and (l > P+T//2 or not 0 < l < M): return False
        cl = [(min(l % P, -l % P), l) for l in L]
        if len(set(L)) < len(L) or ul & set(L) or any(c == 0 or 2*l == P for c, l in cl): return False
        if root is not None:             # the classes crossed by single steps are kept apart
            g = width if width is not None else num[root]; g = min(g % P, -g % P); c = min(loc[ns[0]], P-loc[ns[0]])
            if c < 2*T or c+g+3 > P//2-3: return False
            zone = range(c-g-2, c+g+3)
            if any(i in occ for i in zone): return False
            occ.update(zone)
        for x in loc: occ.add(min(loc[x], P-loc[x]))
        for c, l in cl: occ.add(c)
        used.update(loc.values()); ul.update(L); num.update(loc); return True
    todo = []
    def joint(make, root=None, width=None):
        for _ in range(400):
            ns, rs = make(rnd.randrange(1, P), rnd.randrange(1, P))
            if put(ns, rs, root, width): todo.extend(ns); return
        raise Clash('no free number')
    for x in core: occ.update(range(max(0, near and min(num[x] % P, -num[x] % P)-2), min(num[x] % P, -num[x] % P)+3))
    def mk(G, g):
        def make(a, y):
            ns = flat(G[1:]); rs = FORM[G[0]](g, a, y)
            for w, r in list(zip(ns, rs)):
                m = lf([a2 for a2 in rest[w] if (a2[0] if isinstance(a2, tuple) else a2) not in ns], r % P); ns = ns+m[0]; rs = rs+m[1]
            return ns, rs
        return make
    fk = {y: [b for b in kids[y] if b not in placed] for y in core}
    single = ([], []); lc = [x for x in core if fk[x] and 0 < min(num[x] % P, -num[x] % P) < T]; loose = rnd.choice(lc) if lc and rnd.random() < .6 else None
    for x in core:                                   # children of a placed node: groups mod P; what is left over: a half (P odd), else free at a cost of single steps
        ks = fk[x]; g = num[x]
        if not ks: continue
        if g % P == 0:
            for c in ks: joint(lambda a, y: (lambda g: (lambda m: ([c]+m[0], [g]+m[1]))(lf(rest[c], g)))(a if P % 2 else 2*(a//2)))
            continue
        if x == loose:                               # one child stands free at a cost of |g| single steps: this can change the parity of the sum over W
            c = rnd.choice(ks); ks = [y for y in ks if y != c]
            joint(lambda a, y: (lambda g: (lambda m: ([c]+m[0], [g]+m[1]))(lf(rest[c], g)))(a if P % 2 else 2*(a//2)), x)
        out = [c for c in ks if len(rest[c]) != 1 or isinstance(rest[c][0], tuple)]; two = [(c, rest[c][0]) for c in ks if c not in out]; G = []
        if len(out) % 2 and two: G.append(('12', two.pop(), out.pop()))
        while len(two) >= 3: G.append(('222', two.pop(), two.pop(), two.pop()))
        while len(out) >= 2: G.append(('11', out.pop(), out.pop()))
        R = []
        for r in out+two:
            if isinstance(r, tuple) or not rest[r]: R.append(r)
            else: G.append(('1+%d' % len(rest[r]), r, *rest[r]))
        for H in G: joint(mk(H, g))
        if len(R) == 1 and x in S: single[num[x] > P].append((g, x, R[0][0] if isinstance(R[0], tuple) else R[0]))
        elif R and P % 2: joint(lambda a, y: lf(R, g))
        else:
            for c in [r[0] if isinstance(r, tuple) else r for r in R]:
                joint(lambda a, y: (lambda g: (lambda m: ([c]+m[0], [g]+m[1]))(lf(rest[c], g)))(2*(a//2)), x)
    for L1 in single:                                # one child left over at each of several nodes of Q: in pairs, a at g and g-a at g', cost |g-g'| single steps
        L1.sort(key=lambda c: min(c[0] % P, -c[0] % P))
        if len(L1) % 2:
            g, x, c = L1.pop(0); joint(lambda a, y: (lambda g: (lambda m: ([c]+m[0], [g]+m[1]))(lf(rest[c], g)))(a if P % 2 else 2*(a//2)), x)
        for (g, x, c), (g1, x1, c1) in zip(L1[::2], L1[1::2]):
            def two1(a, y): m, m1 = lf(rest[c], a), lf(rest[c1], (g-a) % P); return [c, c1]+m[0]+m1[0], [a, g-a]+m[1]+m1[1]
            joint(two1, x, g1-g)
    while todo:
        x = todo.pop(); g = num[x]
        for G in groups[x]:
            if flat(G[1:])[0] not in num: joint(mk(G, g))
    assert len(num) == t.n
    s = sum(num[x]+e if sq == 0 else N-(num[x]+e) for x in W)
    if s % 2: raise Clash('odd sum')
    # ---- 5. single steps: a matching of the free numbers 1..M with the free lengths 1..M; q: l = x, p: l = |x-P|, u: l = |x-U|
    fn = [x not in used for x in range(M+1)]; fl = [x not in ul for x in range(M+1)]; fn[0] = fl[0] = False
    assert sum(fn) == sum(fl)
    byl = {}; byn = {}                               # exceptions to "q takes x"; byl[l] = (number, pile)
    bad = [l for l in range(1, M+1) if fl[l] and not fn[l]]; free = {x for x in range(1, M+1) if fn[x] and not fl[x]}
    owner = lambda x: byn.get(x, x if (fn[x] and fl[x]) else None)
    for l0 in bad:
        prev = {l0: None}; dq = collections.deque([l0]); end = None; cnt = 0
        while dq and end is None:
            l = dq.popleft(); cnt += 1
            if cnt > 60*T: break
            for who, x in (('p', P-l), ('u', U-l), ('p', P+l), ('u', U+l), ('q', l)):
                if not 1 <= x <= M or not fn[x]: continue
                if x in free: end = (l, x, who); break
                l2 = owner(x)
                if l2 not in prev: prev[l2] = (l, x, who); dq.append(l2)
        if end is None: raise Clash('no matching')
        l, x, who = end; free.discard(x)
        while True:
            byl[l] = (x, who); byn[x] = l
            if prev[l] is None: break
            l, x, who = prev[l][0], prev[l][1], prev[l][2]
    leaves = []; cnt = collections.Counter(); rowq = []
    for l in range(1, M+1):
        if not fl[l]: continue
        x, who = byl.get(l, (l, 'q')); leaves.append((who, x, l)); cnt[who] += 1
    stats['most forced leaves of p, u'] = max(stats['most forced leaves of p, u'], cnt['p'], cnt['u'])
    # ---- 6. exact counts: blocks for u and the further piles, then pairs for p
    has = {(x, l): i for i, (w, x, l) in enumerate(leaves) if w == 'q' and x == l}
    clean = [1 < c < P/2 and (c, c) in has and (P-c, P-c) in has for c in range(P//2+1)]
    need = {u: t.size[u]-cnt['u']}; need.update({y: t.size[y] for y in others}); name = {u: 'u'}
    if min(need.values()) < 0: raise Clash('pile too small')
    gone = set(); add = []; pos = P//2-1
    half = None
    if P % 2 == 0: half = (P//2, P//2); assert half in has; gone.add(has[half])
    if P % 2 and need[u] % 2:
        if U == 1:                                  # (P+1)/2 at u, (P-1)/2 at p
            c = (P-1)//2
            if not clean[c]: raise Clash('middle')
            gone |= {has[c, c], has[c+1, c+1]}; add += [('u', c+1, c), ('p', c, c+1)]; need[u] -= 1; pos = c-1
        else: 
            c = (P+1)//2
            if (c, c) not in has: raise Clash('middle')
            gone.add(has[c, c]); add.append(('u', c, c)); need[u] -= 1; pos = c-2
    for y in sorted(need, key=lambda y: need[y]):
        g = num[y]; h = name.get(y, y)
        assert need[y] % 2 == 0, 'parity'
        while need[y]:
            m = need[y]//2; B = pos
            while B > 2 and not clean[B]: B -= 1
            st = g if 0 < g < P//2 else -g if g < 0 else 0; d = g-P if g > P//2 else 0
            A = B
            while A > 2 and clean[A-1] and B-A+1-st-abs(d) < m: A -= 1
            size = B-A+1-st-abs(d)
            if size <= 0: pos = A-1; 
            if pos < 3: raise Clash('no room')
            if size <= 0: continue
            pos = A-1
            if d or g > P//2:                       # high: x -> P+d-x, intervals [A+d.., B] and the mirror image
                for x in range(A+max(d, 0), B+1+min(d, 0)): add += [(h, x, P+d-x), (h, P+d-x, x)]; gone |= {has[x, x], has[P+d-x, P+d-x]}
            else:
                lo1, lo2 = A, P-B
                for I in (lo1, lo2):
                    for x in range(I, I+B-A+1): gone.add(has[x, x])
                    if g > 0: add += [(h, x, x-g) for x in range(I+g, I+B-A+1)]; add += [('p', x, P-x) for x in range(I, I+g)]
                    else: add += [(h, x, x+st) for x in range(I, I+B-A+1-st)]; add += [('p', x, P-x) for x in range(I+B-A+1-st, I+B-A+1)]
            need[y] -= 2*size
    leaves = [l for i, l in enumerate(leaves) if i not in gone]+add
    np_ = t.size[p]-sum(w == 'p' for w, _, _ in leaves)
    if half: leaves.append(('p' if np_ % 2 else 'q', *half)); np_ -= np_ % 2
    if np_ < 0: raise Clash('pile p too small')
    assert np_ % 2 == 0, 'parity of p'
    isq = {x for w, x, l in leaves if w == 'q' and x == l}; out = []; flip = set()
    for c in range(1, (P+1)//2):
        if np_ and c in isq and P-c in isq: flip |= {c, P-c}; np_ -= 2
    if np_: raise Clash('P too small for p')
    final = [(p if w == 'q' and x in flip and x == l else {'p': p, 'q': q, 'u': u}.get(w, w), x) for w, x, l in leaves]
    f = {x: (c+e if sq == 0 else N-(c+e)) for x, c in num.items()}
    return f, [(h, x+e if sq == 0 else N-(x+e)) for h, x in final]

def test(t, f, leaves):
    E = list(t.E); f = dict(f); n = t.n; c = collections.Counter(h for h, _ in leaves)
    assert all(c[p] == t.size[p] for p in t.size) and sum(c.values()) == sum(t.size.values()), (c, t.size)
    for h, x in leaves: E.append((h, n)); f[n] = x; n += 1
    N = len(E); assert f[t.v] == 0 and sorted(f.values()) == list(range(N+1)) and sorted(abs(f[a]-f[b]) for a, b in E) == list(range(1, N+1))

def solve(t, rnd, stats, tries=60):
    """roles in the order of the page: q a nearest pile; the two roles of p and u both ways; then the other nearest piles"""
    d = min(t.dist[x] for x in t.size); near = sorted(x for x in t.size if t.dist[x] == d); why = collections.Counter(); n = 0
    G = sorted(t.size)
    for k in range(tries):
        for q in near:
            o = [x for x in G if x != q]
            for p in o:
                for u in o:
                    if u == p: continue
                    n += 1; odd = [x for x in G if x not in (p, q, u) and t.size[x] % 2]; t2 = t
                    if odd:                          # a further pile with an odd number of leaves: one of them counts as a node of the rest
                        t2 = Tree(t.n+len(odd), t.E+[(x, t.n+i) for i, x in enumerate(odd)], {x: t.size[x]-(x in odd) for x in G}, t.v)
                    try: f, lv = attempt(t2, q, p, u, rnd, stats)
                    except Clash as c: why[str(c)] += 1; continue
                    test(t2, f, lv); return n
    return dict(why)

def random_tree(rnd, big=None):
    n = rnd.choice((3, 4, 5, 6, 8, 12, 20, 40)); deep = rnd.choice((0, .5, .9)); E = []
    for i in range(1, n): E.append((i-1 if rnd.random() < deep else rnd.randrange(i), i))
    k = min(n, rnd.choice((3, 3, 3, 3, 4, 5))); ps = rnd.sample(range(n), k); deg = collections.Counter(x for e in E for x in e)
    inner = [x for x in range(n) if deg[x] > 1 or x in ps]; v = rnd.choice(inner)
    return n, E, ps, v
def exhaustive(n, scale):
    """every tree with n nodes, every choice of three piles, every v, every parity of the three sizes (up to symmetry of the tree)"""
    import networkx as nx, itertools
    rnd = random.Random(n); stats = collections.Counter(); tr = collections.Counter(); seen = set(); fail = 0
    for T0 in nx.nonisomorphic_trees(n):
        for ps in itertools.combinations(range(n), 3):
            for v in range(n):
                if T0.degree(v) == 1 and v not in ps: continue
                for par in itertools.product((0, 1), repeat=3):
                    nx.set_node_attributes(T0, {x: '%d%s' % (x == v, par[ps.index(x)] if x in ps else '-') for x in T0}, 'c')
                    key = nx.weisfeiler_lehman_graph_hash(T0, node_attr='c', iterations=n)
                    if key in seen: continue
                    seen.add(key); base = int(scale*2000)*2; size = {p: base*rnd.choice((1, 1, 1, 3))+2*rnd.randrange(9)+e for p, e in zip(ps, par)}
                    t = Tree(n, T0.edges, size, v); k = solve(t, rnd, stats)
                    if isinstance(k, dict): fail += 1; print('NOT LABELLED', list(T0.edges), size, v, 'W', sorted(t.W), k, flush=True)
                    else: tr[min(k, 9)] += 1
    print(f'three.py all {n}: {len(seen)} cases (tree, piles, v, parities), not labelled {fail}; attempts', dict(sorted(tr.items())), flush=True); print({k: stats[k] for k in sorted(stats)})
def linear(seconds, seed):
    import time
    rnd = random.Random(seed); end = time.time()+seconds; st = collections.Counter(); ok = collections.Counter(); ks = collections.Counter(); bad = 0
    while time.time() < end:
        n = rnd.choice((50, 100, 200)); k0 = rnd.choice((3, 3, 3, 4, 5)); deep = rnd.choice((0, .5, .8)); E = [((i-1 if rnd.random() < deep else rnd.randrange(i)), i) for i in range(1, n)]
        if k0 > 3: n = 50 if k0 == 4 else 25; E = E[:n-1]
        deg = collections.Counter(x for e in E for x in e); ps = rnd.sample(range(n), k0); v = rnd.choice([x for x in range(n) if deg[x] > 1 or x in ps])
        b = 2500*n*(k0-2)**2; t = Tree(n, E, {p: rnd.choice((b, b, 3*b if k0 == 3 else b))+rnd.randrange(50) for p in ps}, v); k = solve(t, rnd, st)
        if isinstance(k, dict): bad += 1; print('not labelled: rest', n, 'piles', k0, 'distances from v', sorted(t.dist[p] for p in ps), k, flush=True)
        else: ok[n] += 1; ks[k0] += 1
    print('three.py linear: labelled', sum(ok.values()), 'of', sum(ok.values())+bad, '; by size of the rest', dict(sorted(ok.items())), '; by number of piles', dict(sorted(ks.items())))
if __name__ == '__main__':
    if sys.argv[1] == 'linear': linear(float(sys.argv[2]), int(sys.argv[3])); sys.exit()
    if sys.argv[1] == 'all': exhaustive(int(sys.argv[2]), float(sys.argv[3])); sys.exit()
    runs, seed = int(sys.argv[1]), int(sys.argv[2]); rnd = random.Random(seed); stats = collections.Counter(); tr = collections.Counter(); fail = 0
    for r in range(runs):
        n, E, ps, v = random_tree(rnd); base = 40000*(len(ps)-2)*(n//12+1)
        size = {p: base+rnd.randrange(30) if rnd.random() < .6 else rnd.randint(base, 2*base) for p in ps}
        t = Tree(n, E, size, v); k = solve(t, rnd, stats)
        if isinstance(k, dict): fail += 1; print('NOT LABELLED', E, size, v, 'W', sorted(t.W), k, flush=True)
        else: tr[min(k, 9)] += 1
    print('three.py: labelled', runs-fail, 'of', runs, '; attempts', dict(sorted(tr.items()))); print({k: stats[k] for k in sorted(stats)})
