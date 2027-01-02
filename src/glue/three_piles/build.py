#!/usr/bin/env python3
"""Theorem T of notes/zero_three_piles.md, carried out: k >= 3 large piles on any small tree, 0 on any node v that is no leaf.
The written list and nothing else: roles in a fixed order, every free number the least one allowed, one matching, no second try after a failure.
Only the parity step looks at more than one choice, and it looks at sums alone (section 5). Every labelling is tested from the edges.
'first numbers': labelled by the first numbering; about half, as half of all sums are odd. 'most numberings': the longest search for an even sum.
usage: build.py all n k scale [part parts] (scale 0: piles of 20 S0 leaves and more) | build.py trees seed | build.py linear trees seed"""
import sys, collections, itertools, os
sys.setrecursionlimit(100000)
STARTS = [(5, 23), (4, 23), (7, 29), (6, 31)]+[(a, 97) for a in range(8, 46)]
class Fail(Exception): pass
class Parity(Exception): pass
class Tree:
    def __init__(t, n, E, size, v):
        t.n, t.E, t.size, t.v = n, list(E), dict(size), v; t.adj = [[] for _ in range(n)]
        for a, b in E: t.adj[a].append(b); t.adj[b].append(a)
        t.par = {v: None}; t.order = [v]
        for x in t.order:
            for y in t.adj[x]:
                if y not in t.par: t.par[y] = x; t.order.append(y)
        t.dist = {}
        for x in t.order: t.dist[x] = 0 if x == v else t.dist[t.par[x]]+1
        t.N = n-1+sum(size.values()); t.W = {x for x in range(n) if (len(t.adj[x])+size.get(x, 0)) % 2 == 0}
        t.kids = [[y for y in t.adj[x] if t.par[y] == x] for x in range(n)]
    def up(t, x, S):
        r = []
        while x not in S: r.append(x); x = t.par[x]
        return r[::-1], x
def flat(t): return [z for a in t for z in (a if isinstance(a, tuple) else (a,))]
FORM = {'11': lambda g, x, y: [x, g-x], '12': lambda g, x, y: [2*x, x, g-2*x], '222': lambda g, x, y: [2*x, x, y, y-2*x, g-y, g-2*x],
        '1+1': lambda g, x, y: [x, g-x, g-2*x], '1+2': lambda g, x, y: [2*x, x, 2*x-g, x-g, -x-g]}
def group(ks, rest):
    """Theorem P, section 4: children in groups with a free number; what stays alone"""
    one = [k for k in ks if len(rest[k]) != 1 or isinstance(rest[k][0], tuple)]; two = [(k, rest[k][0]) for k in ks if k not in one]; G = []
    if len(one) % 2 and two: G.append(('12', two.pop(), one.pop()))
    while len(two) >= 3: G.append(('222', two.pop(), two.pop(), two.pop()))
    while len(one) >= 2: G.append(('11', one.pop(), one.pop()))
    out = []
    for r in one+two:
        if isinstance(r, tuple) or not rest[r]: out.append(r)
        else: G.append(('1+%d' % len(rest[r]), r, *rest[r]))
    return G, out

class Plan:
    """roles and the source (section 4). Raises Fail if the roles do not fit"""
    def __init__(s, t, q, p, u, shift):
        s.t, s.q, s.p, s.u = t, q, p, u; Q = [t.v]+t.up(q, {t.v})[0]; s.Q = Q; L = len(Q)-1; seq = []
        if any(x in t.size for x in Q[:-1]): raise Fail('q not nearest')
        for i, x in enumerate(Q):
            if shift and shift[0] == i: seq.append((shift[1], i % 2))
            seq.append((x, i % 2))
        s.low = [x for x, b in seq if b == L % 2]; s.top = [x for x, b in seq if b != L % 2]; s.ends = set(x for x, b in seq); E = s.ends; s.vlow = L % 2 == 0
        wp, sp = t.up(p, E); wu, su = t.up(u, E); s.x = s.e = None; s.U = 1; low = set(s.low)
        adj = lambda w, a: len(w) == 1 and a in low
        if adj(wp, sp): s.source = 'p next to a low'
        elif adj(wu, su) and su == q or u in wp and wp[0] == u and sp == q: s.source = 'u on P+1'; s.U = None
        else:
            f = wu[0]
            if su not in low:
                e = f
                if e == p: e = next((y for y in t.kids[su] if y not in E and y != p), None)
                s.source = 'top'
                if e == u and su != s.top[-1]: raise Fail('roles')      # the length would be one of the way Q
            else:
                if f in t.size: raise Fail('roles')
                s.x = f; e = wu[1] if len(wu) > 1 else None
                if e is None or e == p: e = next((y for y in t.kids[f] if y != p), None)
                s.source = 'low'
            if e is None or e == p: raise Fail('roles')
            s.e = e
def build(t, pl, want, Podd, stats, S0=None, bump=None):
    """numbers of the small tree. want: nodes whose number must have the given parity. bump: a node that gets one more than the rule says (the middle one of a triple: one less; the first one after 1: three more)"""
    if S0 is None: S0 = 2*build(t, pl, want, Podd, collections.Counter(), -1, bump)   # a dry run with a huge pile tells how far the small numbers go
    dry = S0 < 0; N, v, q, p, u = t.N if not dry else 10**15+t.N, t.v, pl.q, pl.p, pl.u; num = {}
    if dry: S0 = 10**11
    e0 = len(pl.low)-1
    for i, x in enumerate(pl.low): num[x] = i-e0
    for i, x in enumerate(pl.top): num[x] = N-e0-i
    M = N-e0-len(pl.top); r = len(pl.ends)+3
    others = [x for x in t.size if x not in (p, q, u)]
    marks = set(t.size); seen = set(num)                                # stops: piles, and nodes where ways to piles part
    for x in [p, u]+others:
        w, y = t.up(x, seen) if x not in seen else ([], x)
        marks.add(y); seen |= set(w)
    marks -= pl.ends; K = 2**min(len(marks)+2, 2+len(t.up(u, pl.ends)[0]))
    l = 4*(K+r); c = 3*l; T = 4*c
    while (M-T) % 2 != Podd or (M-T) % 3 == 0 or (M-T) % 5 == 0: T += 1
    P = M-T; num[p] = P; top0 = [T+r]
    cls = lambda a: min(a % P, -a % P)
    val = lambda x: num[x]-P if num[x] > P else num[x] if num[x] < P//2 else num[x]-P            # small number standing for the class
    fresh = lambda: 4*top0[0]                                             # a new small number: four times the largest one in use
    def put(y, a): num[y] = a; top0[0] = max([top0[0]]+[cls(a)]*(cls(a) < S0))
    if 20*S0 > P: raise Fail('piles too small: P %d, need %d' % (P, 20*S0))
    occ = set(); ok = lambda y, a: y not in want or a % 2 == want[y]
    def hopeless(miss, good, limit=64):                                   # the parities repeat with a short period: 64 misses mean never
        miss[0] = 0 if good else miss[0]+1
        if miss[0] > limit: raise Parity
        return not good
    def pick(y, cand):
        for a in cand:
            if ok(y, a): return a
        raise Parity
    used = lambda: set(num.values())
    def gen(ns, form, root, parents, zone=0):
        for s1, s2 in ((P//5, 2*P//5), (2*P//5, P//5), (P//10, P//5), (P//16, P//5), (P-P//15, P//5)):   # the starts differ in what wraps round P, so in the parities
            try: return gen1(ns, form, root, parents, zone, s1, s2)
            except Parity: pass
        raise Parity
    def gen1(ns, form, root, parents, zone, s1, s2):
        """least x such that the numbers form(x) suit"""
        miss = [0]
        for i in range(1 if form(s1, s2) == form(s1+2, s2+6) else min(P//20, 3000+2*S0)):
            xs = form(s1+i, s2+3*i)
            if xs is None or any(a is None for a in xs): continue
            xs = [a % P for a in xs]
            if bump in ns: j = ns.index(bump); xs[j] = (xs[j]+1) % P
            cl = [cls(a) for a in xs]
            if hopeless(miss, all(ok(y, a) for y, a in zip(ns, xs))): continue
            if len(set(cl)) < len(cl) or any(a < S0+2 or a > P//2-S0//2-3 or a in occ for a in cl): continue
            loc = dict(zip(ns, xs)); ls = [abs(loc[a]-(loc[b] if b in loc else num[b])) for a, b in parents]; lc = [cls(a) for a in ls]
            if len(set(ls)) < len(ls) or any(a in occ or a > P//2-S0//2-3 or a < 1 or a < S0 and not (zone or b0 in loc) for a, (a0, b0) in zip(lc, parents)): continue
            if any(a < S0 for a in lc) : continue
            if bump in ns:                                               # one or two steps at each number and length
                z = {b for a in cl+lc for b in range(a-2, a+3)}
                if zone: z |= set(range(min(cl[0], lc[0])-1, max(cl[0], lc[0])+2))
                if z & occ: continue
                occ.update(z)
            elif zone:
                z = range(min(cl[0], lc[0]), max(cl[0], lc[0])+1)
                if any(a in occ for a in z): continue
                occ.update(z)
            occ.update(cl); occ.update(lc); num.update(loc); return xs
            
        raise Parity
    small = lambda h: cls(h) < S0
    cs = set(pl.ends) | {pl.e}-{None}                                    # the nodes of all ways; what hangs on them is a branch
    for x in t.size: cs |= set(t.up(x, pl.ends)[0])
    rest, G0 = {}, {}
    for x in reversed(t.order): G0[x], rest[x] = group([y for y in t.kids[x] if y not in cs], rest)
    half = lambda g: (g//2 if g % 2 == 0 else (g+P)//2) if P % 2 else (g+P)//2 if g % 2 == 0 else None
    i3, i5 = pow(3, -1, P), pow(5, -1, P)
    def lf(R, g):
        if not R: return [], []
        if len(R) == 2: return flat(R), [3*g*i5, 2*g*i5, g*i5, 4*g*i5]
        if isinstance(R[0], tuple): return list(R[0]), [g*i3, 2*g*i3]
        return [R[0]], [half(g % P)]
    held = set(); level = set()                                          # level: nodes of a triple; they need no steps
    low = {}                                                             # a left-over child that gets three less than half
    def kid(y, g):
        ns, a = lf(rest[y], g); return ns, [z-low[y] for z in a] if y in low else a
    def der(y, g):                                                       # classes of the children of y that its number g settles
        a = kid(y, g)[1] if rest[y] and not small(g) else []
        return [0] if None in a else [cls(z % P) for z in a]
    zones = []; points = []
    def zone(h, g):                                                      # h next to the small number g: g steps, kept clear
        c = cls(h); w = cls(g)+2; zones.append((c-w, c+w)); occ.update(range(c-w, c+w+1))
    def owed(nodes, h, a0, end=0, more=0, stats=stats):
        """h stands at a0 and is not paid. Nodes one after another (section 3)"""
        i = 0
        while i < len(nodes):
            y = nodes[i]; free3 = i+3 <= len(nodes) and not marks & set(nodes[i:i+3])
            if free3 and (P % 2 or h % 2 == 0):
                x3 = nodes[i:i+3]; done = False
                kept = (nodes[i-1] if i else a0) == au and small(h) and h > 2   # then the length h is kept for the way to u: h-1 in its place
                if kept: h -= 1
                j = next((j for j in range(i+3, len(nodes)) if nodes[j] in marks), len(nodes)); m = j-i-3+(more if j == len(nodes) else 0); last = m < 3      # more: a node that follows
                width = 9 if dry or not last else S0//2+9 if j < len(nodes) or more else end+9     # steps at the last number before a stop
                for z in STARTS:                                         # x, x-h, 2x-h, then m doublings up to the next stop
                    miss = 0; z = z[0]*P//z[1]
                    for x in range(z, z+min(P//60, 3000+2*S0 if not dry else 50000)):
                        xs = [x, (x-h) % P, (2*x-h) % P]
                        if bump in x3: xs[x3.index(bump)] += (1 if h > 1 else 3, -1, 1)[x3.index(bump)]
                        cl = [cls(a) for a in xs]; nx = [cls(2**(a+1)*xs[2]) for a in range(m if last else 1)]; fin = (cl+nx)[-1] if last else None
                        if x % 2 and P % 2 == 0 or not all(ok(a, b) for a, b in zip(x3, xs)) or any(a < P//15 or a > P//2-P//90 for a in cl+nx) \
                           or last and (any(abs(a-fin) < width+9 for a in points) or any(abs(a-fin) < width+9 for a in (cl+nx)[:-1])) or any(a0-width-9 < fin < a1+width+9 for a0, a1 in zones if last):
                            miss += 1
                            if miss > 64: break
                            continue
                        miss = 0
                        cl = cl+[a for y3, b in zip(x3, xs) for a in der(y3, b)]
                        if len(set(cl)) < len(cl) or any(a < S0+2 or a > P//2-S0//2-3 or a in occ or any(z in held for z in range(a-5, a+6)) for a in cl+nx) or any(abs(a-b) < 9 for a in nx for b in cl[:3]): continue
                        if kept and any(a in occ or a in held for a in range(cl[1]-4, cl[1]+5)): continue
                        done = True; break
                    if done: break
                if not done: raise Parity
                num.update(zip(x3, xs)); points.extend(cl[:3]+nx); level.update(x3); occ.update(cl[:3]); held.update(cl[3:]); occ.update(range(cls(xs[2])-2, cls(xs[2])+1))
                if kept: occ.update(range(cl[1]-4, cl[1]+5))             # one step there
                if bump in x3: occ.update(b for a in cl[:3] for b in range(a-4, a+5))
                h = xs[2]; i += 3; stats['three in a row'] += 1; continue
            if y in marks and y == two: h1 = pick(y, (2, 3))
            elif y == u: h1 = 1
            elif y in marks and not small(h): h1 = pick(y, (fresh(), fresh()+1))
            elif cls(h) == 1 and pl.U is None: h1 = pick(y, (2*h % P,))              # with u on P+1 the length 1 must be an edge
            elif (nodes[i-1] if i else a0) == au and small(h) and h > 2: h1 = pick(y, (2*h-1, 2*h-2))     # the length h is kept for the way to u
            elif h <= 2: h1 = pick(y, (2*h, 2*h+1))
            elif P-h <= 2: h1 = pick(y, (2*h-P, 2*h-P-1))                # the same turned over
            else:
                sg = 1 if h % P < P//2 else -1; fits = lambda a: not any(z in held for z in range(cls(a)-5, cls(a)+6)) and not any(z in occ or z in held or z < S0 for z in der(y, a))
                cand = [a for a in (2*h % P, (2*h-sg) % P) if fits(a)]
                if not any(ok(y, a) for a in cand):                      # an even number with a left-over child: 2h-2, the child on h-4
                    if len(rest[y]) == 1 and not isinstance(rest[y][0], tuple): low[y] = 3*sg
                    cand = [(2*h-2*sg) % P]
                    if not fits(cand[0]): raise Parity
                h1 = pick(y, cand); held.update(der(y, h1))
            if not small(h) and small(h1): zone(h, h1)
            put(y, h1); h = h1; occ.update(range(cls(h)-3, cls(h)+1) if not small(h) else ()); i += 1
        if end and not small(h): zone(h, end)
        return h
    # ---- the source, section 4
    two = None; wu, su = t.up(u, set(num))
    if u != pl.e and len(wu) > 1 and wu[-2] in marks|{pl.e} and wu[-2] not in (p, pl.x): two = wu[-2]    # the stop next to u gets 2
    if u in t.up(p, pl.ends)[0]: two = None
    d = None; stats['source: '+pl.source] += 1
    if pl.U is None: num[u] = P+1; d = 1
    elif pl.e is not None:
        if pl.x is not None: num[pl.x] = pick(pl.x, (P+c, P+c+1))
        d = num[pl.e] = 1 if pl.e == u else pick(pl.e, (2, 3)) if pl.e == two else pick(pl.e, (l, l+1))
    # ---- the way to p
    wp, a = t.up(p, set(num)-{p}); wp = wp[:-1]; g = num[a]
    au = t.up(u, set(num) | set(wp))[1] if u not in num and u not in wp else None
    if au == p or au is not None and t.par[u] == au: au = None
    through = pl.e is None or not wp or num[a] >= M or a == pl.e or au in wp
    if wp:
        if d is None: raise Fail('p next to a low, but not')
        y = wp[0]; h = val(a)
        h1 = pick(y, (h+d-1, h+d-2)) if a == au == pl.e and h > 2 else pick(y, (h+d, h+d+1)) if h > 0 else pick(y, (P+h-d, P+h-d-1))
        if y == u: h1 = 1
        if y == two: h1 = pick(y, (2, 3))
        put(y, h1); stats['p: first node'] += 1; owed(wp[1:], h1, y)
    else: stats['p next to '+('a low' if d is None else 'top' if g > M else 'x' if a == pl.x else 'e' if a == pl.e else 'P+1' if a == u else 'other')] += 1
    # ---- the way to u, from u outwards
    if u not in num:
        num[u] = 1
        wu, a = t.up(u, set(num)-{u}); w = wu[:-1][::-1]; h = 1; al = val(a) if a != p else 0
        if w:
            if al > 0 and through:
                h = owed(w[:-1], 1, u, 0, 1)
                if small(h): put(w[-1], pick(w[-1], (al+h, al+h+1)))
                else: owed(w[-1:], h, w[-2], al)
            else: h = owed(w, 1, u, al)
        elif al > 0 and a != two and a not in pl.ends: raise Fail('u next to a stop')
        stats['u: way from '+('p' if a == p else 'low' if al <= 0 else 'top' if num[a] > M else 'small')+', %d' % min(len(w), 3)] += 1
    # ---- further piles
    for y in others:
        if y in num: continue
        put(y, pick(y, (fresh(), fresh()+1))); h = num[y]
        wy, a = t.up(y, set(num)-{y}); owed(wy[:-1][::-1], h, y, cls(val(a)) if small(num[a]) else 0); stats['further piles'] += 1
    if dry: return top0[0]
    if top0[0] >= S0: raise Fail('S0')
    core = list(num); pairs = [(x, y) for x, y in t.E if x in num and y in num]
    for x in core:                                                       # steps at a generic number next to a small one
        if not small(num[x]): occ.add(cls(num[x]))
    for x, y in pairs:
        L = cls(num[x]-num[y])
        for z in (x, y):
            o = y if z == x else x
            if z not in level and not small(num[z]) and small(num[o]): occ.update(range(min(L, cls(num[z]))-1, max(L, cls(num[z]))+2))
        if not small(L): occ.add(L)
    # ---- 3. branches
    def joint(G, x, g):
        ns0 = flat(G[1:]); ns = list(ns0)
        for w in ns0: ns += flat([b for b in rest[w] if flat([b])[0] not in ns0])
        def form(a, b):
            rs = [c % P for c in FORM[G[0]](g, a, b)]; out = list(rs)
            for w, c in zip(ns0, rs): out += lf([b2 for b2 in rest[w] if flat([b2])[0] not in ns0], c)[1]
            return out
        gen(ns, form, x, [(y, t.par[y]) for y in ns]); return ns
    todo = []; single = ([], [])
    for x in sorted(core):                                               # children without a choice come first
        if not small(num[x]) and num[x] % P and rest[x]:
            ns = kid(x, num[x])[0]; gen(ns, lambda a, b: kid(x, num[x])[1], x, [(z, t.par[z]) for z in ns]); todo += ns
    for x in sorted(core):
        g = num[x]; ks = [y for y in t.kids[x] if y not in cs]
        if not ks: continue
        if g % P == 0:
            for y in ks: R = lf(rest[y], 1)[0]; gen([y]+R, lambda a, b: [a]+lf(rest[y], a)[1], x, [(z, t.par[z]) for z in [y]+R]); todo += [y]+R
            continue
        for G in G0[x]: todo += joint(G, x, g)
        for b in rest[x]:
            b = flat([b])[0]
            if not small(g): continue
            if x in pl.ends: single[x in pl.top].append((g, x, b)); continue
            R = lf(rest[b], 1)[0]; gen([b]+R, lambda a, c: [a]+lf(rest[b], a)[1], x, [(z, t.par[z]) for z in [b]+R], zone=1); todo += [b]+R
    for L1 in single:
        L1.sort(key=lambda c: c[0])
        while L1:
            g, x, b = L1.pop(0); R = lf(rest[b], 1)[0]
            if len(L1) % 2 == 0: gen([b]+R, lambda a, c: [a]+lf(rest[b], a)[1], x, [(z, t.par[z]) for z in [b]+R], zone=1); todo += [b]+R; continue
            miss = [0]; g1, x1, b1 = L1.pop(0); R1 = lf(rest[b1], 1)[0]; w = abs(g-g1)   # c at g, g-c at g1: |g-g1| steps
            for i in range(min(P//20, 3000+2*S0)):
                a = P//5+i; xs = [a]+lf(rest[b], a)[1]+[(g-a) % P]+lf(rest[b1], (g-a) % P)[1]; ns = [b]+R+[b1]+R1
                if any(z is None for z in xs): continue
                xs = [z % P for z in xs]; cl = [cls(z) for z in xs]; loc = dict(zip(ns, xs))
                if hopeless(miss, all(ok(z, y) for z, y in loc.items())): continue
                ls = [abs(loc[z]-(loc[t.par[z]] if t.par[z] in loc else num[t.par[z]])) for z in ns]
                lc = [cls(z) for z in ls]; al = set(cl) | set(lc); al |= set(range(min(cls(a), cls(a-g), cls(a-g+g1))-1, max(cls(a), cls(a-g), cls(a-g+g1))+2))
                if len(set(cl)) < len(cl) or len(set(ls)) < len(ls) or any(z in occ or z < S0 or z > P//2-S0//2-3 for z in al): continue
                num.update(loc); occ.update(al); break
            else: raise Parity
            todo += ns
    while todo:
        x = todo.pop()
        for G in G0[x]:
            if flat(G[1:])[0] not in num: todo += joint(G, x, num[x])
    if len(num) < t.n: raise Fail('forgotten')
    return num, P, M, e0, d
def absnum(pl, t, e0, a): return a+e0 if pl.vlow else t.N-a-e0
def parity(pl, t, num, e0): return sum(absnum(pl, t, e0, num[x]) for x in t.W) % 2

def finish(t, pl, num, P, M, e0, stats):
    """section 6: one matching of the free numbers with the free lengths, then exact sizes"""
    p, q, u = pl.p, pl.q, pl.u; U = num[u]; used = set(num.values()); ls = [abs(num[a]-num[b]) for a, b in t.E]; ul = set(ls)
    if len(used) < t.n or len(ul) < t.n-1 or 0 in ul: raise Fail('two equal')
    fn = [0 < x and x not in used for x in range(M+1)]; fl = [0 < x and x not in ul for x in range(M+1)]
    if sum(fn) != sum(fl): raise Fail('ends')
    bad = [x for x in range(1, M+1) if fl[x] and not fn[x]]; free = {x for x in range(1, M+1) if fn[x] and not fl[x]}; byl, byn = {}, {}
    for l0 in bad:
        prev = {l0: None}; dq = collections.deque([l0]); end = None
        while dq and end is None:
            l = dq.popleft()
            for who, x in (('p', P-l), ('u', U-l), ('p', P+l), ('u', U+l), ('q', l)):
                if not 1 <= x <= M or not fn[x]: continue
                if x in free: end = (l, x, who); break
                l2 = byn.get(x, x)
                if l2 not in prev: prev[l2] = (l, x, who); dq.append(l2)
        if end is None: raise Fail('no matching for length %d' % l0)
        l, x, who = end; free.discard(x)
        while True:
            byl[l] = (x, who); byn[x] = l
            if prev[l] is None: break
            l, x, who = prev[l]
    own = {}                                                             # length -> (pile, number)
    for l in range(1, M+1):
        if fl[l]: x, who = byl.get(l, (l, 'q')); own[l] = ({'p': p, 'q': q, 'u': u}[who], x)
    clean = [False]+[0 < c < P/2 and own.get(c) == (q, c) and own.get(P-c) == (q, P-c) for c in range(1, P//2+1)]; cnt = collections.Counter(w for w, x in own.values())
    stats['most forced leaves/rest'] = max(stats['most forced leaves/rest'], max(cnt[p], cnt[u])//t.n)
    need = {y: t.size[y]-cnt[y] for y in t.size if y not in (p, q)}
    if min(need.values()) < 0: raise Fail('pile too small')
    hi = P//2
    if P % 2 and need[u] % 2:                                            # one leaf more for u in the middle
        c = (P-1)//2
        if U == 1:
            if not clean[c]: raise Fail('middle')
            own[c] = (u, c+1); own[c+1] = (p, c); hi = c-1
        else: own[c+1] = (u, c+1); hi = c-1
        need[u] -= 1
    if P % 2 == 0: hi = P//2-1
    for y in sorted(need, key=lambda y: need[y]):
        g = num[y]; m = need[y]
        if m % 2: raise Fail('parity of a pile')
        m //= 2; run = {}; B = hi                                        # from the top down; class c joins the chain of c+g
        while m > 0:
            if hi < 3: raise Fail('no room')
            c = hi; hi -= 1
            if not clean[c]: continue
            step = 1 if g == P+1 else g
            if c+step <= B and run.get(c+step):
                b = c+step
                if g == P+1: own[P-c] = (y, b); own[b] = (y, P-c)
                else:                                                    # b -> c, P-c -> P-b; the ends of the chain go to p
                    own[c] = (y, b); own[P-b] = (y, P-c)
                m -= 1
            run[c] = True
        if g != P+1:                                                     # ends of chains: top class b: P-b -> b at p; bottom class c: c -> P-c at p
            for c in run:
                if not run.get(c+g): own[c] = (p, P-c)
                if not run.get(c-g): own[P-c] = (p, c)
    cnt = collections.Counter(w for w, x in own.values()); np_ = t.size[p]-cnt[p]
    if np_ % 2:
        if P % 2 or own[P//2] != (q, P//2): raise Fail('parity of p')
        own[P//2] = (p, P//2); np_ -= 1
    if np_ < 0: raise Fail('p too small')
    for c in range(1, (P+1)//2):
        if np_ == 0: break
        if own.get(c) == (q, c) and own.get(P-c) == (q, P-c): own[c] = (p, P-c); own[P-c] = (p, c); np_ -= 2
    if np_: raise Fail('no room for p')
    f = {x: absnum(pl, t, e0, a) for x, a in num.items()}; return f, [(h, absnum(pl, t, e0, x)) for h, x in own.values()]
def test(t, f, leaves):
    c = collections.Counter(h for h, _ in leaves); assert all(c[h] == t.size[h] for h in t.size) and len(leaves) == sum(t.size.values()), (c, t.size)
    N = t.N; assert f[t.v] == 0 and sorted(list(f.values())+[x for h, x in leaves]) == list(range(N+1))
    assert sorted([abs(f[a]-f[b]) for a, b in t.E]+[abs(f[h]-x) for h, x in leaves]) == list(range(1, N+1))

def plans(t):
    """section 5, in order"""
    d = min(t.dist[x] for x in t.size); near = sorted(x for x in t.size if t.dist[x] == d)
    for q in near:
        o = sorted(x for x in t.size if x != q); Q = [t.v]+t.up(q, {t.v})[0]
        for sh in [None]+[(k, c) for k in range(1, len(Q)) for c in t.kids[Q[k-1]] if c not in Q and c not in t.size]:
            for p, u in itertools.permutations(o, 2): yield q, p, u, sh
def solve(t, stats, scale=1):
    builds = plans_ = 0
    for q, p, u, sh in plans(t):
        t2 = t; od = [x for x in t.size if x not in (p, q, u) and t.size[x] % 2]
        if od: t2 = Tree(t.n+len(od), t.E+[(x, t.n+i) for i, x in enumerate(od)], {x: t.size[x]-(x in od) for x in t.size}, t.v)
        try: pl = Plan(t2, q, p, u, sh)
        except Fail: continue
        st = collections.Counter(); plans_ += 1; builds += 1
        try: res = build(t2, pl, {}, 1, st)
        except Parity: stats['rule found no number'] += 1; continue      # nothing was asked of the parities here
        num, P, M, e0, d = res; k = 0
        if parity(pl, t2, num, e0):
            res = None
            tries = [({}, 0)]; inner = sorted(w for w in range(t2.n) if w not in pl.ends and w not in (p, u) and len(t2.adj[w])+t2.size.get(w, 0) > 1)
            inner.sort(key=lambda w: w not in t2.W)
            tries += [({w: 1-num[w] % 2}, 1) for w in inner]             # one node gets the other parity, nodes of W first
            free = sorted((w for w in t2.W if w not in pl.ends and w not in (p, u)), key=lambda w: -t2.dist[w])
            tries += [({x: (num[x]+(x == w)) % 2 for x in free}, 1, w) for w in free]     # the lowest first: one node moves by one, all others of W keep their parity
            tries += [({x: (num[x]+(x == w)) % 2 for x in free}, 1) for w in free]
            for want, Podd, *bump in tries:
                st = collections.Counter(); builds += 1
                try: r2 = build(t2, pl, want, Podd, st, None, *bump)
                except Parity: continue
                if not parity(pl, t2, r2[0], r2[3]): res = r2; st['parity by '+('P' if not Podd else 'one node moved by one' if bump else 'a node')] += 1; break
            if res is None: continue
        num, P, M, e0, d = res
        if sh: st['free shift'] += 1
        st['first roles'] += plans_ == 1; st['first numbers'] += builds == 1; st['most numberings'] = builds
        f, lv = finish(t2, pl, num, P, M, e0, st); test(t2, f, lv)
        for a, b in st.items(): stats[a] = max(stats[a], b) if a.startswith('most') else stats[a]+b
        return pl
    raise Fail('no plan with an even sum')
def exhaustive(n, k, scale, part=0, parts=1):
    import networkx as nx, random
    rnd = random.Random(1)
    stats = collections.Counter(); seen = set(); bad = collections.defaultdict(list); tot = done = 0
    for T0 in nx.nonisomorphic_trees(n):
        for ps in itertools.combinations(range(n), k):
            for v in range(n):
                if T0.degree(v) == 1 and v not in ps: continue
                for par in itertools.product((0, 1), repeat=k):
                    nx.set_node_attributes(T0, {x: '%d%s' % (x == v, par[ps.index(x)] if x in ps else '-') for x in T0}, 'c')
                    key = nx.weisfeiler_lehman_graph_hash(T0, node_attr='c', iterations=n)
                    if key in seen: continue
                    seen.add(key); tot += 1; b = 2*scale
                    if tot % parts != part: continue
                    done += 1
                    t = sized(n, list(T0.edges), ps, v, par, rnd) if scale == 0 else Tree(n, T0.edges, {p: b*(1+(i == tot % k))+e for i, (p, e) in enumerate(zip(ps, par))}, v)
                    if t is None: bad['passed over as too large'].append((list(T0.edges), ps, v, par)); continue
                    try: solve(t, stats)
                    except (Fail, AssertionError) as ex: bad[str(ex)[:40]].append((list(T0.edges), t.size, v, sorted(t.W)))
    print(f'build.py all {n} {k}'+(f' (part {part+1} of {parts})' if parts > 1 else '')+f': {done} cases, not labelled {sum(map(len, bad.values()))}', dict(sorted(stats.items())), flush=True)
    for a, b in bad.items(): print('   ', a, len(b), *b[:3], sep='\n      ')
def sized(n, E, ps, v, par, rnd, factor=20, most=5*10**6):
    """piles of at least factor*S0 leaves, S0 from a dry run with huge piles; None if the tree would have more than most nodes"""
    t = Tree(n, E, {p: 10**12+e for p, e in zip(ps, par)}, v); big = 0
    for q, p, u, sh in plans(t):
        try: pl = Plan(t, q, p, u, sh)
        except Fail: continue
        try: big = max(big, 2*build(t, pl, {}, 1, collections.Counter(), -1))
        except (Parity, Fail): pass
        if sh: break
    b = factor*big+3000*n
    return None if b*(len(ps)+1) > most else Tree(n, E, {p: b*rnd.choice((1, 1, 2))+e for p, e in zip(ps, par)}, v)
def many(runs, seed, ns=(6, 7, 8, 9, 10, 12, 16, 24), ks=(3, 3, 3, 3, 3, 3, 3, 4, 5), most=5*10**6):
    import random
    rnd = random.Random(seed); stats = collections.Counter(); done = bad = skip = 0; r0 = collections.Counter()
    while done < runs:
        n = rnd.choice(ns); k = rnd.choice(ks); deep = rnd.choice((0, .5, .9)); E = [((i-1 if rnd.random() < deep else rnd.randrange(i)), i) for i in range(1, n)]
        deg = collections.Counter(x for e in E for x in e); ps = rnd.sample(range(n), k); v = rnd.choice([x for x in range(n) if deg[x] > 1 or x in ps])
        t = sized(n, E, ps, v, [rnd.randrange(2) for _ in ps], rnd, most=most)
        if t is None: skip += 1; continue
        done += 1; r0[n, k] += 1
        try: solve(t, stats)
        except (Fail, AssertionError) as ex: bad += 1; print('not labelled', str(ex)[:60], n, E, t.size, v, sorted(t.W), flush=True)
    print(f'build.py {runs} {seed}: labelled {runs-bad} of {runs} (nodes, piles)', dict(sorted(r0.items())), '; passed over as too large', skip, dict(sorted(stats.items())))
if __name__ == '__main__':
    if sys.argv[1] == 'all': exhaustive(*map(int, sys.argv[2:]))
    elif sys.argv[1] == 'linear': many(int(sys.argv[2]), int(sys.argv[3]), (40, 80, 160), (3, 3, 4), 6*10**6)
    else: many(int(sys.argv[1]), int(sys.argv[2]))
