"""Theorem 2+ of theoremOP_B.md (with Lemmas 2 to 5, the rule and the start of section 7), written from the page with the
repairs of theoremOP_fresh.md. A plan is made first (pieces, tags, remainders, which absorber goes where); every step then
waits until the numbers it needs are there. If no step can move, there is a circle in the order: the program stops."""
import random
from engine import Eng, Tight
class Few(Exception): pass
class Build:
    def __init__(B, ch, p, way, N, DE, F, rng, rand, tight, R0=False):
        B.ch, B.p, B.way, B.N, B.rng = ch, p, way, N, rng
        B.E = Eng(DE, F, len(ch), rng, rand, tight); B.v = B.E.val; B.st = B.E.st; B.D = 2**DE
        B.steps, B.open, B.spare, B.res, B.cut, B.parent = [], [], [], {}, set(), {}
        for n in ch:
            for c in ch[n]: B.parent[c] = n
        order = [p]
        for n in order: order += ch[n]
        B.even, B.has, B.dodd = {}, {}, {}
        for n in reversed(order):
            B.even[n] = len(ch[n]) % 2 == 0 and all(B.even[c] for c in ch[n])
            B.has[n] = not B.even[n]            # an odd node in the branch, n included
            B.dodd[n] = max([0 if len(ch[n]) % 2 else -1]+[1+B.dodd[c] for c in ch[n] if B.dodd[c] >= 0])
        B.order = order
    # ---------------------------------------- small helpers
    def leg(B, n): return len(B.ch[n]) % 2 == 1 and all(B.even[c] for c in B.ch[n])
    def content(B, n): return B.rule(B.ch[n])[0]
    def rule(B, kids):
        ev, lg, un = [], [], []
        for b in kids:
            k = B.content(b)
            if k == '0': ev.append(b)
            elif k == '1': assert B.leg(b); lg.append(b)
            else: un.append((k, b))
        ev.sort(key=lambda b: B.even[b]); ev.reverse()
        while len(ev) > 1: un.append(('ee', ev.pop(), ev.pop()))
        if ev and lg: un.append(('el', ev.pop(), lg.pop()))
        while len(lg) > 2: un.append(('3', lg.pop(), lg.pop(), lg.pop()))
        return ('1' if ev else '0P2'[len(lg)]), ev+lg, un
    def step(B, needs, f): B.steps.append((needs, f))
    def piece(B, r, tier):
        gone = set()
        def kids(n): return [c for c in B.ch[n] if c not in B.cut and c not in B.tagged]
        B.E.pieces.append(dict(root=r, tier=tier, kids=kids))
    def head(B, n, res, kids=None):
        """n is a head: close its kids; gives back what the rule leaves (kind, core)"""
        B.res[n] = res % B.D
        kind, core, un = B.rule(B.ch[n] if kids is None else kids)
        for u in un: B.unit(n, *u)
        return kind, core
    def closed(B, n, res, kids=None):
        kind, core = B.head(n, res, kids); assert kind == '0', 'something left over'
    def frames(B, h, lo, hi, mod, f):
        """step: one number y at the head h in (lo, hi) shares of it, frame numbers f(G, y)"""
        def go():
            G = B.v[h]; assert G >= 5*10**6*B.E.F, 'head too small'
            B.E.choose(int(G*lo[0]//lo[1]), int(G*hi[0]//hi[1]), mod, 0, lambda y: f(G, y))
        B.step([h], go)
    def unit(B, h, kind, *b):
        r = B.res[h]; ch = B.ch; q = 4*B.D
        one = lambda n: B.pick(ch[n])            # an even kid of a leg
        if kind == 'ee':
            if B.even[b[0]] and B.even[b[1]]: return B.lemma2(h, *b)
            l, k = b; B.frames(h, (1, 5), (2, 5), q, lambda G, y: [(l, y, 'F'), (k, G-y, 'F')]); B.closed(l, 0); B.closed(k, r)
        if kind == 'el':
            l, a = b; c, rest = one(a); B.frames(h, (1, 5), (2, 5), q, lambda G, y: [(a, y, 'F'), (c, y//2, 'F'), (l, G-y, 'F')])
            B.closed(a, 0, rest); B.closed(c, 0); B.closed(l, r)
        if kind == '3':
            a1, a2, a3 = b; (b1, r1), (b2, r2), (b3, r3) = map(one, b)
            def go():
                G = B.v[h]; assert G >= 5*10**6*B.E.F
                x = G//4+B.rng.randrange(G//40); x += -x % q
                B.E.choose(3*G//20, G//5, q, 0, lambda y: [(a1, y, 'F'), (a2, x, 'F'), (a3, G-x-y, 'F'), (b1, x+y, 'F'), (b2, G-y, 'F'), (b3, G-x, 'F')])
            B.step([h], go)
            for n, e, k in ((a1, 0, r1), (a2, 0, r2), (a3, r, r3)): B.closed(n, e, k)
            B.closed(b1, 0); B.closed(b2, r); B.closed(b3, r)
        if kind == 'P':
            x, = b; k, core = B.head(x, 0); a, = core; c, rest = one(a)
            B.frames(h, (1, 8), (1, 4), q, lambda G, y: [(x, y, 'F'), (a, G-y, 'F'), (c, G-2*y, 'F')]); B.closed(a, r, rest); B.closed(c, r)
        if kind == '2':
            x, = b; k, core = B.head(x, 0); a, c = core; (d, r1), (e, r2) = one(a), one(c)
            B.frames(h, (1, 8), (1, 5), q, lambda G, y: [(x, y, 'F'), (a, G-y, 'F'), (d, G-2*y, 'F'), (c, y//2, 'F'), (e, y//4, 'F')])
            B.closed(a, r, r1); B.closed(d, r); B.closed(c, 0, r2); B.closed(e, 0)
    def pick(B, kids):
        k = list(kids); B.rng.shuffle(k); return k[0], k[1:]
    def simple(B, n): return all(not B.ch[c] for c in B.ch[n])
    def lemma2(B, g, a, b):
        E, v, ch = B.E, B.v, B.ch
        if not B.simple(a) and B.simple(b): a, b = b, a
        B.st['Lemma 2'] += 1
        if B.simple(a):
            B.piece(b, 1)
            def go():
                G = v[g]; assert G >= 5*10**6*E.F, 'head too small'
                E.choose(G//5, 2*G//5, B.D, 0, lambda y: [(b, y, 'L'), (a, G-y, 'F')]); E.number(b); E.leaves(a, ch[a])
            B.step([g], go); return
        lev = [a]; w = None
        for n in lev:
            if ch[n]: w = n
            lev += ch[n]
        m = B.parent[w]; s = B.rng.choice([c for c in ch[m] if c != w]); assert B.simple(s) and B.simple(w)
        lw = list(ch[w]); B.rng.shuffle(lw); l, l1 = lw[:2]
        B.tagged |= {w, s, *ch[w], *ch[s]}
        B.piece(a, 1); B.piece(b, 1)
        def go():
            G = v[g]; assert G >= 5*10**6*E.F, 'head too small'
            four = lambda y, W: [(b, G-y-W, 'L'), (l, G-y, 'F'), (l1, y+W, 'F')]
            if w in v: E.choose(G//5, 2*G//5, B.D, 0, lambda y: [(a, y, 'L')]+four(y, v[w]))
            else: E.choose(G//5, 2*G//5, B.D, 0, lambda y: [(a, y, 'L'), (l, G-y, 'F')])
            E.number(a); assert b in v; E.number(b)
        def late(M):
            G, y = v[g], v[a]
            E.choose(M//8, M//4, B.D, B.res[g], lambda W: [(w, W, 'F'), (s, M-W, 'F'), (b, G-y-W, 'L'), (l1, y+W, 'F')])
        E.tags[m] = dict(w=w, res=B.res[g], late=late, size=2+len(ch[w])+len(ch[s]), leaves=[(w, lw[2:]), (s, ch[s])]); E.tags[m]['w*'] = s
        B.step([g], go)
    # ---------------------------------------- absorbers
    def absorbers(B, root, top):
        """a largest independent set in the branch at root; m -> w"""
        sub = [root]
        for n in sub: sub += B.ch[n]
        got = {}
        for m in reversed(sub):
            if m == root: continue
            ws = [w for w in B.ch[m] if len(B.ch[w]) % 2 and not any(B.has[c] for c in B.ch[w])]
            if ws and not any(c in got for c in B.ch[m]): got[m] = B.rng.choice(ws)
        return got
    def above(B, m, root):
        while m != root: m = B.parent[m]; yield m
    def absorb(B, z, g, G_needs, res, m, w, zforms=None, lo=None, hi=None):
        """Lemma 3: single z at the head g, absorber (u, m, w)"""
        u = B.parent[m]; E, v, D = B.E, B.v, B.D
        l, rest = B.pick(B.ch[w]); B.cut |= {m, w}; B.piece(m, 2)
        def go():
            G, U = v[g], v[u]; assert U % (4*D) == 0, 'u not round'
            a, b = (B.N//40, B.N//20) if lo is None else (B.top0//lo, B.top0//hi)
            assert 100*(2*b+U) < 57*B.N, 'size'
            def forms(x): return [(z, x, 'F')]+(zforms(x) if zforms else [])+[(m, x+U, 'L'), (w, G-x, 'F'), (l, G-2*x-U, 'F')]
            E.choose(a, b, D*D, -U, forms); assert v[l] >= B.N//10; E.number(m)
        B.step([g, u]+G_needs, go)
        B.closed(w, res, rest); B.closed(l, res)
    def deep(B, g, A, mode, core):
        E, v, D, N = B.E, B.v, B.D, B.N; r = B.res[g]; B.st['deep, '+mode] += 1
        got = B.absorbers(A, None); assert got
        for m in [m for m in got if B.rng.random() < B.drop]:        # R4: a smaller set is allowed too
            if len(got) > 1: del got[m]
        if mode == '1':
            c, = core; B.piece(A, 2); B.spare += [(m, w) for m, w in got.items()]; B.cut |= set(got) | set(got.values())
            def go(): E.choose(N//5, 3*N//10-N//100, D*D, 0, lambda y: [(A, y, 'L'), (c, v[g]-y, 'F')]); E.number(A)
            B.step([g], go); B.closed(c, r); return
        tops = [m for m in got if not any(a in got for a in B.above(m, A))]
        m = B.rng.choice(tops); w = got.pop(m); u = B.parent[m]; assert u not in got
        B.st['deep with spares'] += bool(got); B.st['chosen m below the topmost one'] += any(m in B.above(x, A) for x in got)
        B.spare += list(got.items()); B.cut |= set(got) | set(got.values())
        if mode == 'P':
            a, = core; b, rest = B.pick(B.ch[a]); B.piece(A, 2)
            def go(): G = v[g]; E.choose(G//5, 3*G//10, D*D, 0, lambda y: [(A, y, 'L'), (a, G-y, 'F')]); E.number(A)
            B.step([g], go); B.closed(a, r, rest); B.absorb(b, a, [], r, m, w, None, 50, 20); B.closed(b, 0); return
        if mode == '2':
            a1, a2 = core; (b1, r1), (b2, r2) = B.pick(B.ch[a1]), B.pick(B.ch[a2]); B.piece(A, 2)
            def go():
                G = v[g]
                E.choose(G//10, G//5, 2*D**3, G, lambda x: [(a1, x, 'F'), (A, (G-x)//2, 'L'), (b1, (G+x)//2, 'F'), (a2, G-x, 'X')]); E.number(A)
            B.step([g], go); B.closed(a1, r, r1); B.closed(b1, r); B.closed(a2, 0, r2)
            B.absorb(b2, a2, [], 0, m, w, None, 50, 20); B.closed(b2, 0); return
        # alone, tier 3
        B.cut |= {m, w}; l, rest = B.pick(B.ch[w]); B.piece(A, 3)
        others = [c for c in B.ch[m] if c != w]
        if u != A:
            B.piece(m, 2); W = dict(root=A, u=u, m=m, l=l)
            def go():
                G = W['G'] = v[g]; W['src'] = E.source(u)
                B.st['watched node: '+('the root halved' if W['src'][0] == A else 'early' if W['src'][0] in v else 'free')] += 1
                E.choose(G//5, G//4, D**3, 0, lambda y: [(A, y, 'L'), (w, G-y, 'F')]+E.root_forms(W, y)); E.number(A, W)
                assert v[m] == v[A]+v[u] and v[l] == G-2*v[A]-v[u]; E.number(m)
            B.step([g], go)
        elif others:
            e = B.rng.choice(others); assert e not in got; B.cut.add(e); B.piece(m, 2); B.piece(e, 2); B.st['m has another kid'] += 1
            def go():
                G = v[g]; E.choose(G//5, G//4, D**3, 0, lambda y: [(A, y, 'L'), (w, G-y, 'F')]); y = v[A]
                E.choose(13*y//10, 17*y//10, D*D, 0, lambda x: [(m, x, 'L'), (e, x-y, 'L'), (l, G-y-x, 'F')]); E.number(A); E.number(m); E.number(e)
            B.step([g], go)
        else:
            B.st['m = 2y'] += 1
            def go(): G = v[g]; E.choose(G//5, G//4, D**3, 0, lambda y: [(A, y, 'L'), (m, 2*y, 'X'), (w, G-y, 'F'), (l, G-3*y, 'F')]); E.number(A)
            B.step([g], go)
        B.closed(w, r, rest); B.closed(l, r)
    # ---------------------------------------- the theorem
    def run(B, drop=0.0):
        ch, way, N, v, E = B.ch, B.way, B.N, B.v, B.E; B.tagged = set(); B.drop = drop; B.top0 = N; p = B.p
        r = (len(way)-1)//2; low = {way[2*i]: -i for i in range(1, r+1)}; tops = [way[1]]
        for i in range(1, r+1):
            last = [way[2*i+1]] if 2*i+1 < len(way) else []
            tops += [c for c in ch[way[2*i]] if c not in last]+last
        t0 = len(tops); B.M = N-r-t0
        first = {n: B.M+1+i for i, n in enumerate(tops)}; first.update(low)
        for n in tops: v[n] = first[n]; E.Fval.add(v[n]); E.Fodd.add(E.odd(v[n]))
        for n in low: v[n] = low[n]
        v[p] = 0; singles = []
        for g in tops:
            kids = [c for c in ch[g] if c not in way]
            dp = [c for c in kids if B.dodd[c] >= 2]; B.rng.shuffle(dp)
            kind, core = B.head(g, v[g], [c for c in kids if c not in dp])
            if dp:
                B.deep(g, dp[0], kind if kind != '0' else 'alone', core)
                for A in dp[1:]: B.deep(g, A, 'alone', [])
            elif kind != '0': singles.append((g, kind, core))
        for c in ch[p]:
            if c == way[1]: continue
            got = B.absorbers(c, None); B.spare += list(got.items()); B.cut |= set(got)|set(got.values())
        if len(B.spare) < len(singles): raise Few
        B.rng.shuffle(B.spare)
        B.st['spares from top nodes used'] += sum(B.topof(m) != p for m, w in B.spare[:len(singles)])
        for m, w in B.spare[len(singles):]: B.cut -= {m, w}; B.st['surplus absorbers left in'] += 1      # R4
        for (g, kind, core), (m, w) in zip(singles, B.spare):
            R = B.res[g]; B.st['open, '+kind] += 1
            if kind == '1': z, = core; B.absorb(z, g, [], R, m, w); B.closed(z, 0) if not B.even[z] or ch[z] else None; B.res[z] = 0
            if kind == 'P':
                a, = core; b, rest = B.pick(ch[a]); B.absorb(a, g, [], R, m, w, lambda x, b=b: [(b, x//2, 'F')]); B.closed(a, 0, rest); B.closed(b, 0)
            if kind == '2':
                a1, a2 = core; (b1, r1), (b2, r2) = B.pick(ch[a1]), B.pick(ch[a2])
                B.frames(g, (1, 10), (1, 5), 4*B.D, lambda G, x, a1=a1, b1=b1, a2=a2: [(a1, x, 'F'), (b1, x//2, 'F'), (a2, G-x, 'F')])
                B.closed(a1, 0, r1); B.closed(b1, 0); B.closed(a2, R, r2); B.absorb(b2, a2, [], R, m, w); B.closed(b2, 0)
        for c in ch[p]:
            if c == way[1]: continue
            B.piece(c, 2)
            def go(c=c): E.choose(10**6*E.F, 2*10**6*E.F, B.D**2, 0, lambda y: [(c, y, 'L')]); E.number(c)
            B.step([], go)
        E.plan(); st = B.steps
        while st:
            i = next((i for i in B.rng.sample(range(len(st)), len(st)) if all(n in v for n in st[i][0])), None) if len(st) < 60 else next((i for i in range(len(st)) if all(n in v for n in st[i][0])), None)
            assert i is not None, 'a circle in the order'
            st.pop(i)[1]()
        B.test(tops, low); return B.st
    def topof(B, n):
        while B.parent[n] not in B.topset: n = B.parent[n]
        return B.parent[n]
    def test(B, tops, low):
        """from the edges alone"""
        v, N, ch = B.v, B.N, B.ch; assert set(v) == set(ch)
        rest = [n for n in ch if n != B.p and n not in low and n not in set(tops)]; num = {v[n] for n in rest}
        ed = {c: abs(v[c]-v[n]) for n in ch for c in ch[n]}
        assert len(num) == len(rest) and all(0 < x <= B.M for x in num)
        assert sorted(ed[n] for n in rest) == sorted(num), 'not self-paid'
        assert sorted(ed[n] for n in list(tops)+list(low)) == list(range(B.M+1, N+1)), 'top block'
        assert v[B.way[-1]] in (min(v.values()), N-len(low)) and min(v.values()) == -len(low)
