"""Theorems 1 and 2 of theoremOP_B.md as one program: a tree, its pile node p, a node v, and N = H*s + r.
All of it at the size of the theorem, Lemma 1 (lemma1.py) included, and with no second try.
A finished labelling is tested from its edges alone (function test)."""
import random, sys
from collections import Counter
from lemma1 import *
import rows as rowfile

H = 2**261
ROWS = rowfile.read()
Nope = Exception


class Exc(Exception): pass              # the exception: two stars
class Few(Exception): pass              # Theorem 2: fewer absorbers than open top nodes


class Build:
    def __init__(self, ch, p, v, N, s, start=None):
        """ch: children seen from p, pile leaves left out (p has no leaf child here)"""
        self.ch, self.p, self.v, self.N = ch, p, v, N
        self.par = {c: n for n in ch for c in ch[n]}
        self.order = [p]
        for n in self.order: self.order.extend(ch[n])
        assert len(self.order) == s
        self.pk = {n: list(ch[n]) for n in ch}
        self.F = N//10**10
        self.E = Engine(self.F, s, start)
        self.val = self.E.val
        self.res, self.tasks, self.stat, self.spare = {}, [], Counter(), []
        self.spare = []
        self.odd = {n: len(ch[n]) % 2 == 1 for n in ch}
        self.oddbelow = {}
        for n in reversed(self.order): self.oddbelow[n] = any(self.odd[c] or self.oddbelow[c] for c in ch[n])

    # ---- small helpers
    def sub(self, r):
        out = [r]
        for n in out: out.extend(self.ch[n])
        return out
    def even(self, b): return not self.odd[b] and not self.oddbelow[b]
    def deep(self, b): return any(self.oddbelow[c] for c in self.ch[b])
    def leaf(self, n): return not self.ch[n]
    def star(self, b): return all(self.leaf(c) for c in self.ch[b])
    def cut(self, n): self.pk[self.par[n]].remove(n)
    def piece(self, r, tier): return self.E.add_piece(r, tier)
    def do(self, f): self.tasks.append(f)
    def head(self, n):
        h = self.val[n]; assert h >= 5*10**6*self.F, 'head too small'
        assert (h - self.res[n]) % DEL == 0, 'residue not as foretold'
        return h
    def free(self, lo, hi, mod, res, forms): return self.E.choose(int(lo), int(hi), mod, res, forms)

    # ---- Lemma 2: an even number of even branches at a head
    def evens(self, g, bs):
        assert len(bs) % 2 == 0 and all(self.even(b) for b in bs)
        for i in range(0, len(bs), 2): self.evenpair(g, bs[i], bs[i+1])

    def evenpair(self, g, A, B):
        E = self.E
        if self.star(B): A, B = B, A
        if self.star(A):
            self.stat['L2 star'] += 1
            i = self.piece(B, 1); ls = self.ch[A]
            def task():
                G = self.head(g)
                self.free(G//5, 2*G//5, DEL, 0, lambda y: [(B, y, 'L'), (A, G-y, 'F')])
                E.number(i); E.leafpairs(A, ls)
            return self.do(task)
        self.stat['L2 two big'] += 1
        depth, w = {A: 0}, None
        for n in self.sub(A):
            if n != A: depth[n] = depth[self.par[n]] + 1
            if not self.leaf(n) and (w is None or depth[n] > depth[w]): w = n
        m = self.par[w]; ws = next(c for c in self.ch[m] if c != w)
        assert self.star(w) and self.star(ws)
        self.cut(w); self.cut(ws)
        l, l1, *rest = self.ch[w]
        i, j = self.piece(A, 1), self.piece(B, 1)
        def late(m_, mv):
            G, y = self.val[g], self.val[A]
            E.choose(mv//8, mv//4, DEL, self.res[g], lambda x: [(w, x, 'F'), (ws, mv-x, 'F'), (B, G-y-x, 'L'), (l1, y+x, 'F')])
        E.tags[m] = dict(m=m, w=w, ws=ws, leaves=len(self.ch[w])+len(self.ch[ws]), res=self.res[g], late=late,
                         pairs={w: rest, ws: self.ch[ws]}, done=False)
        def task():
            G = self.head(g)
            if w in self.val:
                self.stat['L2 m among the cuts'] += 1; x = self.val[w]
                self.free(G//5, 2*G//5, DEL, 0, lambda y: [(A, y, 'L'), (B, G-y-x, 'L'), (l, G-y, 'F'), (l1, y+x, 'F')])
            else: self.free(G//5, 2*G//5, DEL, 0, lambda y: [(A, y, 'L'), (l, G-y, 'F')])
            E.number(i); E.number(j)
        self.do(task)

    # ---- contents; the rule: pairs of evens, then even+leg, then three legs
    def rule(self, bs):
        ev, lg, units = [], [], []
        for b in bs:
            k, core = self.content(b)
            if k == '': ev.append(b)
            elif k == '1': lg.append(b)
            else: units.append((k, [b]))
        while len(ev) >= 2: units.append(('EE', [ev.pop(), ev.pop()]))
        if ev and lg: units.append(('EL', [ev.pop(), lg.pop()]))
        while len(lg) >= 3: units.append(('LLL', [lg.pop(), lg.pop(), lg.pop()]))
        k = {(0, 0): '', (1, 0): '1', (0, 1): 'P', (0, 2): '2'}[len(ev), len(lg)]
        return units, k, ev + lg
    def content(self, b):
        if self.even(b): return '', []
        assert not self.deep(b)
        u, k, core = self.rule(self.ch[b])
        return k, core

    def closeall(self, g, bs):
        """close branches with content nothing at the head g"""
        units, k, core = self.rule(bs); assert k == ''
        for kind, mem in units: self.unit(g, kind, mem)

    def inner(self, n, used=()):
        """close what is left below the node n"""
        rest = [c for c in self.ch[n] if c not in used]
        if all(self.even(c) for c in rest): self.evens(n, rest)
        else: self.closeall(n, rest)

    def legof(self, a):
        assert len(self.ch[a]) % 2 and all(self.even(c) for c in self.ch[a])
        return self.ch[a][0]

    def unit(self, g, kind, mem):
        """Theorem Z, section 2, with even branches hung on"""
        self.stat['unit ' + kind] += 1
        M = 4*DEL; rs = self.res; r = self.res[g]
        if kind == 'EE':
            a, b = mem
            if self.even(a) and self.even(b): return self.evens(g, mem)
            rs[a], rs[b] = 0, r
            def t():
                h = self.head(g); self.free(h//5, 2*h//5, M, 0, lambda y: [(a, y, 'F'), (b, h-y, 'F')])
            self.do(t); self.inner(a); self.inner(b)
        elif kind == 'EL':
            l, a = mem; b = self.legof(a); rs[l], rs[a], rs[b] = r, 0, 0
            def t():
                h = self.head(g); self.free(h//5, 2*h//5, M, 0, lambda y: [(a, y, 'F'), (b, y//2, 'F'), (l, h-y, 'F')])
            self.do(t); self.inner(l); self.inner(a, [b]); self.inner(b)
        elif kind == 'LLL':
            a1, a2, a3 = mem; b1, b2, b3 = map(self.legof, mem)
            rs[a1] = rs[a2] = rs[b1] = 0; rs[a3] = rs[b2] = rs[b3] = r
            def t():
                h = self.head(g)
                x = self.free(3*h//20, h//5, M, 0, lambda x: [(a1, x, 'F'), (b2, h-x, 'F')])
                self.free(h//4, 3*h//10, M, 0, lambda y: [(a2, y, 'F'), (b3, h-y, 'F'), (a3, h-x-y, 'F'), (b1, x+y, 'F')])
            self.do(t)
            for a, b in zip((a1, a2, a3), (b1, b2, b3)): self.inner(a, [b]); self.inner(b)
        elif kind == 'P':
            x = mem[0]; a = self.content(x)[1][0]; b = self.legof(a); rs[x], rs[a], rs[b] = 0, r, r
            def t():
                h = self.head(g); self.free(h//8, h//4, M, 0, lambda y: [(x, y, 'F'), (a, h-y, 'F'), (b, h-2*y, 'F')])
            self.do(t); self.inner(x, [a]); self.inner(a, [b]); self.inner(b)
        else:
            x = mem[0]; a, c = self.content(x)[1]; b, d = self.legof(a), self.legof(c)
            rs[x] = rs[c] = rs[d] = 0; rs[a] = rs[b] = r
            def t():
                h = self.head(g); self.free(h//8, h//5, M, 0, lambda y: [(x, y, 'F'), (a, h-y, 'F'), (b, h-2*y, 'F'),
                                                                  (c, y//2, 'F'), (d, y//4, 'F')])
            self.do(t); self.inner(x, [a, c]); self.inner(a, [b]); self.inner(c, [d]); self.inner(b); self.inner(d)

    # ---- Lemma 3
    def absorberin(self, A):
        """the deepest odd node w of A with nothing odd below; its parent m, and u"""
        best, depth = None, {A: 0}
        for n in self.sub(A):
            if n != A: depth[n] = depth[self.par[n]] + 1
            if self.odd[n] and not self.oddbelow[n] and (best is None or depth[n] > depth[best]): best = n
        m = self.par[best]
        return self.par[m], m, best

    def own(self, A):
        if not self.plus: return self.absorberin(A)
        mine, *more = self.independent([A], 2); self.spare += more; return mine

    def independent(self, bs, d):
        """independent absorbers in the branches bs, w at distance >= d from the root of its branch; topmost m first"""
        ab, ms, us, depth, cand = [], set(), set(), {}, {}
        for b in bs:
            depth[b] = 0
            for n in self.sub(b):
                if n != b: depth[n] = depth[self.par[n]] + 1
                if self.odd[n] and not self.oddbelow[n] and depth[n] >= d: cand.setdefault(self.par[n], n)
        for m in sorted(cand, key=lambda m: -depth[m]):
            u = self.par[m]
            if m not in us and u not in ms: ab.append((u, m, cand[m])); ms.add(m); us.add(u)
        return sorted(ab, key=lambda t: depth[t[1]])

    plus = False
    def belowW(self, w, l, r):
        self.res[w] = self.res[l] = r
        self.inner(w, [l]); self.inner(l)

    def single(self, g, z, half, ab, lo, hi, tier):
        """z (and z/2 on `half`) single at the head g, paid by the absorber ab = (u, m, w) whose u has its number"""
        u, m, w = ab; l = self.ch[w][0]
        self.cut(m); self.cut(w)
        i = self.piece(m, tier)
        self.res[z] = 0
        if half: self.res[half] = 0
        def t():
            G, U = self.head(g), self.val[u]
            D = DEL**tier
            def forms(x):
                n = [(z, x, 'F'), (m, x+U, 'L'), (w, G-x, 'F'), (l, G-2*x-U, 'F')]
                return n + [(half, x//2, 'F')] if half else n
            assert 2*int(hi) + U < G
            self.free(lo, hi, D, -U % D, forms)
            self.E.number(i)
        self.do(t)
        self.belowW(w, l, self.res[g])
        self.stat['single paid'] += 1

    # ---- Lemma 4: a head with a deep branch
    def alone(self, g, A):
        if self.plus:
            mine, *more = self.independent([A], 2); self.spare += more
        else: mine = self.absorberin(A)
        u, m, w = mine; tA, tm = (3, 2) if self.plus else (2, 1); l = self.ch[w][0]; E = self.E
        self.cut(m); self.cut(w)
        if u != A:
            self.stat['alone, u below the root'] += 1
            i, j = self.piece(A, tA), self.piece(m, tm)
            def t():
                G = self.head(g)
                def forms(y):
                    n = [(A, y, 'L'), (w, G-y, 'F')]
                    wd = dict(u=u, y=y, G=G, m=m, l=l)
                    f, b = E.anc[u]            # u is the number of f halved b times
                    if f == A: return n + E.derived(wd, y, b)
                    if f in self.val: return n + E.derived(wd, self.val[f], b)
                    return n
                y = self.free(G//5, G//4, DEL**tA, 0, forms)
                E.number(i, None if m in self.val else dict(u=u, y=y, G=G, m=m, l=l))
                assert self.val[m] == y + self.val[u]
                E.number(j)
            self.do(t)
        else:
            more = [c for c in self.ch[m] if c != w]
            i = self.piece(A, tA)
            if more:
                self.stat['alone, u the root, m with more'] += 1
                e = more[0]; self.cut(e); j, k = self.piece(m, tm), self.piece(e, tm)
                def t():
                    G = self.head(g)
                    y = self.free(G//5, G//4, DEL**tA, 0, lambda y: [(A, y, 'L'), (w, G-y, 'F')])
                    self.free(13*y//10, 17*y//10, DEL**tm, 0, lambda x: [(m, x, 'L'), (e, x-y, 'L'), (l, G-y-x, 'F')])
                    E.number(i); E.number(j); E.number(k)
            else:
                self.stat['alone, u the root, m with w only'] += 1
                def t():
                    G = self.head(g)
                    self.free(G//5, G//4, DEL**tA, 0, lambda y: [(A, y, 'L'), (w, G-y, 'F'), (m, 2*y, 'X'), (l, G-3*y, 'F')])
                    E.number(i)
            self.do(t)
        self.belowW(w, l, self.res[g])

    def deephead(self, g, deep, bs):
        """all branches at g, one deep at least"""
        units, k, core = self.rule(bs)
        for kind, mem in units: self.unit(g, kind, mem)
        for A in deep[1:]: self.alone(g, A)
        A = deep[0]; E = self.E; r = self.res[g]
        self.stat['deep head, content ' + (k or 'nothing')] += 1
        if k == '': return self.alone(g, A)
        if k == '1':
            c = core[0]; i = self.piece(A, 2); self.res[c] = r
            if self.plus: self.spare += self.independent([A], 2)
            def t():
                G = self.head(g); self.free(G//5, 3*G//10, DEL2, 0, lambda y: [(A, y, 'L'), (c, G-y, 'F')]); E.number(i)
            self.do(t); self.inner(c)
        elif k == 'P':
            a = core[0]; b = self.legof(a); self.res[a] = r; ab = self.own(A)
            i = self.piece(A, 2)
            def t():
                G = self.head(g); self.free(G//5, 3*G//10, DEL2, 0, lambda y: [(A, y, 'L'), (a, G-y, 'F')]); E.number(i)
            self.do(t); self.single(a, b, None, ab, G_(g, self, 50), G_(g, self, 20), 2)
            self.inner(a, [b]); self.inner(b)
        else:
            a1, a2 = core; b1, b2 = map(self.legof, core); ab = self.own(A)
            self.res[a1], self.res[b1], self.res[a2] = r, r, 0
            i = self.piece(A, 2)
            def t():
                G = self.head(g)
                self.free(G//10, G//5, 2*DEL2, G % (2*DEL2), lambda x: [(A, (G-x)//2, 'L'), (a1, x, 'F'), (b1, (G+x)//2, 'F'), (a2, G-x, 'X')])
                E.number(i)
            self.do(t); self.single(a2, b2, None, ab, G_(g, self, 50), G_(g, self, 20), 2)
            self.inner(a1, [b1]); self.inner(b1); self.inner(a2, [b2]); self.inner(b2)

    # ---- Lemma 5: an open head leaves one single; returns (head, single, half)
    def openhead(self, g, k, core):
        self.stat['open head ' + k] += 1
        if k == '1': return g, core[0], None
        if k == 'P': return g, core[0], self.legof(core[0])
        a1, a2 = core; b1, b2 = map(self.legof, core); rs = self.res
        rs[a1] = rs[b1] = 0; rs[a2] = rs[g]
        def t():
            G = self.head(g); self.free(G//10, G//5, 4*DEL, 0, lambda x: [(a1, x, 'F'), (b1, x//2, 'F'), (a2, G-x, 'F')])
        self.do(t); self.inner(a1, [b1]); self.inner(b1); self.inner(a2, [b2])
        return a2, b2, None

    def paysingles(self, singles, others):
        """singles: list of (head, z, half). others: branches at p away from v, numbered here"""
        p, E, N, F = self.p, self.E, self.N, self.F
        depth = {p: 0}
        for n in self.order[1:]: depth[n] = depth[self.par[n]] + 1
        ab = (self.independent(others, 2) if singles or self.plus else []) + self.spare
        if len(ab) < len(singles): raise Few
        ab.sort(key=lambda t: depth[t[0]]); ab = ab[:len(singles)]
        for b in others:
            i = self.piece(b, 2)
            def t(b=b, i=i):
                self.free(10**6*F, 2*10**6*F, DEL2, 0, lambda q: [(b, q, 'L')]); E.number(i)
            self.do(t)
        for (g, z, half), a in zip(singles, ab):
            self.single(g, z, half, a, N//40, N//20, 2)
            if half: self.inner(z, [half]); self.inner(half)
            else: self.inner(z)

    def closehead(self, g, bs):
        """all branches at a head; returns a single if the head stays open"""
        deep = [b for b in bs if self.deep(b)]; rest = [b for b in bs if not self.deep(b)]
        if deep: return self.deephead(g, deep, rest)
        units, k, core = self.rule(rest)
        for kind, mem in units: self.unit(g, kind, mem)
        return self.openhead(g, k, core) if k else None

    def run(self):
        self.E.stage1(lambda n: self.pk[n])
        for t in self.tasks: t()

    # ---- first numbers, before Lemma 1 starts
    def first(self, new):
        assert len({f for n, f in new}) == len(new)
        for n, f in new:
            assert f > 0 and f not in self.E.frset
            self.E.put(n, f, 'F'); self.res[n] = f % DEL

    def frames(self, lo, hi, forms):
        q = lo + 1
        while True:
            new = forms(q); q += 1; fs = [f for n, f in new]
            if len(set(fs)) == len(fs) and min(fs) > 0 and not any(f in self.E.frset for f in fs): break
            assert q < hi
        self.first(new); return q-1

    # ---- Theorem 2
    def theorem2(self):
        p, v, N = self.p, self.v, self.N
        way = [v]
        while way[-1] != p: way.append(self.par[way[-1]])
        way.reverse(); L = len(way)-1; assert L >= 2
        low = way[2::2]; r = len(low); tops = [way[1]]
        for i, q in enumerate(low): 
            self.val[q] = -(i+1)
            nxt = way[2*i+3] if 2*i+3 <= L else None
            tops += [c for c in self.ch[q] if c != nxt] + ([nxt] if nxt is not None else [])
        t0 = len(tops)
        self.first([(q, N-r-t0+1+i) for i, q in enumerate(tops)])
        singles = []
        for q in tops:
            x = self.closehead(q, [c for c in self.ch[q] if c not in low])
            if x: singles.append(x)
        self.stat['open top nodes'] += len(singles)
        self.paysingles(singles, [b for b in self.ch[p] if b != way[1]])
        self.run()

    # ---- Theorem 1 (v has no leaf child)
    def theorem1(self):
        p, v, N, ch = self.p, self.v, self.N, self.ch
        others = [b for b in ch[p] if b != v]; bs = ch[v]
        deep = [b for b in bs if self.deep(b)]
        if deep:
            self.first([(v, N)]); self.stat['T1 v deep'] += 1
            self.closehead(v, bs); self.paysingles([], others); return self.run()
        units, k, core = self.rule(bs)
        closes = k == '' or (k in '12' and N % 2 == 0) or (k == 'P' and N % 4 == 0)
        if closes:
            self.first([(v, N)]); self.stat['T1 content ' + (k or 'nothing') + ' closes'] += 1
            for kind, mem in units: self.unit(v, kind, mem)
            if k == '1': self.first([(core[0], N//2)]); self.inner(core[0])
            if k == 'P':
                a = core[0]; b = self.legof(a); self.first([(a, N//2), (b, N//4)]); self.inner(a, [b]); self.inner(b)
            if k == '2':
                a, c = core; b, d = map(self.legof, core)
                y = N//10 + 2 - (N//10) % 2
                self.first([(a, y), (c, N-y), (b, y//2), (d, (N-y)//2)])
                self.inner(a, [b]); self.inner(c, [d]); self.inner(b); self.inner(d)
            self.paysingles([], others); return self.run()
        if any((self.odd[c] or self.oddbelow[c]) for b in others for a in ch[b] for c in ch[a]):
            self.first([(v, N)]); self.stat['T1 one absorber'] += 1
            for kind, mem in units: self.unit(v, kind, mem)
            self.paysingles([self.openhead(v, k, core)], others); return self.run()
        # kernel: the core and one more unit, or the three families
        cls = 'odd' if N % 2 else '2 mod 4'
        K = None
        leg = self.legof
        byk = {kind: mem for kind, mem in units}
        tail1 = lambda q, n: dict(zip(n, [q, self.content(q)[1][0], leg(self.content(q)[1][0])]))
        def tail2(q, n):
            a, d = self.content(q)[1]; return dict(zip(n, [q, a, leg(a), d, leg(d)]))
        def onq(q): return {kk: mem for kk, mem in self.rule(ch[q])[0]}
        def three(mem): return {f'a{i+1}': a for i, a in enumerate(mem)} | {f'b{i+1}': leg(a) for i, a in enumerate(mem)}
        typ = {q: self.content(q)[0] for q in others}
        pick = lambda kk: next((q for q in others if typ[q] == kk), None)
        inq = lambda kk: next((q for q in others if typ[q] == '' and not self.even(q) and kk in onq(q)), None)
        big = next((q for q in others if self.even(q) and not self.leaf(q)), None)
        if k == '1':
            c = core[0]; assert cls == 'odd'
            c = next((b for b in bs if self.content(b)[0] == '' and not self.even(b)), c)
            M = {'c': c}; u = onq(c) if not self.even(c) else {}
            if 'P' in byk: K = 'R3', M | tail1(byk['P'][0], 'tab')
            elif '2' in byk: K = 'R4', M | tail2(byk['2'][0], 'tabde')
            elif 'EL' in u: K = 'R5', M | dict(l=u['EL'][0], a=u['EL'][1], b=leg(u['EL'][1]))
            elif 'LLL' in u: K = 'R6', M | three(u['LLL'])
            elif pick('1'): q = pick('1'); K = 'R13', M | dict(e=q, f=leg(q))
            elif pick('P'): K = 'R14', M | tail1(pick('P'), 'efg')
            elif pick('2'): K = 'R15', M | tail2(pick('2'), 'efghi')
            elif inq('EL'): q = inq('EL'); u = onq(q)['EL']; K = 'R9', M | dict(u=q, l=u[0], a=u[1], b=leg(u[1]))
            elif inq('LLL'): q = inq('LLL'); K = 'R10', M | dict(u=q) | three(onq(q)['LLL'])
        elif k == 'P':
            c = core[0]; z = max(ch[c], key=lambda b: len(ch[b])); M = {'c': c, 'z': z}
            R = lambda a, b: f'R{a}' if cls == 'odd' else f'R{b}'
            if 'EE' in byk: K = R(16, 61), M | dict(zip('lk', byk['EE']))
            elif 'EL' in byk: l, a = byk['EL']; K = R(17, 62), M | dict(l=l, a=a, b=leg(a))
            elif 'LLL' in byk: K = R(18, 63), {'c1': c, 'z1': z} | {f'c{i+2}': a for i, a in enumerate(byk['LLL'])} | {f'z{i+2}': leg(a) for i, a in enumerate(byk['LLL'])}
            elif 'P' in byk: K = R(19, 64), M | tail1(byk['P'][0], 'tab')
            elif '2' in byk: K = R(20, 65), M | tail2(byk['2'][0], 'tabde')
            elif ch[z]: K = R(25, 70), M | dict(l=ch[z][0], k=ch[z][1])
            elif pick('1'): q = pick('1'); K = R(30, 75), M | dict(e=q, f=leg(q))
            elif pick('P'): K = R(31, 76), M | tail1(pick('P'), 'efg')
            elif pick('2'): K = R(32, 77), M | tail2(pick('2'), 'efghi')
            elif big: K = R(33, 78), M | dict(e=big, f=ch[big][0], h=ch[big][1])
            elif inq('EL'): q = inq('EL'); u = onq(q)['EL']; K = R(34, 79), M | dict(e=q, l=u[0], f=u[1], g=leg(u[1]))
            elif inq('LLL'): q = inq('LLL'); K = R(35, 80), M | dict(u=q) | three(onq(q)['LLL'])
            else: raise Exc
        else:
            c1, c2 = sorted(core, key=lambda c: (-len(ch[c]), -max(len(ch[b]) for b in ch[c])))
            if len(ch[c1]) == 1 and not ch[ch[c1][0]]: c1, c2 = c2, c1
            big1 = lambda c: max(ch[c], key=lambda b: len(ch[b]))
            z1, z2 = big1(c1), big1(c2); M = {'c1': c1, 'c2': c2, 'z1': z1, 'z2': z2}; M1 = {'c1': c1, 'c2': c2, 'z': z1, 'w': z2}
            if 'EE' in byk: K = 'R38', M | dict(zip('lk', byk['EE']))
            elif 'EL' in byk: l, a = byk['EL']; K = 'R39', M | dict(l=l, c3=a, z3=leg(a))
            elif 'LLL' in byk: K = 'R40', M | {f'c{i+3}': a for i, a in enumerate(byk['LLL'])} | {f'z{i+3}': leg(a) for i, a in enumerate(byk['LLL'])}
            elif 'P' in byk: K = 'R41', M | tail1(byk['P'][0], 'tab')
            elif '2' in byk: K = 'R42', M | tail2(byk['2'][0], 'tabde')
            elif len(ch[c1]) >= 3: a, b, *_ = [x for x in ch[c1] if x != z1]; K = 'R43', M1 | dict(k=a, l=b)
            elif ch[z1]: K = 'R48', M1 | dict(l=ch[z1][0], k=ch[z1][1])
            elif pick('1'): q = pick('1'); K = 'R53', M | dict(e=q, f=leg(q))
            elif pick('P'): K = 'R54', M | tail1(pick('P'), 'efg')
            elif pick('2'): K = 'R55', M | tail2(pick('2'), 'efghi')
            elif big: K = 'R56', M | dict(e=big, f=ch[big][0], h=ch[big][1])
            elif inq('EL'): q = inq('EL'); u = onq(q)['EL']; K = 'R57', M | dict(e=q, l=u[0], f=u[1], g=leg(u[1]))
            elif inq('LLL'): q = inq('LLL'); K = 'R58', M | dict(u=q) | three(onq(q)['LLL'])
        if K: return self.row(*K, others)
        if k == '1': return self.onlyv(others)
        # two bare legs, N odd
        self.stat['T1 two bare legs'] += 1
        M_ = N-2; (d1,), (d2,) = ch[core[0]], ch[core[1]]
        self.val[core[0]] = -1
        self.first([(v, M_+1), (d1, M_-1), (core[1], M_), (d2, 1)])
        self.paysingles([], others); self.run()

    def row(self, name, M, others):
        v, N = self.v, self.N; R = ROWS[name]; self.stat[name] += 1
        assert R['cls'].startswith('odd' if N % 2 else '2 mod 4')
        assert set(M) == set(R['order']), (name, M)
        full = M | {'v': v, 'p': self.p}
        for n in R['order']: assert self.par[M[n]] == full[R['par'][n]], (name, n)
        pt = {'N': N, 'y': 0, 'x': 0, 'q': 0}
        for i, a in enumerate('yxq'):
            if R['wit'][a]:
                b, m = next(((b, m) for c, b, m in R['cong'] if c == a), ('0', 1))
                base = int(R['wit'][a]*N) + 1000*i
                pt[a] = base + (rowfile.residue(b, N) - base) % m
        num = {n: rowfile.at(f, pt) for n, f in R['num'].items()}
        assert all(x.denominator == 1 for x in num.values())
        self.first([(v, N)] + [(M[n], int(num[n])) for n in R['order']])
        used = set(M.values())
        for n in [v] + [M[x] for x in R['order']]: self.inner(n, used)
        self.paysingles([], [b for b in others if b not in used]); self.run()

    def onlyv(self, others):
        """N odd, v the only odd node, not two stars"""
        v, N, ch = self.v, self.N, self.ch; M = N-2
        cs = sorted(ch[v], key=lambda b: -len(ch[b]))
        big = [b for b in others if ch[b]]
        self.first([(v, M+1)])
        used = set()
        if len(cs) >= 3 or big:
            self.stat['T1 only v odd, case 1'] += 1
            c = cs[0]; self.val[c] = -1; used.add(c); k = len(ch[c]); t = k//2; assert k and k % 2 == 0
            if len(cs) >= 3: e, e1 = cs[1], cs[2]; used |= {e, e1}
            else: e, e1 = big[0], None
            y = 3*M//5; self.first([(e, y)] + ([(e1, M+1-y)] if e1 is not None else []))
            g1, g2 = ch[e][:2]
            self.frames(M//10, 3*M//20, lambda x: [(ch[c][i], x+i) for i in range(t)] + [(ch[c][t+i], y-x-t+i) for i in range(t)]
                        + [(g1, x+t), (g2, y-x)])
            self.inner(v, used)
            if e1 is not None: self.inner(e1)
            self.inner(e, [g1, g2]); self.inner(g1); self.inner(g2)
            for n in ch[c]: self.inner(n)
            others = [b for b in others if b != e]
        else:
            self.stat['T1 only v odd, case 2'] += 1
            c, = cs; self.val[c] = -1
            if all(self.leaf(g) for g in ch[c]): raise Exc
            g = next(g for g in ch[c] if ch[g]); k = len(ch[c]); t = k//2
            f, f1 = sorted(ch[g], key=lambda b: -len(ch[b]))[:2]
            sib = [x for x in ch[c] if x != g]; G = M//3
            self.first([(g, G), (f, G+t), (f1, t)] + list(zip(sib, [G+i for i in range(-t, t) if i])))
            h = G+t; a, b = ch[f], ch[f1]
            for i in range(0, len(b), 2):
                self.frames(M//10, 3*M//20, lambda z: [(b[i], z), (b[i+1], h-z+t), (a[i], z-t), (a[i+1], h-z)])
                for n in (b[i], b[i+1], a[i], a[i+1]): self.inner(n)
            self.inner(f, a[:len(b)]); self.inner(g, [f, f1])
            for n in sib: self.inner(n)
        self.paysingles([], others); self.run()


def test(par, p, v, val, N):
    """the labelling from its edges: rest numbered, the pile at p takes the free numbers"""
    nodes = set(par) | {p}; assert set(val) == nodes - {p}
    num = dict(val); num[p] = 0
    lo, hi = min(num.values()), max(num.values())
    if hi - lo != N: hi = lo + N
    assert num[v] in (lo, hi) and max(num.values()) <= hi
    vals = set(num.values()); assert len(vals) == len(num)
    lens = [abs(num[n]-num[par[n]]) for n in par]
    assert len(set(lens)) == len(lens) and min(lens) > 0 and max(lens) <= N
    # free numbers are lo..hi without vals; each is its own length (all free numbers must be positive)
    assert all(x in vals for x in range(lo, 0))
    for l in lens: assert l > hi or l in vals, 'a length is also the number of a pile leaf'
    # as many edges as lengths, so every length 1..N occurs once


def solve(ch, p, v, N, s, start=None, plus=False):
    """ch without the pile leaves. Returns (numbers, statistics, N used)"""
    par = {c: n for n in ch for c in ch[n]}
    if par[v] != p:
        B = Build(ch, p, v, N, s, start); B.plus = plus; B.theorem2(); val = B.val
    else:
        lv = [c for c in ch[v] if not ch[c]]
        ch0 = {n: [c for c in ch[n] if n != v or ch[c]] for n in ch if n not in set(lv)}
        N0 = N - len(lv)
        others = [b for b in ch0[p] if b != v]
        two = len(ch0[v]) == 1 and not others and ch0[ch0[v][0]] and all(not ch0[x] for x in ch0[ch0[v][0]])
        if two and lv:                     # two stars with leaves at the middle
            M = N0+1; c, = ch0[v]; a = ch0[c]; y = 2*(M//6); val = {v: M, c: y, lv[0]: M-y}
            for i in range(0, len(a)-1, 2): val[a[i]] = 1+i//2; val[a[i+1]] = y-1-i//2
            if len(a) % 2: val[a[-1]] = y//2
            for i, l in enumerate(lv[1:]): val[l] = -1-i
            test(par, p, v, {n: x for n, x in val.items()} if len(lv) == 1 else val, N) if len(lv) == 1 else peeled(par, p, v, val, M, lv[1:], N)
            return val, Counter({'T1 two stars, leaf at v': 1})
        B = Build(ch0, p, v, N0, len(ch0), start); B.theorem1(); val = B.val
        if lv: peeled(par, p, v, val, N0, lv, N); return val, B.stat
    test(par, p, v, val, N)
    return val, B.stat + Counter(choices=B.E.choices, nodes=s, paths=len(B.E.paths), small=B.E.choices and 0)


def peeled(par, p, v, val, M, lv, N):
    """put the leaves of v back below the smallest number: v is on the largest"""
    inner = {n: q for n, q in par.items() if n not in lv}
    num = {n: x for n, x in val.items() if n not in lv}
    test(inner, p, v, num, M)
    lo = min(list(num.values()) + [0]); assert num[v] == lo + M
    for i, l in enumerate(lv): val[l] = lo-1-i; assert num[v]-val[l] == M+1+i
    assert M + len(lv) == N


class G_:
    """a share of a head, known only when the task runs"""
    def __init__(self, g, B, k): self.g, self.B, self.k = g, B, k
    def __int__(self): return self.B.val[self.g]//self.k
