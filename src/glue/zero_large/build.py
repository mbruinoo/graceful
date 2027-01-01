#!/usr/bin/env python3
"""The proof of notes/zero_anywhere.md as a program.  Input: a tree, a node p with a very large pile of leaves, a
neighbour v of p.  Output: a graceful labelling with v on 0, or "exception" (two stars).  The pile is not listed: it
takes all numbers that are left.  Each labelling is checked at the end from scratch.
  python3 build.py TREES MAXSIZE SEED"""
import sys, random
from collections import Counter
from rows import ROWS, parse, place
rnd = random.Random(1)
class Nd:
    def __init__(s, kids=()): s.k = list(kids); s.x = None
    def walk(s):
        yield s
        for c in s.k: yield from c.walk()
def can(t): return '(' + ''.join(sorted(can(c) for c in t.k)) + ')'
def leafy(t): return not t.k
def leg(t): return len(t.k) == 1 and leafy(t.k[0])
def tail1(t): return len(t.k) == 1 and leg(t.k[0])
def tail2(t): return len(t.k) == 2 and all(map(leg, t.k))
# ---- numbers
class Full(Exception): pass
def new(used, xs):
    return all(x > 0 for x in xs) and len(set(xs)) == len(xs) and not any(x in used for x in xs)
def give(used, pairs):
    for nd, x in pairs: nd.x = x; used.add(x)
def pick(used, f, tries=2000):
    for _ in range(tries):
        r = f()
        if r and all(x == int(x) for _, x in r):
            r = [(a, int(x)) for a, x in r]
            if new(used, [x for _, x in r]): give(used, r); return
    raise Full
def rr(a, b, m=1): return m*rnd.randint(int(a)//m+1, int(b)//m)
def add(used, u, kind, S, root):
    """put a unit back at node u (number h > 0), or at p (root: number and length agree)"""
    h = u.x
    if kind == '2 leaves':
        def f(): y = rr(h/4, 3*h/4); return [(S[0], y), (S[1], h-y)]
    elif kind == 'leaf+leg':
        def f(): y = rr(h/4, 3*h/4, 2); return [(S[1], y), (S[0], h-y), (S[1].k[0], y//2)]
    elif kind == '3 legs':
        def f():
            a, b = rr(h/5, 2*h/5), rr(h/5, 2*h/5); y = [a, b, h-a-b]
            return [(S[i], y[i]) for i in range(3)] + [(S[i].k[0], h-y[i-1]) for i in range(3)]
    elif root:
        big = u.big
        def f():
            x = rr(big/9, big/2, 4)
            if kind == 'leaf': return [(S[0], x)]
            if kind == 'leg': return [(S[0], x), (S[0].k[0], x//2)]
            if kind == 'tail 1': c = S[0].k[0]; return [(S[0], x), (c, x//2), (c.k[0], x//4)]
            a, b = S[0].k; y = rr(x/4, 3*x/4, 2); return [(S[0], x), (a, y), (b, x-y), (a.k[0], y//2), (b.k[0], (x-y)//2)]
    else:
        def f():
            x = rr(h/8, 3*h/8, 4); a = S[0].k[0]; r = [(S[0], x), (a, h-x), (a.k[0], h-2*x)]
            if kind == 'tail 2': b = S[0].k[1]; r += [(b, x//2), (b.k[0], x//4)]
            return r
    pick(used, f)
def units(v, p):
    for side, top in (('v', v), ('p', p)):
        for u in top.walk():
            L = [c for c in u.k if leafy(c)]; G = [c for c in u.k if leg(c)]
            if u is p:
                for c in u.k:
                    for nm, t in (('leaf', leafy), ('leg', leg), ('tail 1', tail1), ('tail 2', tail2)):
                        if t(c): yield u, nm, [c]
                continue
            if len(L) >= 2: yield u, '2 leaves', L[:2]; yield u, '2 leaves', L[-2:]
            if L and G: yield u, 'leaf+leg', [L[0], G[0]]
            if len(G) >= 3: yield u, '3 legs', G[:3]
            for c in u.k:
                if tail1(c): yield u, 'tail 1', [c]
                if tail2(c): yield u, 'tail 2', [c]
def odd_nodes(v, p): return [u for t in [v]+p.k for u in t.walk() if len(u.k) % 2]
def star(v): return len(v.k) == 1 and all(map(leafy, v.k[0].k))
def bad(v, p, N):
    """the trees that p on 0, v on N cannot do in general"""
    bare = all(map(leafy, p.k))
    if N % 4 == 0: return False
    if bare and star(v) and len(v.k[0].k) % 2: return True                    # D(a,b), a odd
    if N % 2 == 0: return False
    return odd_nodes(v, p) == [v] or (bare and len(v.k) == 2 and all(map(leg, v.k)))
KER = {}
for cls, site, unit, shape, form in ROWS:
    top = {}; st = []; last = None
    import re
    for t in re.findall(r'[a-z]\w*|\(|\)', shape):
        if t == '(': st.append(last)
        elif t == ')': st.pop()
        else:
            nd = Nd(); nd.name = t; top[t] = nd
            if st: top[st[-1]].k.append(nd)
            last = t
    par = parse(shape)
    KER[cls, can(top['v']), ''.join(sorted(can(c) for c in top['p'].k)) if 'p' in top else ''] = (top, par, form, site+' '+unit)
    if 'u free' in site: KER[cls, 'free', can(top['u'])] = (top, par, form, site+' '+unit)
SEEN = Counter()
def match(t, r, val):
    if 'N' not in r.__dict__: t.x = val.get(r.name, t.x)
    for c, d in zip(sorted(t.k, key=can), sorted(r.k, key=can)): match(c, d, val)
def kernel(v, p, N, used):
    cls = 'odd' if N % 2 else 'two'
    pl = [c for c in p.k if c.k]; key = cls, can(v), ''.join(sorted(map(can, pl)))
    if key in KER:
        top, par, form, nm = KER[key]; val = place(par, form, N, rnd); SEEN[cls+' '+nm] += 1
        match(v, top['v'], val)
        if pl: p2 = Nd(pl); match(p2, top['p'], val); p2.x = None
        v.x, p.x = N, 0
        used.update(val.values()); return
    # a chain: every node on the way down has one leaf beside it
    assert cls == 'odd' and len(v.k) == 1, key
    for start in [v.k[0]] + pl:
        ch = [start]
        while True:
            k2 = ch[-1].k
            if ('odd', 'free', can(ch[-1])) in KER and (len(ch) > 1 or start is not v.k[0]):
                top, par, form, nm = KER['odd', 'free', can(ch[-1])]; inv = start is v.k[0]
                if not inv and v.k[0].k: break
                for _ in range(5000):
                    val = place(par, form, N, rnd)
                    c1, u = val['c'], val['u']; hi = c1 if inv else N//2
                    if u < hi/2: break
                match(ch[-1], top['u'], val); used.update(val.values()); SEEN[cls+' chain '+nm] += 1
                v.x, p.x = N, 0; v.k[0].x = c1
                for _ in range(5000):
                    mid = sorted((rr(u, hi) for _ in ch[1:-1] + ([] if inv or len(ch) == 1 else [0])), reverse=True)
                    num = ([c1] if inv else []) + mid + [u]
                    lv = [a-b for a, b in zip(num, num[1:])]
                    fresh = mid + lv
                    if new(used, fresh): break
                else: raise Full
                for nd, x in zip(ch, num): nd.x = x
                for nd, nx, l in zip(ch, ch[1:], lv): next(c for c in nd.k if c is not nx).x = l
                used.update(fresh); return
            nxt = [c for c in k2 if c.k]
            if len(k2) != 2 or len(nxt) != 1: break
            ch.append(nxt[0])
    raise AssertionError(('no kernel', key))
def solve0(v, p, N, used):
    """p on 0, v on N"""
    v.x, p.x = N, 0; p.big = N
    U = list(units(v, p)); rnd.shuffle(U)
    for u, kind, S in U:
        keep = u.k; u.k = [c for c in keep if not any(c is s for s in S)]
        if not bad(v, p, N):
            solve0(v, p, N, used); u.k = keep; add(used, u, kind, S, u is p); return
        u.k = keep
    if U: kernel(v, p, N, used); return
    assert not p.k
    if not v.k: return
    if leafy(v.k[0]): assert N % 2 == 0; give(used, [(v.k[0], N//2)]); return
    if len(v.k) == 1: assert N % 4 == 0; give(used, [(v.k[0], N//2), (v.k[0].k[0], N//4)]); return
    assert N % 2 == 0
    def f(): y = rr(N/5, N/2, 2); return [(v.k[0], y), (v.k[1], N-y), (v.k[0].k[0], y//2), (v.k[1].k[0], (N-y)//2)]
    pick(used, f)
def evens(used, t):
    """t has a number; every node below has an even number of children: pairs y, h-y"""
    todo = [c for c in t.k if c.x is None]; assert len(todo) % 2 == 0
    for a, b in zip(todo[::2], todo[1::2]):
        def f(h=t.x): y = rr(h/4, 3*h/4); return [(a, y), (b, h-y)]
        pick(used, f)
    for c in t.k: evens(used, c)
def solve1(v, p, N):
    """N odd, v the only node with an odd number of children, v has no leaf: a child c of v on -1, v on M+1"""
    M = N-2; used = {-1, 0, M+1}; v.x, p.x = M+1, 0
    c = min(v.k, key=lambda t: len(t.k)); c.x = -1; k = len(c.k); others = [t for t in v.k if t is not c]
    E = [e for e in p.k if e.k]
    g = next((t for t in c.k if t.k), None)
    if E or others:
        SEEN['c on -1, outside help'] += 1
        for _ in range(9999):
            if E: y = rr(M/3, M/2)
            else: y = rr(M/3, 2*M/3)
            x = rr(y/8, y/3); w = y-x-k//2; e = E[0] if E else others[0]
            l, l2 = e.k[:2]
            r = [(e, y), (l, x+k//2), (l2, w+k//2)] + [(c.k[i], x+i) for i in range(k//2)] + [(c.k[k//2+i], w+i) for i in range(k//2)]
            if not E: r.append((others[1], M+1-y)); 
            if new(used, [b for _, b in r]): give(used, r); break
        rest = [t for t in others if t.x is None]
        for a, b in zip(rest[::2], rest[1::2]):
            def f(): y = rr(M/4, 3*M/4); return [(a, y), (b, M+1-y)]
            pick(used, f)
    else:
        SEEN['c on -1, help below c'] += 1
        t = k//2; f1, f2 = sorted(g.k[:2], key=lambda a: -len(a.k))             # f2 has at most as many children
        for _ in range(9999):
            G = rr(M/3, 2*M/3); r = [(f1, G+t), (f2, t)] + [(nd, G-t+i) for i, nd in enumerate([q for q in c.k if q is not g][:t] + [g] + [q for q in c.k if q is not g][t:])]
            if new(used, [b for _, b in r]): give(used, r); break
        h = G+t
        for i in range(0, len(f2.k), 2):
            def f():
                z = rr(h/4, 3*h/4); return [(f2.k[i], z), (f1.k[i], z-t), (f2.k[i+1], h-z+t), (f1.k[i+1], h-z)]
            pick(used, f)
    for e in p.k:
        if e.x is None:
            def f(): return [(e, rr(M/4, M/2))]
            pick(used, f)
        evens(used, e)
    for t in v.k: evens(used, t)
def label(v, p, N):
    """numbers with v on 0 after turning over; returns list (node, number)"""
    lv = [c for c in v.k if leafy(c)]
    al = [v, p] + [u for t in v.k+p.k for u in t.walk()]
    if lv:
        keep = v.k; v.k = [c for c in keep if c.k]; j = len(lv)
        d = len(v.k) == 1 and star(v) and all(map(leafy, p.k))
        if d:                                                            # two stars and leaves at v: last leaf joins c
            c = v.k[0]; j -= 1; N1 = N-j; used = {0, N1}
            SEEN['two stars and a leaf'] += 1
            def f(): y = rr(N1/4, 3*N1/4, 2); return [(c, y), (lv[j], N1-y)] + ([(c.k[-1], y//2)] if len(c.k) % 2 else [])
            pick(used, f); v.x, p.x = N1, 0; evens(used, c)
            for q in p.k: pick(used, lambda: [(q, rr(N1/4, N1/2))])
        else: N1 = N-j; r = label(v, p, N1); assert r; v.k = keep; 
        if d:
            inner = [u for u in al if u.x is not None]
            for u in inner: u.x = N1-u.x
            v.k = keep
        for i in range(j): lv[i].x = N1+1+i
        return al
    bare = all(map(leafy, p.k)); used = {0, N}
    if bare and star(v) : return None                                    # two stars: the divisor rule decides
    two = bare and len(v.k) == 2 and all(map(leg, v.k))
    low = 0; top = N
    if N % 2 and two:
        M = N-2; (c1, c2) = v.k; SEEN['two legs, N odd'] += 1
        v.x, p.x, c1.x, c1.k[0].x, c2.x, c2.k[0].x = M+1, 0, -1, M-1, M, 1; top = M+1; used |= {M-1, M, 1, -1, M+1}
        for q in p.k: pick(used, lambda: [(q, rr(M/4, M/2))])
    elif N % 2 and odd_nodes(v, p) == [v]: solve1(v, p, N); top = N-1
    else: solve0(v, p, N, used)
    for u in al: u.x = top-u.x
    return al
def check(v, p, N, al):
    num = [u.x for u in al]; assert v.x == 0 and len(set(num)) == len(num) and 0 <= min(num) and max(num) <= N
    ln = [abs(v.x-p.x)] + [abs(u.x-c.x) for u in al for c in u.k]; assert len(set(ln)) == len(ln) and min(ln) > 0
    # the pile takes the other numbers: its lengths must be exactly the lengths not used; compare by exceptions
    P = p.x; S = set(num)                                                # numbers not free
    # lengths |P-a| for free a: count how often each length occurs; only lengths near an end or hit by S can differ
    if N < 200000:
        L = ln + [abs(P-a) for a in range(N+1) if a not in S]; assert sorted(L) == list(range(1, N+1))
    else:
        lo, hi = P, N-P; small = min(lo, hi); assert small < 1000
        # free a on the long side gives each length 1..max once, minus S; on the short side lengths 1..small again
        have = Counter(ln)
        sgn = 1 if hi >= lo else -1; mx = max(lo, hi)
        for d in range(1, small+1): have[d] += (P-sgn*d) not in S
        miss = {sgn*(a-P) for a in S if 0 < sgn*(a-P) <= mx}              # not given by the long side
        for l in range(mx+1, N+1): miss.add(l)
        assert miss == {l for l, c in have.items() if c} and max(have.values()) == 1
def rtree(s):
    nodes = [Nd() for _ in range(s)]; w = rnd.choice((1, 2, 4, 100))
    for i in range(1, s): nodes[rnd.randrange(max(0, i-w), i)].k.append(nodes[i])
    return nodes[0]
def copy(t): return Nd([copy(c) for c in t.k])
def evenize(t):
    for u in list(t.walk())[1:]:
        if len(u.k) % 2: u.k.append(Nd())
def tuples(s):
    """all rooted trees with s nodes as sorted tuples"""
    if s not in tuples.m:
        def forests(n, mx):
            if n == 0: yield (); return
            for a in range(min(n, mx[0]), 0, -1):
                for t in tuples(a):
                    if (a, t) > mx: continue
                    for f in forests(n-a, (a, t)): yield (t,)+f
        tuples.m[s] = [f for f in forests(s-1, (s, ((),)*99))]
    return tuples.m[s]
tuples.m = {}
def fromt(t): return Nd([fromt(c) for c in t])
def one(v, p, N):
    for _ in range(40):
        try:
            V, P = copy(v), copy(p); al = label(V, P, N)
            if al is None: return False
            check(V, P, N, al); return True
        except Full: pass
    raise SystemExit('no room')
if __name__ == '__main__':
    sys.setrecursionlimit(10000)
    small, trees, mx, seed = map(int, sys.argv[1:5]); rnd.seed(seed); n = ex = 0
    for s in range(2, small+1):                                          # all cores with s nodes: v side a nodes, p side s-a
        for a in range(1, s):
            for A in tuples(a):
                for B in tuples(s-a):
                    for r in range(4):
                        N = 10**12 + 4*rnd.randrange(10**6) + r; ok = one(fromt(A), fromt(B), N); n += 1; ex += not ok
                        if not ok: assert star(fromt(A))
    for key in list(KER):                                                # every row of the table as a tree of its own
        if key[1] == 'free': continue
        top = KER[key][0]; kv = [c for c in top['v'].k]; al = one(Nd(kv), top.get('p', Nd()), 10**12 + (1 if key[0] == 'odd' else 2) + 4*rnd.randrange(999)); assert al
    print('all cores to', small, 'nodes, N in each class mod 4:', n, 'cases,', n-ex, 'labelled and checked,', ex, 'two stars'); n = ex = 0
    for _ in range(trees):
        v, p = rtree(rnd.randint(1, mx)), rtree(rnd.randint(1, rnd.choice((1, mx))))
        if rnd.random() < .3: evenize(v); evenize(p)
        ok = one(v, p, 10**40 + rnd.randrange(10**6)); n += 1; ex += not ok
    print('random cores, each side to', mx, 'nodes:', n, 'cases,', n-ex, 'labelled and checked,', ex, 'two stars')
    print(len(SEEN), 'branches of the proof used;', 'rows never used:', [a for a in {k[0]+' '+KER[k][3] for k in KER} if a not in SEEN and a.replace(' ', ' chain ', 1) not in SEEN])
