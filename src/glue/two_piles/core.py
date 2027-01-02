#!/usr/bin/env python3
"""Tools for notes/zero_two_piles.md. A tree is a small rest (edges E on 0..n-1), two piles of leaves, and a node v.
Numbers inside the programs: the innermost node of the low end has 0 (piles on 0 and P), or the piles are on 0 and d."""
import random, collections
class Clash(Exception): pass                                            # a free number hit another one: draw again
class Gap(Exception): pass                                              # the list of cases has a hole: must never happen

class Tree:
    def __init__(t, n, E, size, v):
        t.n, t.E, t.size, t.v = n, list(E), dict(size), v; t.adj = [[] for _ in range(n)]
        for a, b in t.E: t.adj[a].append(b); t.adj[b].append(a)
        t.par = {v: None}; t.order = [v]
        for x in t.order:
            for y in t.adj[x]:
                if y not in t.par: t.par[y] = x; t.order.append(y)
        t.N = n-1+sum(size.values()); t.ch = {x: [y for y in t.adj[x] if t.par[y] == x] for x in range(n)}
        t.W = {x for x in range(n) if (len(t.adj[x])+size.get(x, 0)) % 2 == 0}
        t.rest = {}; t.groups = {}
        for x in reversed(t.order): t.groups[x], t.rest[x] = t.plan(t.ch[x])
    def up(t, x, S):
        r = []
        while x not in S: r.append(x); x = t.par[x]
        return r[::-1], x
    def two(t, y): return len(t.rest[y]) == 1 and not isinstance(t.rest[y][0], tuple)      # "a 2": one clean child is left over at y
    def plan(t, kids):
        """groups with a free number, and what is left over: [], [1], [2] or [2, 2] (a 2 is written (node, its child))"""
        one = [k for k in kids if not t.two(k)]; two = [(k, t.rest[k][0]) for k in kids if t.two(k)]; G = []; out = []
        if len(one) % 2 and two: G.append(('12', two.pop(), one.pop()))
        while len(two) >= 3: G.append(('222', two.pop(), two.pop(), two.pop()))
        one.sort(key=lambda k: len(t.rest[k]))                            # a 1 with something left over is taken last: then it is absorbed
        while len(one) >= 3: G.append(('11', one.pop(0), one.pop(0)))
        if len(one) == 2: G.append(('11', one.pop(), one.pop()))
        for k in one:
            if t.rest[k]: G.append(('1+%d' % len(t.rest[k]), k, *t.rest[k]))
            else: out.append(k)
        return G, out+two
FORM = {'11': lambda g, x, y: [x, g-x], '12': lambda g, x, y: [2*x, x, g-2*x], '222': lambda g, x, y: [2*x, x, y, y-2*x, g-y, g-2*x],
        '1+1': lambda g, x, y: [x, g-x, g-2*x], '1+2': lambda g, x, y: [2*x, x, 2*x-g, x-g, -x-g]}
def flat(G): return [z for a in G for z in (a if isinstance(a, tuple) else (a,))]

def test(t, f, lv):
    """f: numbers of the rest, lv: list of (pile, number). Everything is tested from the edges; 0 or N on v"""
    N = t.N; c = collections.Counter(h for h, _ in lv)
    assert all(c[h] == t.size[h] for h in t.size) and len(lv) == sum(t.size.values()), 'piles'
    a = sorted(list(f.values())+[x for _, x in lv]); assert len(f) == t.n and a == list(range(N+1)), 'numbers'
    l = sorted([abs(f[x]-f[y]) for x, y in t.E]+[abs(f[h]-x) for h, x in lv]); assert l == list(range(1, N+1)), 'lengths'
    assert f[t.v] in (0, N), 'v'

class Ends:
    """the way Q in zigzag, v outermost; push[k] = nodes that hang at Q[k] and go to the other end just before Q[k+1]"""
    def __init__(s, t, Q, push=None, low_last=0):
        push = push or {}; seq = []
        for i, x in enumerate(Q):
            if i: seq += [(y, i % 2) for y in push.get(i-1, [])]
            seq.append((x, i % 2))
        lo = (len(Q)-1) % 2; s.low = [x for x, b in seq if b == lo]; s.top = [x for x, b in seq if b != lo]; s.e = len(s.low)-1-low_last
        s.num = {x: i-s.e for i, x in enumerate(s.low)}; s.num.update({x: t.N-s.e-i for i, x in enumerate(s.top)})
        s.M = t.N-s.e-len(s.top); s.seq = [x for x, b in seq]; s.t = t     # free numbers and lengths: below M+1
    def out(s, num, lv):
        f = {x: a+s.e for x, a in num.items()}; lv = [(h, a+s.e) for h, a in lv]
        if f[s.t.v]: f = {x: s.t.N-a for x, a in f.items()}; lv = [(h, s.t.N-a) for h, a in lv]
        return f, lv

# ---------------------------------------------------------------- piles on 0 and P
class Classes:
    def __init__(s, t, rnd, num, M, P, q, p):
        s.t, s.rnd, s.num, s.M, s.P, s.q, s.p = t, rnd, dict(num), M, P, q, p; s.num[p] = P; s.sets = []
        if not 1 < P <= M+1: raise Clash('P')
        if M > 2*P-1: raise Clash('T > P')                                # section 3 needs T = M+1-P <= P; fails only for very small piles
    def put(s, x, r, exact=False):
        """node x gets the residue r (between 1 and P-1), or exactly r"""
        a = r if exact else r % s.P
        if x in s.num or a in s.num.values() or not 0 < a <= s.M: raise Clash('taken')
        s.num[x] = a
    def frac(s, g, a, b):
        if g % b == 0: return g//b*a % s.P
        if s.P % 2 == 0 and b % 2 == 0 or s.P % 3 == 0 and b % 3 == 0 or s.P % 5 == 0 and b % 5 == 0: raise Clash('no fraction')
        return g*a*pow(b, -1, s.P) % s.P
    def off(s, x): return [y for y in s.t.ch[x] if y not in s.num]
    def owed(s, h, arm):
        """a number of class h is not yet paid; the nodes of the arm, up to the pile"""
        left = [s.t.plan([y for y in s.off(x) if y not in arm])[1] for x in arm]; skip = 0
        for i, (x, L) in enumerate(zip(arm, left)):
            if skip: skip -= 1; continue
            if not L and len(arm) > i+2 and not left[i+1] and not left[i+2]:     # three nodes with nothing left over: a free number, no doubling
                a = s.rnd.randrange(1, s.P); s.put(x, a); s.put(arm[i+1], a-h); s.put(arm[i+2], 2*a-h); h = (2*a-h) % s.P; skip = 2; continue
            if not L: h = 2*h % s.P; s.put(x, h); continue
            a = s.rnd.randrange(1, s.P)
            if isinstance(L[0], tuple):
                a += (a-h) % 2
                if a >= s.P: raise Clash('arm')
                s.put(x, a); s.put(L[0][0], a-h); s.put(L[0][1], s.frac(a-h, 1, 2) if s.P % 2 else (a-h)//2)
                if len(L) == 2: s.put(L[1][0], s.frac(a, 1, 3)); s.put(L[1][1], s.frac(a, 2, 3))
            else: s.put(x, a); s.put(L[0], a-h)
            h = a
    def fill(s, merged=(), how=None, sure=False):
        """merged: lists of nodes of one class whose branches are grouped together. how: node -> 'A', 'B', 'H' for a 2 left over there"""
        t, P = s.t, s.P; how = how or {}; seen = {x for m in merged for x in m}
        todo = [list(m) for m in merged]+[[x] for x in s.num if x not in seen]; cls = {min(a % P, -a % P) for a in s.num.values()}; lens = set()
        for x, y in t.E:
            if x in s.num and y in s.num:
                l = abs(s.num[x]-s.num[y])
                if l in lens or not l: raise Clash('core')
                lens.add(l)
        used = set(s.num.values())
        def place(ns, rs, fresh=True):
            loc = {}
            for x, r in zip(ns, rs):
                r %= P
                if r == 0 or 2*r == P or r in used or r in loc.values() or fresh and min(r, P-r) in cls: return False
                loc[x] = r
            ls = [abs(loc[x]-(loc[t.par[x]] if t.par[x] in loc else s.num[t.par[x]])) for x in ns]
            if len(set(ls)) < len(ls) or lens & set(ls) or 0 in ls or P in ls or max(ls) > s.M: return False
            s.num.update(loc); used.update(loc.values()); lens.update(ls); cls.update(min(r, P-r) for r in loc.values()); return True
        while todo:
            m = todo.pop(); g = s.num[m[0]] % P; assert all(s.num[x] % P == g for x in m); K = [y for x in m for y in s.off(x)]
            if not K: continue
            if g == 0:                                                   # at a pile every child is free
                for y in K:
                    for _ in range(400):
                        x = s.rnd.randrange(1, P); R = t.rest[y]
                        if t.two(y):
                            if place([y, R[0]], [2*x, x]): break
                        elif place([y], [x]): break
                    else: raise Clash('full')
                    todo.append([y])
                    if t.two(y): todo.append([R[0]])
                continue
            G, L = t.plan(K)
            for a in G:
                ns = flat(a[1:])
                for _ in range(400):
                    if place(ns, FORM[a[0]](g, s.rnd.randrange(1, P), s.rnd.randrange(1, P))): break
                else: raise Clash('full')
                todo += [[y] for y in ns]
            if L:
                ns = flat(L); w = how.get(m[0], 'A')
                if len(ns) == 1: rs = [s.frac(g, 1, 2)]
                elif len(ns) == 4: rs = [s.frac(g, k, 5) for k in (3, 2, 1, 4)]
                else: rs = {'A': lambda: [s.frac(g, 1, 3), s.frac(g, 2, 3)], 'B': lambda: [-g, -2*g], 'H': lambda: [s.frac(g, 1, 2), s.frac(g, 1, 4)]}[w]()
                if not place(ns, rs, False): raise Clash('left over')
                todo += [[y] for y in ns]
        if len(s.num) < t.n: raise Gap('forgotten')
        return s.leaves(sure)
    def leaves(s, sure=False):
        """class by class: number x has length x at q and |x-P| at p"""
        t, P, M = s.t, s.P, s.M; used = {a for a in s.num.values() if 0 < a <= M}
        ul = {abs(s.num[a]-s.num[b]) for a, b in t.E}; ul = {l for l in ul if l <= M}
        if P not in ul and P <= M: raise Gap('length P is not used')
        mark = {min(a % P, -a % P) for a in used | ul}; lv = []; need = t.size[s.p]; free = []; opts = []
        for c in range(0, P//2+1):
            reps = sorted({a for a in (c, P-c, P+c, 2*P-c) if 0 < a <= M})
            if c not in mark:
                lv += [(s.q, a) for a in reps if a > P]
                free.append(c); continue
            ns = [a for a in reps if a not in used]; ls = [a for a in reps if a not in ul]
            if len(ns) != len(ls): raise Clash('class not balanced')
            res = {}
            def go(i, got, k):
                if i == len(ns): res.setdefault(k, list(got)); return
                for h, l in ((s.q, ns[i]), (s.p, abs(ns[i]-P))):
                    if l in ls and l not in [b[1] for b in got]: go(i+1, got+[((h, ns[i]), l)], k+(h == s.p))
            go(0, [], 0)
            if not res: raise Clash('class can not be dealt')
            opts.append({k: [b[0] for b in r] for k, r in res.items()})
        k0 = [min(o) for o in opts]; need -= sum(k0); half = P % 2 == 0 and P//2 in free
        if need % 2 and not half:
            j = next((j for j, o in enumerate(opts) if any((k-k0[j]) % 2 for k in o)), None)
            if j is None: raise (Gap if sure else Clash)('parity')
            k = min(k for k in opts[j] if (k-k0[j]) % 2); need -= k-k0[j]; k0[j] = k
        for o, k in zip(opts, k0): lv += o[k]
        if need < 0: raise Clash('p too small')
        for c in free:
            if c == 0: continue
            if 2*c == P:
                who = s.p if need % 2 else s.q; need -= need % 2; lv.append((who, c))
        for c in free:
            if c == 0 or 2*c == P: continue
            who = s.q
            if need: who = s.p; need -= 2
            lv += [(who, c), (who, P-c)]
        if need: raise Clash('p too large')
        return s.num, lv
