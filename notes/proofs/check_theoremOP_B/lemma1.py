"""Lemma 1 of theoremOP_B.md carried out at honest size (F = 2^226 s), with no second try.

Every free number is the FIRST admissible value of its window (START = 0), which makes the numbers crowd together and so
presses the exclusion counts; or the first one after a random place (START = a random.Random).
At every choice the program asserts that the window has more values than the bound of the page, and that no more values
than the bound were passed over."""
DEL = 2**46
DEL2 = DEL*DEL
DEL3 = DEL**3
K = 2**226
INV3 = pow(3, -1, 2*DEL3)


def split(f):
    a = (f & -f).bit_length() - 1
    return f >> a, a


class Engine:
    def __init__(self, F, s, start=None):
        assert F >= K*s
        self.F, self.s, self.start = F, s, start
        self.val = {}
        self.L, self.Fr = {}, {}          # odd part -> exponents: lemma and root numbers, frame numbers
        self.frset = set()
        self.most = 0.0                   # largest share of the allowed exclusions that was used
        self.choices = 0
        self.pieces, self.tags = [], {}

    # ---- separated numbers
    @staticmethod
    def hit(tab, f):
        o, a = split(f)
        return any(abs(a - b) <= 50 for b in tab.get(o, ()))

    def ok(self, new):
        for n, f, k in new:
            if f <= 0: return False
            if self.hit(self.L, f): return False
            if k == 'L' and self.hit(self.Fr, f): return False
            if k != 'L' and f in self.frset: return False
        for i in range(len(new)):
            for j in range(i):
                f, g, k = new[i][1], new[j][1], new[i][2] + new[j][2]
                if f == g: return False
                if 'X' in k: continue     # the number 2y next to the root y
                if 'L' in k:
                    (o, a), (p, b) = split(f), split(g)
                    if o == p and abs(a - b) <= 50: return False
        return True

    def put(self, n, f, k):
        assert n not in self.val, n
        self.val[n] = f
        if k != 'H':
            o, a = split(f)
            (self.L if k == 'L' else self.Fr).setdefault(o, []).append(a)
            if k != 'L': self.frset.add(f)

    def choose(self, lo, hi, mod, res, forms, bound=None):
        """first q in (lo, hi), q = res mod mod, for which all forms are admissible"""
        bound = bound or 2**16*self.s
        assert (hi - lo)//mod - 1 > bound, 'window too small'
        q = lo + 1
        if self.start: q += self.start.randrange((hi - lo)//2)
        q += (res - q) % mod
        n = 0
        while True:
            assert q < hi
            new = forms(q)
            if self.ok(new): break
            n += 1; q += mod
            assert n <= bound, 'more values excluded than the page says'
        self.most = max(self.most, n/bound); self.choices += 1
        for t in new: self.put(*t)
        return q

    # ---- the pieces
    def add_piece(self, root, tier):
        self.pieces.append(dict(root=root, D=DEL**tier, tier=tier, special=False, paths=[], watch=None))
        return len(self.pieces) - 1

    def stage1(self, kids):
        """kids: function node -> list of children inside its piece. Chooses paths, makes the cuts."""
        F, s = self.F, self.s
        self.kids = {}
        self.height, self.piece_of = {}, {}
        for i, P in enumerate(self.pieces):
            order = [P['root']]
            for n in order:
                self.kids[n] = list(kids(n)); self.piece_of[n] = i
                order.extend(self.kids[n])
            P['order'] = order
            for n in reversed(order):
                self.height[n] = 1 + max((self.height[c] for c in self.kids[n]), default=0)   # nodes, itself included
        assert len(self.piece_of) == sum(len(P['order']) for P in self.pieces)
        nodes = len(self.piece_of) + sum(2 + t['leaves'] for t in self.tags.values())
        assert nodes <= s
        tall = lambda n: max(self.kids[n], key=lambda c: self.height[c])
        self.marked = {P['root'] for P in self.pieces}
        paths = []
        self.stem = None
        for P in self.pieces:
            if self.height[P['root']] >= 24:          # 23 nodes below the root
                P['special'] = True
                stem, n = [], P['root']
                for _ in range(9):
                    n = tall(n); stem.append(n)
                self.stem = stem; self.marked.update(stem)
                self.specialroot = P['root']
                break
        if self.stem:
            def take(start, first):
                p, n = [first], first
                while len(p) < 14:
                    n = tall(n); p.append(n)
                self.marked.update(p)
                paths.append((start, p))
                return p
            todo = []
            p = take(self.stem[-1], tall(self.stem[-1]))
            todo = [P['root'] for P in self.pieces] + self.stem + p
            while todo:
                n = todo.pop()
                for c in self.kids[n]:
                    if c not in self.marked and self.height[c] >= 14:
                        todo.extend(take(n, c))
            while len(paths) % 3 != 1:
                self.marked.difference_update(paths.pop()[1])
        self.paths = paths
        # short forests: children to be paired, one half
        self.pairs, self.half, self.anc = {}, {}, {}
        for P in self.pieces:
            depth = {}
            for n in P['order']:
                off = [c for c in self.kids[n] if c not in self.marked or (self.stem and c == self.stem[0])]
                depth[n] = 0 if n in self.marked else depth[self.par1(n)] + 1
                assert depth[n] <= 41
                for c in self.kids[n]: self._par[c] = n
                self.pairs[n] = [(off[i], off[i+1]) for i in range(0, len(off)-1, 2)]
                self.half[n] = off[-1] if len(off) % 2 else None
                if n not in self.anc: self.anc[n] = (n, 0)
                if self.half[n] is not None:
                    f, a = self.anc[n]; self.anc[self.half[n]] = (f, a+1)
        for t in self.tags.values(): assert t['m'] in self.piece_of
        if not paths: return
        l = self.l = len(paths)
        def weight(st):
            w, todo = 0, list(st[1])
            for n in todo:
                w += 1
                if n in self.tags: w += 2 + self.tags[n]['leaves']
                todo.extend(c for c in self.kids[n] if c not in self.marked)
            return w
        ws = sorted(((weight(p), k) for k, p in enumerate(paths)))
        self.rank = {k: i+1 for i, (w, k) in enumerate(ws)}
        W = [w for w, k in ws]
        # heads, cuts, debts
        self.H = {1: 10**4*F//(2*DEL3)*(2*DEL3)}
        self.x = {}
        H1 = self.H[1]
        H1node = self.stemnodes = self.stem
        st = self.stem
        bound0 = 16000
        nodeH = {self.rank[k]: paths[k][1][7] for k in range(l)}
        self.put(nodeH[1], H1, 'L')
        self.x[1] = self.choose(2*F, 3*F, 2*DEL3, 0,
            lambda x: [(st[7], x, 'L'), (st[6], H1 + 2*x, 'L'), (st[8], H1 + x, 'L')], bound0)
        self.S = H1 + 2*self.x[1]
        debtnode = {1: st[7]}
        seen = 0
        for i in range(1, (l-1)//3 + 1):
            k = ws[i-1][1]; p = paths[k][1]; h = self.H[i]
            seen += W[i-1]
            sig = Fraction(s*i, l)
            assert seen <= sig and sig >= 14*i
            bound = int(1000*sig)
            lo, hi = 2*i*F//l, 3*i*F//l
            for c in range(3):
                j = 3*i - 1 + c
                a, b = p[8+2*c], p[9+2*c]
                x = self.choose(lo, hi, 2*DEL3, 0,
                    lambda x: [(a, x, 'L'), (b, h-x, 'L'), (nodeH[j], h-2*x, 'L')], bound)
                self.x[j], self.H[j], debtnode[j] = x, h-2*x, a
                assert self.H[j] >= 9980*F
                self.forest([a], bound, 1, DEL3//4)
                h -= x
        for i in range(1, l+1): assert self.H[i] >= 9980*F
        # debts: path k may not pay the number of its own start
        free = list(range(1, l+1)); self.debt = {}
        for k in list(range(1, l)) + [0]:
            d = free.pop()
            if debtnode[d] == paths[k][0]:
                e = free.pop(); free.append(d); d = e
            assert debtnode[d] != paths[k][0]
            self.debt[k] = self.x[d]
        for k, (start, p) in enumerate(paths): self.pieces[self.piece_of[start]]['paths'].append(k)

    _par = {}
    def par1(self, n): return self._par[n]

    # ---- short forests: number everything below the given nodes
    def forest(self, tops, bound, stage, unit):
        todo = [(n, unit) for n in tops]
        for n, u in todo:
            if n in self.tags: self.tag(n, stage, bound)
            h = self.val[n]
            for a, b in self.pairs[n]:
                if a in self.val: continue
                self.pair(n, a, b, u//2, bound)
            c = self.half[n]
            if c is not None and c not in self.val: self.halve(n, c)
            for c in self.kids[n]:
                if c not in self.marked: todo.append((c, u//2))

    def halve(self, n, c):
        h = self.val[n]; assert h % 2 == 0
        self.put(c, h//2, 'H')

    def pair(self, n, a, b, mod, bound=None):
        h = self.val[n]
        self.choose(h//3, h//2, mod, 0, self.watched(lambda y: [(a, y, 'L'), (b, h-y, 'L')]), bound)

    def tag(self, m, stage, bound):
        t = self.tags[m]
        if t['done']: return
        t['done'] = True
        v = self.val[m]
        if stage == 1 or t['late'] is None:
            self.choose(v//8, v//4, DEL, t['res'], lambda w: [(t['w'], w, 'F'), (t['ws'], v-w, 'F')], bound)
        else: t['late'](m, v)
        for n, ls in t['pairs'].items(): self.leafpairs(n, ls, bound)

    def leafpairs(self, n, ls, bound=None):
        h = self.val[n]; assert len(ls) % 2 == 0
        for i in range(0, len(ls), 2):
            self.choose(h//3, h//2, 1, 0, lambda x: [(ls[i], x, 'F'), (ls[i+1], h-x, 'F')], bound)

    # ---- the watched node u: m = y+u and l = G-2y-u are chosen in the step that fixes u
    def watched(self, forms):
        w = self.watch
        if not w: return forms
        f, b = self.anc[w['u']]
        def g(q):
            new = forms(q)
            for n, x, k in new:
                if n == f: return new + self.derived(w, x, b)
            return new
        return g
    watch = None

    def derived(self, w, x, b):
        u, r = divmod(x, 2**b)
        if r: return [(w['m'], 0, 'L')]
        return [(w['m'], w['y'] + u, 'L'), (w['l'], w['G'] - 2*w['y'] - u, 'F')]

    # ---- stage 2: number the piece whose root has just got its number
    def number(self, i, watch=None):
        P, F = self.pieces[i], self.F
        r, D, val = P['root'], P['D'], self.val
        assert val[r] % D == 0 and val[r] >= 10**6*F
        self.watch = watch
        if r in self.tags: self.tag(r, 2, None)
        for a, b in self.pairs[r]: self.pair(r, a, b, D//2)
        if self.half[r] is not None: self.halve(r, self.half[r])
        if P['special']:
            st, S = self.stem, self.S
            h = val[st[0]]
            self.choose(h//4, h//3, D//2, 0, self.watched(lambda x: [(st[1], x, 'L'), (st[2], h-x, 'L'), (st[3], h-2*x, 'L'),
                (st[4], (h-2*x-S)//2, 'L'), (st[5], (h-2*x+S)//2, 'L')]))
            assert (h - 2*val[st[1]] - S) % 2 == 0
        for k in P['paths']:
            start, q = self.paths[k]
            p, d, H = val[start], self.debt[k], self.H[self.rank[k]]
            assert p != d and p % (D//4) == 0
            e = 1 if p <= 5000*F else -1
            lo, hi = (1000*F, 1100*F) if p <= 10**4*F else (p//3 - 1100*F, p//3 - 1000*F)
            res = (e*(H-p) - 2*d)*INV3 % (2*DEL3)
            def forms(v):
                t = v+d; A = p+e*t; B = A+e*v; x = B+e*t
                assert (H-x) % (2*DEL3) == 0
                assert 1600*F < x < 8400*F and min(t, A, B, v) > F
                n = (A, B, v, t, x) if e == 1 else (t, v, A, B, x)
                return [(q[j], n[j], 'L') for j in range(5)] + [(q[5], (H+x)//2, 'L'), (q[6], (H-x)//2, 'L')]
            self.choose(lo, hi, 2*DEL3, res, self.watched(forms))
            if self.rank[k] > (self.l-1)//3:
                h = H
                for c in (8, 11):
                    self.choose(2*F, 3*F, DEL3, 0,
                        self.watched(lambda x: [(q[c], x, 'L'), (q[c+1], h-x, 'L'), (q[c+2], h-2*x, 'L')]))
                    h = val[q[c+2]]
        for n in P['order']:
            if n in self.marked and n != r: self.forest([n], None, 2, D//4)
        self.forest([c for c in self.kids[r] if c not in self.marked], None, 2, D//2)
        self.watch = None
        for n in P['order'][1:]:
            assert n in val, n
            assert 4*val[n] <= 3*val[r], 'size'
            assert val[n] % (4*DEL**(P['tier']-1)) == 0


from fractions import Fraction
