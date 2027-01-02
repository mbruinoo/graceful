#!/usr/bin/env python3
"""The closing lemmas of notes/zero_one_pile.md as a program (whole numbers of any size; no search, only random free numbers).
A tree is a list of kid lists, node 0 = p.  Closer(kids).head(G node, its kids) numbers everything below a node that already has a number,
so that the set of new lengths is the set of new numbers.  Every result is tested from the edges alone (test)."""
import random
class Clash(Exception): pass
class Fail(Exception): pass
def v2(x): return (x & -x).bit_length()-1 if x else 10**9
class Closer:
    def __init__(s, kids, rnd=None):
        s.k = kids; s.f = {}; s.used = set(); s.hook = {}; s.rnd = rnd or random.Random(1); n = len(kids)
        s.par = [None]*n
        for u in range(n):
            for w in kids[u]: s.par[w] = u
        s.stat = {}
    def note(s, t): s.stat[t] = s.stat.get(t, 0)+1
    def put(s, u, x):
        if x != int(x) or x <= 0 or x in s.used: raise Clash(f'node {u}')
        s.f[u] = x; s.used.add(x)
    def pick(s, lo, hi, mod=1, res=0):
        a = s.rnd.randrange(int(lo), int(hi)); return a-(a-res) % mod
    def pick2(s, lo, hi, h, res=0):
        """free number in (lo,hi), divisible by a high power of 2 (as high as the size allows, one less than h has if h is divisible)"""
        k = min(v2(h)-1 if v2(h) > 60 else 10**9, max(1, int(hi-lo).bit_length()-40)); return s.pick(lo, hi, 1 << k, res)
    # ---- shape
    def sub(s, u):
        o = [u]
        for x in o: o += s.k[x]
        return o
    def pure(s, u): return all(len(s.k[x]) % 2 == 0 for x in s.sub(u))
    def odd_low(s, u):
        """a node with an odd number of kids at depth >= 2 in the branch u, with none below it"""
        d = {u: 0}; best = None
        for x in s.sub(u):
            for w in s.k[x]: d[w] = d[x]+1
            if d[x] >= 2 and len(s.k[x]) % 2 and (best is None or d[x] > d[best]): best = x
        return best
    def deep(s, u): return s.odd_low(u) is not None
    # ---- a node on a number divisible by a high power of 2: everything closes (pairs and halves; Lemma F+ does this at linear cost)
    def zero(s, u, skip=()):
        h = s.f[u]; K = [w for w in s.k[u] if w not in skip and w not in s.f]; s.rnd.shuffle(K)
        if u in s.hook:
            done = s.hook.pop(u)(u); K = [w for w in K if w not in s.f and w not in done]
        if K and v2(h) < 8: raise Clash('2-power used up')
        while len(K) > 1:
            a, b = K.pop(), K.pop(); y = s.pick2(h//5, 2*h//5, h); s.put(a, y); s.put(b, h-y); s.zero(a); s.zero(b)
        if K: s.put(K[0], h//2); s.zero(K[0])
    # ---- two pure branches at any head (Lemma P)
    def pair(s, G, a, b):
        g = G if isinstance(G, int) else G
        if not s.k[b] or (s.k[a] and all(not s.k[x] for x in s.k[b])): a, b = b, a
        if not s.k[a] or all(not s.k[x] for x in s.k[a]):      # a: a leaf or a star: it takes the odd number
            y = s.pick2(g//5, 2*g//5, 0); s.put(b, y); s.zero(b); s.put(a, g-y); s.heads(a, s.k[a]); s.note('pair, one small'); return
        # the lowest star w in a; its parent m has another kid that is a leaf or a star
        d = {a: 0}
        for x in s.sub(a):
            for w in s.k[x]: d[w] = d[x]+1
        w = max((x for x in d if s.k[x]), key=lambda x: d[x]); m = s.par[w]; o = next(x for x in s.k[m] if x != w)
        assert d[w] >= 1 and all(not s.k[x] for x in s.k[w]) and all(not s.k[x] for x in s.k[o])
        box = {}
        def hk(u):
            M = s.f[u]; W = s.pick(M//8, M//4, 1 << 30 if M > 1 << 60 else 1, g); box['w'] = W; s.put(w, W); s.put(o, M-W); return (w, o)
        y = s.pick2(g//5, 2*g//5, 0); s.hook[m] = hk; s.put(a, y); s.zero(a); W = box['w']; y2 = g-y-W
        s.put(b, y2); s.zero(b); l, l2 = s.k[w][:2]; s.put(l, g-y); s.put(l2, g-y2); s.heads(w, s.k[w][2:]); s.heads(o, s.k[o]); s.note('pair, star below')
    # ---- a deep branch A pays for a single kid z on head g (Lemma D): numbers z, m = z+u, w = g-z, l = g-2z-u
    def gadget(s, A, g, z):
        w = s.odd_low(A); m = s.par[w]; u = s.par[m]
        def hk(x):
            U = s.f[u]
            if U == z and len(s.k[m]) % 2 == 0:       # w at depth 2 and a kid e of m left over: m free, e = m-y
                e = next(q for q in s.k[m] if q != w); M = s.pick2(z*11//10, z*3//2, z); s.put(m, M); s.put(e, M-z); s.put(w, g-z); l = s.k[w][0]; s.put(l, g-z-M)
                s.later.append(lambda: (s.zero(e), s.zero(m, (w, e)), s.heads(w, s.k[w][1:]), s.heads(l, s.k[l]))); s.note('gadget with e'); return (m,)
            s.put(m, z+U); s.put(w, g-z); l = s.k[w][0]; s.put(l, g-2*z-U)
            s.later.append(lambda: (s.zero(m, (w,)), s.heads(w, s.k[w][1:]), s.heads(l, s.k[l]))); return (m,)
        s.hook[u] = hk
    later = []
    def run_later(s):
        while s.later: s.later.pop()()
    # ---- any set of branches at any head (Lemma L)
    def kind(s, u):
        """shape of a branch that is not deep, up to pairs of pure branches: (pure kids mod 2, legs) -> E (closes), 1 (like a leaf), P (like a leg)"""
        i = sum(s.pure(x) for x in s.k[u]) % 2; j = sum(not s.pure(x) for x in s.k[u]); return s.red(i, j)
    @staticmethod
    def red(i, j):
        """i leaves, j legs -> content"""
        if i and j: i -= 1; j -= 1
        j %= 3; return '1' if i else {0: '', 1: 'P', 2: '2'}[j]
    def sort(s, S):
        D = [x for x in S if s.deep(x)]; R = [x for x in S if x not in D]; A = []; B = []; E = []
        for x in R: {'': A, '1': B, 'P': E, '2': E}[s.kind(x)].append(x)
        return D, A, B, E          # deep, like a leaf, like a leg, closing (path of three; node with two legs)
    def legkid(s, a):
        """a is like a leg: put the other kids of a aside (they close at a); returns (b, rest)"""
        D, A, B, E = s.sort(s.k[a]); assert not D
        # kids of a: i leaves, j legs, content '1'
        if A and len(A) % 2 and not len(B) % 3: b = A[0]
        elif A: b = A[0]
        else: raise Fail('leg without leaf')
        return b, [x for x in s.k[a] if x != b]
    def heads(s, a, S):
        """close the set S of branches at node a (any number)"""
        s.close(s.f[a], list(S))
    def close(s, g, S):
        D, A, B, E = s.sort(S); 
        for e in E: s.unit(g, e)
        while len(A) > 1: s.pair1(g, A.pop(), A.pop())
        while A and B: s.leafleg(g, A.pop(), B.pop())
        while len(B) > 2: s.threelegs(g, B.pop(), B.pop(), B.pop())
        if (A or B) and not D: raise Fail('left '+'1'*len(A)+'P'*len(B)+f' mod12 {g % 12}')
        if D:
            a = D.pop()
            if A:
                y = s.pick2(g//5, 2*g//5, 0); s.put(a, y); s.zero(a); s.put(A[0], g-y); s.heads(A[0], s.k[A[0]]); s.note('deep + leaf')
            elif len(B) == 1:
                y = s.pick2(g//6, g//5, 0); t = B[0]; b, rest = s.legkid(t); z = s.pick2(g//20, g//10, 0); s.put(t, g-y); s.put(b, z); s.gadget(a, g-y, z); s.put(a, y); s.zero(a); s.run_later(); s.zero(b); s.heads(t, rest); s.note('deep + leg')
            elif len(B) == 2:
                y = s.pick2(.28*g if g < 1 << 900 else g*28//100, g*3//10, 0); a2 = 2*y; a1 = g-a2; t1, t2 = B; b1, r1 = s.legkid(t1); b2, r2 = s.legkid(t2); z = s.pick2(g*4//100, g*7//100, 0)
                s.put(t1, a1); s.put(t2, a2); s.put(b1, a1+y); s.put(b2, z); s.gadget(a, a2, z); s.put(a, y); s.zero(a); s.run_later(); s.zero(b2); s.heads(b1, s.k[b1]); s.heads(t1, r1); s.heads(t2, r2); s.note('deep + two legs')
            else: D.append(a)
            for a in D:
                y = s.pick2(g//5, 3*g//10, 0); s.gadget(a, g, y); s.put(a, y); s.zero(a); s.run_later(); s.note('deep alone')
    def pair1(s, g, a, b):
        if s.pure(a) and s.pure(b): return s.pair(g, a, b)
        y = s.pick(g//5, 2*g//5); s.put(a, y); s.put(b, g-y); s.heads(a, s.k[a]); s.heads(b, s.k[b]); s.note('two like leaves')
    def leafleg(s, g, a, t):
        b, r = s.legkid(t); y = s.pick(g//5, 2*g//5, 2); s.put(a, g-y); s.put(t, y); s.put(b, y//2); s.heads(a, s.k[a]); s.heads(t, r); s.heads(b, s.k[b]); s.note('leaf + leg')
    def threelegs(s, g, *t):
        x = [s.pick(g*15//100, g*2//10), s.pick(g*25//100, g*3//10)]; x.append(g-sum(x)); ys = [g-x[2], g-x[0], g-x[1]]
        q = [s.legkid(i) for i in t]
        for i, y in zip(t, x): s.put(i, y)
        for (b, r), y in zip(q, ys): s.put(b, y)
        for i, (b, r) in zip(t, q): s.heads(i, r); s.heads(b, s.k[b])
        s.note('three legs')
    def unit(s, g, e):
        D, A, B, E = s.sort(s.k[e]); ct = s.red(len(A) % 2, len(B))
        if ct == 'P' :   # path of three e - t - b
            t = B[0]; b, r = s.legkid(t); x = s.pick(g//8, g//4); s.put(e, x); s.put(t, g-x); s.put(b, g-2*x)
            s.heads(e, [z for z in s.k[e] if z != t]); s.heads(t, r); s.heads(b, s.k[b]); s.note('path of three')
        else:
            assert ct == '2'; t1, t2 = B[:2]; b1, r1 = s.legkid(t1); b2, r2 = s.legkid(t2); x = s.pick(g//8, g//5, 4)
            s.put(e, x); s.put(t1, g-x); s.put(b1, g-2*x); s.put(t2, x//2); s.put(b2, x//4); s.heads(e, [z for z in s.k[e] if z not in (t1, t2)]); s.heads(t1, r1); s.heads(t2, r2); s.heads(b1, s.k[b1]); s.heads(b2, s.k[b2]); s.note('two legs on a node')
def selfpaid(kids, f, root, extra=()):
    """test from the edges: below root the lengths are the numbers"""
    num = []; le = []; st = [root]
    while st:
        u = st.pop()
        for w in kids[u]: num.append(f[w]); le.append(abs(f[u]-f[w])); st.append(w)
    return len(set(num)) == len(num) and sorted(num) == sorted(le) and f[root] not in num
if __name__ == '__main__':
    import sys
    rnd = random.Random(int(sys.argv[2]) if len(sys.argv) > 2 else 1); T = int(sys.argv[1]) if len(sys.argv) > 1 else 2000
    ok = 0; left = {}; stat = {}; bad = 0
    for it in range(T):
        n = rnd.randrange(2, 34); mode = rnd.random(); par = [None]
        for i in range(1, n): par.append(rnd.randrange(max(0, i-rnd.choice((1, 3, 8, 40))), i))
        if mode < .4:    # mostly pure: give most nodes an even number of kids
            kids = [[] for _ in range(n)]
            for i in range(1, n): kids[par[i]].append(i)
            for u in range(1, n):
                if len(kids[u]) % 2 and rnd.random() < .95: par.append(u)
            n = len(par)
        kids = [[] for _ in range(n)]
        for i in range(1, n): kids[par[i]].append(i)
        for r in range(12):
            G = (rnd.getrandbits(3000) | 1 << 3000)//12*12+r; done = None
            for t in range(6):
                c = Closer(kids, rnd); c.later = []; c.f[0] = G; c.used.add(G)
                try: c.close(G, kids[0]); done = True; break
                except Clash as e: done = str(e)
                except Fail as e: done = e; break
            if done is True:
                assert len(c.f) == n and selfpaid(kids, c.f, 0), par; ok += 1
                for a, b in c.stat.items(): stat[a] = stat.get(a, 0)+b
            elif isinstance(done, Fail):
                assert not any(c.deep(x) for x in kids[0]), par; left[str(done)[:7]] = left.get(str(done)[:7], 0)+1
            else: bad += 1; print('clash', done[:9], r, par)
    print('closed and tested', ok, '; one content left, no deep branch', left, '; not built', bad); print('moves used', stat)
