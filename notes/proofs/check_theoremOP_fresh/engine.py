"""Lemma 1 of theoremOP_B.md, played as a game, written from sections 2.1 to 2.7 with repairs R1 and R2 of theoremOP_fresh.md.
Parameters: DE (Delta = 2^DE) and F. With DE = 46, F = 2^226 s this is the page; smaller values make the room TIGHT on
purpose. A tag whose m is early, but not in a forest below a cut, is served in stage 2 (allowed: its m is large). Every free number is the first admissible one of its range (or the first after a random place). No second tries."""
from fractions import Fraction
from collections import Counter
class Tight(Exception): pass
class Eng:
    def __init__(E, DE, F, s, rng, rand=False, tight=False):
        E.DE, E.D, E.F, E.s, E.rng, E.rand, E.tight = DE, 2**DE, F, s, rng, rand, tight
        E.val = {}; E.Lodd = set(); E.Fodd = set(); E.Fval = set(); E.pieces = []; E.tags = {}; E.st = Counter()
        E.used1 = E.used2 = 0.0; E.early = set(); E.piece_of = {}
        E.w = None; E.ntag = 0
    @staticmethod
    def odd(x): return x // (x & -x)
    def good(E, new, early=False):
        seenL, seen = set(), set()
        for n, x, t in new:                     # t: L free, F frame, X frame that is twice a root, W watched m (a later root)
            if x <= 0: return False
            o = E.odd(x)
            if t in 'LW':
                if o in E.Lodd or (o in E.Fodd and not early): return False
            elif t == 'F':
                if o in E.Lodd or x in E.Fval: return False
            elif x in E.Fval: return False
        for i, (n, x, t) in enumerate(new):
            for m, y, u in new[:i]:
                if x == y: return False
                if 'X' in t+u: continue
                if (t in 'LW' or u in 'LW') and E.odd(x) == E.odd(y): return False
        return True
    def put(E, new):
        for n, x, t in new:
            assert n not in E.val, n
            E.val[n] = x
            if t in 'LW': E.Lodd.add(E.odd(x))
            else: E.Fodd.add(E.odd(x)); E.Fval.add(x)
    def choose(E, lo, hi, mod, res, forms, sig=None):
        bound = 1000*sig+1 if sig else 2**16*E.s
        q = lo+1
        if E.rand: q += E.rng.randrange(max(1, (hi-lo)//2))
        q += (res-q) % mod; n = 0
        if not E.tight: assert (hi-lo)//mod-1 > bound, 'room smaller than section 2.7 says'
        while True:
            if q >= hi: raise Tight
            new = forms(q)
            if E.good(new, sig is not None): break
            q += mod; n += 1
        assert n <= bound, 'more values lost than section 2.7 says'
        if sig: E.used1 = max(E.used1, n/float(sig))
        else: E.used2 = max(E.used2, n/E.s)
        E.st['choices'] += 1; E.st['values passed over'] += n
        E.put(new); return q
    # ------------------------------------------------ plan
    def plan(E):
        """after all pieces (root, tier, kids dict) and tags are declared; before any root has a number"""
        K = E.K = {}; E.par = {}
        for i, P in enumerate(E.pieces):
            order = [P['root']]
            for n in order:
                K[n] = list(P['kids'](n)); E.rng.shuffle(K[n]); E.piece_of[n] = i
                for c in K[n]: E.par[c] = n; order.append(c)
            P['order'] = order; P['paths'] = []
        ht = {}
        for P in E.pieces:
            for n in reversed(P['order']): ht[n] = 1+max([ht[c] for c in K[n]], default=0)
        top = lambda n: max(K[n], key=lambda c: ht[c])
        E.marked = {P['root'] for P in E.pieces}
        E.stem = []; E.paths = []; tall = [P for P in E.pieces if ht[P['root']] >= 24]
        if tall:
            P = E.rng.choice(tall); P['stem'] = True; n = P['root']
            for _ in range(9): n = top(n); E.stem.append(n)
            E.marked |= set(E.stem)
            def take(a, c):
                q = [c]
                while len(q) < 14: q.append(top(q[-1]))
                E.marked.update(q); E.paths.append((a, q)); return q
            todo = [P['root'] for P in E.pieces]+E.stem+take(E.stem[-1], top(E.stem[-1]))
            while todo:
                n = todo.pop(E.rng.randrange(len(todo)))
                for c in K[n]:
                    if c not in E.marked and ht[c] >= 14: todo += take(n, c)
            while len(E.paths) % 3 != 1: E.marked -= set(E.paths.pop()[1])
        k = E.stem[0] if E.stem else None
        E.pairs, E.half = {}, {}; dep = {}
        for P in E.pieces:
            for n in P['order']:
                dep[n] = 0 if n in E.marked else dep[E.par[n]]+1
                if dep[n] > (41 if E.DE == 46 else E.DE-5): raise Tight
                off = [c for c in K[n] if c not in E.marked or c == k]
                E.pairs[n] = list(zip(off[::2], off[1::2])); E.half[n] = off[-1] if len(off) % 2 else None
        E.maxdep = max(dep.values(), default=0)
        if E.paths: E.cuts()
    def weight(E, q):
        w, todo = 0, list(q)
        for n in todo:
            w += 1+(E.tags[n]['size'] if n in E.tags else 0); todo += [c for c in E.K[n] if c not in E.marked]
        return w
    def cuts(E):
        F, D3 = E.F, E.D**3; l = len(E.paths)
        by = sorted((E.weight(q), i) for i, (a, q) in enumerate(E.paths))
        E.no = {i: r+1 for r, (w, i) in enumerate(by)}
        q = {r+1: E.paths[i][1] for r, (w, i) in enumerate(by)}
        for i, (a, p) in enumerate(E.paths): E.pieces[E.piece_of[a]]['paths'].append(i)
        H1 = 10**4*F//(2*D3)*(2*D3); E.H = {1: H1}; st = E.stem; E.X = {}; debt = {1: st[7]}
        E.put([(q[1][7], H1, 'L')])
        E.X[1] = E.choose(2*F, 3*F, 2*D3, 0, lambda x: [(st[7], x, 'L'), (st[6], H1+2*x, 'L'), (st[8], H1+x, 'L')], 14)
        E.S = H1+2*E.X[1]; tot = 0
        for i in range(1, (l-1)//3+1):
            sig = Fraction(i*E.s, l); tot += by[i-1][0]; assert 14*i <= tot <= sig
            h = E.H[i]
            for c in range(3):
                j = 3*i-1+c; a, b = q[i][8+2*c], q[i][9+2*c]
                x = E.choose(2*i*F//l, 3*i*F//l, 2*D3, 0, lambda x: [(a, x, 'L'), (b, h-x, 'L'), (q[j][7], h-2*x, 'L')], sig)
                E.X[j] = x; E.H[j] = h-2*x; debt[j] = a; h -= x; assert E.H[j] >= 9980*F
                E.forest(a, sig)
        E.early = set(E.val)-{n for n in E.val if n not in E.par and n not in E.marked}
        E.st['paths'] = l; free = list(range(1, l+1)); E.rng.shuffle(free); E.debt = {}
        for i in list(range(1, l))+[0]:
            bad = [d for d in free[-2:] if debt[d] != E.paths[i][0]]; d = bad[-1]; free.remove(d); E.debt[i] = E.X[d]
    # ------------------------------------------------ parts of a piece
    def kids_of(E, n, sig=None):
        h = E.val[n]; P = E.pieces[E.piece_of[n]]
        for a, b in E.pairs[n]:
            if a in E.val: continue
            d = E.depth(n); up = n
            while up not in E.marked: up = E.par[up]
            base = E.D**3//4 if sig else E.D**P['tier']//(1 if up == P['root'] else 4)    # R2: D/2 at the kids of a root
            mod = max(1, base >> (d+1))
            assert h % mod == 0
            E.choose(h//3, h//2, mod, 0, E.watching(lambda y: [(a, y, 'L'), (b, h-y, 'L')]), sig)
        c = E.half[n]
        if c is not None and c not in E.val: assert h % 2 == 0; E.val[c] = h//2
    def depth(E, n):
        d = 0
        while n not in E.marked: n = E.par[n]; d += 1
        return d
    def forest(E, top, sig=None):
        todo = [top]
        for n in todo:
            if n in E.tags: E.serve(n, sig)
            E.kids_of(n, sig); todo += [c for c in E.K[n] if c not in E.marked]
    def serve(E, m, sig=None):
        t = E.tags[m]
        if t.get('done'): return
        t['done'] = True; v = E.val[m]
        if sig: E.st['tag early'] += 1; E.choose(v//8, v//4, E.D, t['res'], lambda w: [(t['w'], w, 'F'), (t['w*'], v-w, 'F')], sig)
        else:
            E.st['tag late, m in stage 1' if m in E.early else 'tag late'] += 1; t['late'](v)
        for n, ls in t['leaves']: E.leaves(n, ls, sig)
    def leaves(E, n, ls, sig=None):
        h = E.val[n]; assert len(ls) % 2 == 0
        for a, b in zip(ls[::2], ls[1::2]): E.choose(h//3, h//2, 1, 0, lambda x: [(a, x, 'F'), (b, h-x, 'F')], sig)
    # ------------------------------------------------ watched node
    def source(E, u):
        b = 0
        while u not in E.val and u in E.par and E.half[E.par[u]] == u: u = E.par[u]; b += 1
        return u, b
    def both(E, W, u): return [(W['m'], W['y']+u, 'W'), (W['l'], W['G']-2*W['y']-u, 'F')]
    def watching(E, forms):
        if not E.w: return forms
        W = E.w; f, b = W['src']
        def g(q):
            new = forms(q)
            for n, x, t in new:
                if n == f: assert x % 2**b == 0; E.st['watched: free'] += 0; return new+E.both(W, x >> b)
            return new
        return g
    def root_forms(E, W, y):
        """extra forms when the root y is named and u is y/2^b or an early number (or half of one)"""
        f, b = W['src']; W['y'] = y
        if f == W['root']: return E.both(W, y >> b)
        if f in E.val: return E.both(W, E.val[f] >> b)
        return []
    # ------------------------------------------------ stage 2
    def number(E, r, W=None):
        P = E.pieces[E.piece_of[r]]; assert P['root'] == r and not P.get('ok'); P['ok'] = True
        v, F, D = E.val, E.F, E.D**P['tier']; D3 = E.D**3; rho = v[r]
        assert rho % D == 0 and rho >= 10**6*F
        E.w = W if W and W['m'] not in v else None
        if r in E.tags: E.serve(r)
        E.kids_of(r)
        if P.get('stem'):
            c = E.stem; h, S = v[c[0]], E.S; assert 3*h >= rho-3
            E.choose(h//4, h//3, D//2, 0, E.watching(lambda x: [(c[1], x, 'L'), (c[2], h-x, 'L'), (c[3], h-2*x, 'L'),
                     (c[4], (h-2*x-S)//2, 'L'), (c[5], (h-2*x+S)//2, 'L')]))
        for i in P['paths']:
            a, q = E.paths[i]; p, d, H = v[a], E.debt[i], E.H[E.no[i]]; e = 1 if p <= 5000*F else -1
            assert p != d and p % (D//4) == 0
            lo, hi = (1000*F, 1100*F) if p <= 10**4*F else (p//3-1100*F, p//3-1000*F)
            def forms(u):
                t = u+d; A = p+e*t; B = A+e*u; x = B+e*t
                assert (x-H) % (2*D3) == 0 and 1690*F < x < 8311*F and min(t, A, B, u) > 800*F
                z = (A, B, u, t, x) if e > 0 else (t, u, A, B, x)
                return [(q[j], z[j], 'L') for j in range(5)]+[(q[5], (H+x)//2, 'L'), (q[6], (H-x)//2, 'L')]
            E.choose(lo, hi, 2*D3, (e*(H-p)-2*d)*pow(3, -1, 2*D3), E.watching(forms))
            if E.no[i] > (len(E.paths)-1)//3:
                h = H
                for j in (8, 11):
                    x = E.choose(2*F, 3*F, D3, 0, E.watching(lambda x: [(q[j], x, 'L'), (q[j+1], h-x, 'L'), (q[j+2], h-2*x, 'L')])); h -= 2*x
        for n in P['order']:
            if n in E.marked: E.forest(n)
        E.w = None
        for n in P['order'][1:]: assert 4*v[n] <= 3*rho and v[n] % (4*E.D**(P['tier']-1)) == 0, 'item 3'
        if W: assert v[W['m']] == rho+v[W['u']]
