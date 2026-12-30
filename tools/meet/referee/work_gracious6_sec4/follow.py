#!/usr/bin/env python3
"""Referee: follow section 4 of gracious6_B_30dec.md as a constructive procedure.
Every place where the proof says "this piece is there" builds that piece (cut nodes + taken
neighbours) and checks it in the tree against the certificate file; every "so it must be ..."
is an assert. Usage: follow.py [part ...]; parts: list small random ends"""
import json, random, sys, os, itertools, collections
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../..')
CERT = os.path.join(ROOT, 'notes/proofs/check_gracious6_B/short_k6.jsonl')

# ---------- forests as canonical strings ----------
def split(f):
    out, d, s = [], 0, 0
    for i, c in enumerate(f):
        d += 1 if c == '(' else -1
        if d == 0: out.append(f[s:i+1]); s = i+1
    return out
def canon(t): return '(' + ''.join(sorted(canon(c) for c in split(t[1:-1]))) + ')'
def cf(*ts): return ''.join(sorted(canon(t) for f in ts for t in split(f)))
def size(f): return f.count('(')

L, A, B, C, S = '()', '(())', '(()())', '(()()())', '(()()()())'
P3, P4 = '((()))', '(((())))'

def trees(n):          # rooted trees with n nodes (canonical strings)
    return sorted({'(' + f + ')' for f in forests(n-1)})
_F = {}
def forests(n):
    if n not in _F:
        if n == 0: _F[n] = ['']
        else: _F[n] = sorted({cf(t, f) for k in range(1, n+1) for t in trees(k) for f in forests(n-k)})
    return _F[n]

# ---------- the certificate ----------
def load():
    lines = [json.loads(l) for l in open(CERT)]
    out = []
    for d in lines:
        cuts = d['cuts']
        need = [0]*len(cuts)
        for k, v in d['repair'].items(): need[v[0]] = 1
        for i, c in enumerate(cuts):
            if need[i]: assert c[2] == 1
        fs = [(cf(c[1]), need[i]) for i, c in enumerate(cuts)]
        same = None if len(cuts) == 1 else cuts[0][0] == cuts[1][0]
        assert len(cuts) <= 2
        out.append((fs, same, len(d['repair']) > 0))
    return out
CERTS = load()
INDEX = collections.defaultdict(list)
def key(fs, same): return (tuple(sorted(fs)), same)
for fs, same, _ in CERTS: INDEX[key([f for f, _ in fs], same)].append(fs)

# ---------- the list as the text describes it ----------
def text_list():
    out = []   # (name, [(forest, needfull)], same)
    for f in forests(6): out.append(('F0', [(f, 0)], None))
    def two(name, x, y, sames):
        for s in sames: out.append((name, [(x, 0), (y, 0)], s))
    for x in trees(5):
        if x in (canon(S), canon('((())(()))'), canon('(()(()()))')): continue
        two('F1', L, x, (True, False))
    two('F1', L, canon('((())(()))'), (True,))
    nine = forests(4); assert len(nine) == 9
    ex2 = {(cf(P4), False), (cf(C), False), (cf(L*4), False), (cf(A+A), True)}
    ex3 = {(cf(A+A), False), (cf(L*4), True)}
    for y in nine:
        for s in (True, False):
            if (y, s) not in ex2: out.append(('F2', [(A, 0), (y, 0)], s))
            if (y, s) not in ex3: out.append(('F3', [(L+L, 0), (y, 0)], s))
    two('F4', P3, cf(L*3), (True, False)); two('F4', P3, P3, (False,)); two('F4', P3, B, (True,))
    for n, f in (('H1', S+S+A), ('H2', S+B+A+A), ('H3', S*6)): out.append((n, [(cf(f), 0)], None))
    def big(n, x, a, y, b, s): out.append((n, [(cf(x), a), (cf(y), b)], s))
    big('J2', S*2, 1, L*2, 0, False); big('J3', S*3, 1, L*3, 0, False); big('J4', S*4, 1, L*4, 1, False)
    big('J5', S*5, 1, S, 0, True); big('J6', S*2, 0, L*2, 1, False); big('K1', S+A, 1, S, 0, True)
    big('K2', S+A+A, 0, L*3, 0, False); big('K3', S+B, 0, L*4, 0, False)
    big('K4', B+A+A, 0, B+A, 0, True); big('K5', S+A, 0, B+A, 0, True); big('K6', S+B, 0, A+A, 0, True)
    return out

def check_list():
    t = text_list()
    print('text list', len(t), collections.Counter(n for n, _, _ in t))
    def norm(fs, same): return (tuple(sorted(fs)), same)
    a = collections.Counter(norm(fs, s) for _, fs, s in t)
    b = collections.Counter(norm(fs, s) for fs, s, _ in CERTS)
    a = collections.Counter((tuple(sorted(f for f, _ in fs)), s) for fs, s in a.elements())   # marks: see report
    b = collections.Counter((tuple(sorted(f for f, _ in fs)), s) for fs, s in b.elements())
    print('certificate', len(CERTS), 'with repairs', sum(r for *_, r in CERTS))
    print('in text not in cert:', list((a-b).elements()))
    print('in cert not in text:', list((b-a).elements()))

# ---------- trees ----------
HITS = collections.Counter()
class Found(Exception): pass

class T:
    def __init__(s, adj):
        s.adj = adj; s.n = len(adj); s._m = {}; s._f = {}; s.col = [None]*s.n
        s.col[0] = 0; st = [0]; seen = 1
        while st:
            v = st.pop()
            for w in adj[v]:
                if s.col[w] is None: s.col[w] = 1-s.col[v]; st.append(w); seen += 1
        assert seen == s.n and sum(map(len, adj)) == 2*(s.n-1)
    def nodes(s, u, v):          # nodes of branch v at u
        r = s._m.get((u, v))
        if r is None:
            assert v in s.adj[u]
            r = {v}; st = [(v, u)]
            while st:
                x, p = st.pop()
                for y in s.adj[x]:
                    if y != p: r.add(y); st.append((y, x))
            s._m[(u, v)] = r
        return r
    def sz(s, u, v): return len(s.nodes(u, v))
    def f(s, u, v):
        r = s._f.get((u, v))
        if r is None:
            r = s._f[(u, v)] = '(' + ''.join(sorted(s.f(v, y) for y in s.adj[v] if y != u)) + ')'
        return r
    def piece(s, site, *cuts):
        """cuts: (node, [neighbours taken]); raises Found if it is a listed piece, else asserts."""
        cuts = [(c, list(ns)) for c, ns in cuts]
        if len(cuts) == 2 and cuts[0][0] == cuts[1][0]:
            cuts = [(cuts[0][0], cuts[0][1] + cuts[1][1])]
        cn = [c for c, _ in cuts]; assert len(set(cn)) == len(cn)
        used = set()
        for c, ns in cuts:
            assert ns and len(set(ns)) == len(ns)
            for x in ns:
                m = s.nodes(c, x)
                assert not (used & m), ('overlap', site)
                used |= m
                assert not any(d in m for d in cn), ('cut inside taken', site)
        fs = [''.join(sorted(s.f(c, x) for x in ns)) for c, ns in cuts]
        full = [len(s.adj[c]) - len(ns) == 1 for c, ns in cuts]
        same = None if len(cuts) == 1 else s.col[cn[0]] == s.col[cn[1]]
        for line in INDEX.get(key(fs, same), []):
            for perm in itertools.permutations(range(len(cuts))):
                if all(line[i][0] == fs[p] and (not line[i][1] or full[p]) for i, p in enumerate(perm)):
                    HITS[site] += 1
                    raise Found(site)
        raise AssertionError(('not listed', site, fs, same, full))

def choose6(t, u, nbrs, rng):
    """some subset of the branches nbrs at u with 6 edges, or None"""
    nbrs = list(nbrs); rng.shuffle(nbrs)
    best = {0: []}
    for x in nbrs:
        k = t.sz(u, x)
        for tot, lst in list(best.items()):
            if tot + k <= 6 and tot + k not in best: best[tot+k] = lst + [x]
    return best.get(6)

def F0(t, u, nbrs, rng, site):
    c = choose6(t, u, nbrs, rng)
    if c: t.piece(site, (u, c))

def kids(t, v, p): return [y for y in t.adj[v] if y != p]

def find_A_or_LL(t, w, y):
    """(O): branch y at w with >=2 edges: a deepest leaf and its neighbour"""
    best = (0, None, None); st = [(y, w, 1)]
    while st:
        v, p, d = st.pop()
        if d > best[0]: best = (d, v, p)
        for z in kids(t, v, p): st.append((z, v, d+1))
    _, leaf, yy = best
    par = {y: w}; st = [y]
    while st:
        v = st.pop()
        for z in kids(t, v, par[v]): par[z] = v; st.append(z)
    assert yy in par
    ch = kids(t, yy, par[yy]); assert all(len(t.adj[c]) == 1 for c in ch)
    if len(ch) == 1: return ('A', par[yy], [yy])
    return ('LL', yy, ch[:2])

def lemma1(t, u, x, w, y, rng):
    """X = branch x at u with 4 or 5 edges, Y = branch y at w with >=2 edges"""
    k = t.sz(u, x); assert k in (4, 5)
    fx = t.f(u, x)
    if fx in (cf(S), cf(C), cf(P4)): return
    kind, c, ns = find_A_or_LL(t, w, y)
    if k == 4:
        t.piece('L1.4', (u, [x]), (c, ns))
    # 5 edges: a leaf of Y
    st = [(y, w)]; leaves = []
    while st:
        v, p = st.pop()
        ch = kids(t, v, p)
        if not ch: leaves.append((p, v))
        st += [(z, v) for z in ch]
    if fx == cf('(()(()()))'):
        t.piece('L1.5.BL', (x, kids(t, x, u)), (c, ns))
    if fx != cf('((())(()))'):
        p, v = rng.choice(leaves); t.piece('L1.5.F1', (u, [x]), (p, [v]))
    for p, v in leaves:
        if t.col[p] == t.col[u]: t.piece('L1.5.Lsame', (u, [x]), (p, [v]))
    top = (x, kids(t, x, u)); assert cf(''.join(t.f(x, z) for z in top[1])) == cf(A+A)
    if kind == 'A':
        if t.col[c] != t.col[u]:
            a = ns[0]; lf = kids(t, a, c); assert len(lf) == 1
            t.piece('L1.5.Aother_L', (u, [x]), (a, lf))
        t.piece('L1.5.Asame', (c, ns), top)
    else:
        if t.col[c] == t.col[u]: t.piece('L1.5.LLsame', (u, [x]), (c, ns[:1]))
        t.piece('L1.5.LLother', (c, ns), top)
    raise AssertionError('L1 fell through')

def A_in(t, w, y):
    """for Y in {A,P3,P4}: (node, [nbr]) of the A in it"""
    p, v = w, y
    while t.sz(p, v) > 2:
        ch = kids(t, v, p); assert len(ch) == 1; p, v = v, ch[0]
    assert t.f(p, v) == cf(A)
    return (p, [v])

def lemma2(t, u, x, w, y, rng):
    """X in {C,P4}; concludes Y = A and w other, else finds"""
    fx = t.f(u, x); assert fx in (cf(C), cf(P4))
    k = t.sz(w, y); assert 2 <= k <= 5
    fy = t.f(w, y)
    if k in (4, 5): lemma1(t, w, y, u, x, rng)
    def noLL(u, x, w, y):    # L+L somewhere in y, with x taken at u
        st = [(y, w)]
        while st:
            v, p = st.pop()
            ch = kids(t, v, p)
            lv = [z for z in ch if len(t.adj[z]) == 1]
            if len(lv) >= 2: t.piece('L2.LL', (u, [x]), (v, lv[:2]))
            st += [(z, v) for z in ch]
    noLL(u, x, w, y)
    assert fy in (cf(A), cf(P3), cf(P4)), fy
    a = A_in(t, w, y)
    if t.col[a[0]] == t.col[u]: t.piece('L2.Asame', (u, [x]), a)
    if fy == cf(P4):
        assert t.col[w] != t.col[u]
        noLL(w, y, u, x)                   # exchanging roles
        assert fx == cf(P4)
        p3x = (x, kids(t, x, u)); p3y = (y, kids(t, y, w))
        t.piece('L2.P4P4', p3x, p3y)
    if fy == cf(P3):
        assert t.col[w] == t.col[u]
        if fx == cf(C): t.piece('L2.CP3', (x, kids(t, x, u)), (w, [y]))
        t.piece('L2.P4P3', (x, kids(t, x, u)), (w, [y]))
    assert t.col[w] != t.col[u]

def lemma3(t, u, x, w, y):
    assert t.f(u, x) == cf(P3)
    fy = t.f(w, y); same = t.col[u] == t.col[w]
    if fy == cf(S): t.piece('L3.S', (u, [x]), (y, kids(t, y, w)[:3]))
    if fy == cf(B) and same: t.piece('L3.B', (u, [x]), (w, [y]))
    if fy == cf(P3) and not same: t.piece('L3.P3', (u, [x]), (w, [y]))

def lemma4(t, r, rng):
    """all branches at r have <=5 edges: must find"""
    nb = t.adj[r]
    F0(t, r, nb, rng, 'L4.F0')
    assert t.n - 1 >= 7
    order = list(nb); rng.shuffle(order)
    five = [x for x in order if t.sz(r, x) == 5]
    for x in five:
        assert not any(t.sz(r, z) == 1 for z in nb)
        ys = [y for y in order if y != x and t.sz(r, y) >= 2]; assert ys
        lemma1(t, r, x, r, ys[0], rng)
        assert t.f(r, x) == cf(S), 'L4: 5-edge not S'
    for x in order:
        if t.sz(r, x) != 4: continue
        ys = [y for y in order if y != x and t.sz(r, y) >= 2 and t.f(r, y) != cf(A)]; assert ys
        y = ys[0]
        lemma1(t, r, x, r, y, rng)
        lemma2(t, r, x, r, y, rng)
        raise AssertionError('L4: 4-edge survives')
    g = collections.defaultdict(list)
    for x in order: g[t.f(r, x)].append(x)
    assert set(g) <= {cf(L), cf(A), cf(P3), cf(B), cf(S)}
    three = g[cf(P3)] + g[cf(B)]; As = g[cf(A)]; Ss = g[cf(S)]; s = len(Ss)
    assert len(three) <= 1 and len(As) <= 2
    if not s:
        assert three and len(As) == 2 and not g[cf(L)], 'L4: no S shape'
        if g[cf(P3)]:
            p = g[cf(P3)][0]; t.piece('L4.P3AA', (r, As), (p, kids(t, p, r)))
        a = As[0]; t.piece('L4.BAA', (a, [r]))
    assert not g[cf(L)]
    for p in g[cf(P3)]:
        lemma3(t, r, p, r, Ss[0]); raise AssertionError('L4 P3 with S')
    Bs = g[cf(B)]; a = len(As); b = len(Bs)
    if s == 1:
        if a + b == 1: z = (As+Bs)[0]; t.piece('L4.S+x', (z, [r]))
        if a == 2 and b == 0: z = Ss[0]; t.piece('L4.SAA', (z, [r, kids(t, z, r)[0]]))
        if a == 1 and b == 1: t.piece('L4.SBA', (Ss[0], [r]))
        if a == 2 and b == 1: t.piece('L4.H2', (r, Ss+Bs+As))
        raise AssertionError('L4 s=1 uncovered %d %d' % (a, b))
    if a: t.piece('L4.H1', (r, Ss[:2]+As[:1]))
    if b: z = Bs[0]; t.piece('L4.J6', (r, Ss[:2]), (z, kids(t, z, r)))
    if s == 2: z = Ss[0]; t.piece('L4.s2', (z, [r]))
    if s <= 5:
        last = Ss[-1]; t.piece('L4.J%d' % (s-1), (r, Ss[:-1]), (last, kids(t, last, r)[:s-1 if s > 3 else 2 if s == 3 else 0]))
    t.piece('L4.H3', (r, Ss[:6]))

def ends_case(t, u, kept_u, w, kept_w, rng):
    Ub = [x for x in t.adj[u] if x != kept_u]; Wb = [x for x in t.adj[w] if x != kept_w]
    for (e, br) in ((u, Ub), (w, Wb)):
        assert all(t.sz(e, x) <= 5 for x in br) and sum(t.sz(e, x) for x in br) >= 7
    um = set().union(*(t.nodes(u, x) for x in Ub)); wm = set().union(*(t.nodes(w, x) for x in Wb))
    assert u != w and not (um & wm) and u not in wm and w not in um and u not in um and w not in wm, 'L5 overlap'
    E = [(u, Ub), (w, Wb)]
    if rng.random() < .5: E.reverse()
    for e, br in E: F0(t, e, br, rng, '43.F0')
    for (e, br), (o, obr) in (E, E[::-1]):
        big = [x for x in br if t.sz(e, x) in (4, 5)]
        rng.shuffle(big)
        for x in big:
            ys = [y for y in obr if t.sz(o, y) >= 2]; assert ys
            lemma1(t, e, x, o, rng.choice(ys), rng)
            if t.f(e, x) in (cf(C), cf(P4)):
                for y in obr:
                    if t.sz(o, y) >= 2:
                        lemma2(t, e, x, o, y, rng); assert t.f(o, y) == cf(A)
                    else: assert t.f(o, y) == cf(L)
                raise AssertionError('43: C/P4 survives')
    def groups(e, br):
        g = collections.defaultdict(list)
        for x in br: g[t.f(e, x)].append(x)
        assert set(g) <= {cf(L), cf(A), cf(P3), cf(B), cf(S)}, g.keys()
        s = len(g[cf(S)]); th = len(g[cf(P3)])+len(g[cf(B)]); a = len(g[cf(A)])
        if s == 0: assert th == 1 and a == 2 and not g[cf(L)], 'end shape'
        else: assert th <= 1 and a <= 2 and not g[cf(L)], 'end shape S'
        return g
    G = {u: groups(u, Ub), w: groups(w, Wb)}
    same = t.col[u] == t.col[w]
    for (e, _), (o, _) in (E, E[::-1]):
        g, h = G[e], G[o]
        if not g[cf(P3)]: continue
        p = g[cf(P3)][0]
        if h[cf(S)]: lemma3(t, e, p, o, h[cf(S)][0]); raise AssertionError('P3 with S')
        Z = (h[cf(P3)]+h[cf(B)])[0]
        if not g[cf(S)]:
            if not same: t.piece('43.P3AA.other', (e, g[cf(A)]), (o, h[cf(A)][:1]))
            t.piece('43.P3AA.same', (o, h[cf(A)]), (p, kids(t, p, e)))
        if h[cf(P3)]: lemma3(t, o, Z, e, g[cf(S)][0]); raise AssertionError('Z=P3')
        if same: t.piece('43.P3B.same', (e, [p]), (o, [Z]))
        sg = g[cf(S)][0]
        t.piece('43.P3B.other', (Z, kids(t, Z, o)), (sg, kids(t, sg, e)))
    for e in (u, w): assert not G[e][cf(P3)]
    E0 = lambda g: not g[cf(S)]
    if not same:
        if E0(G[u]) and E0(G[w]):
            (e, _), (o, _) = E; t.piece('43.col.E0E0', (e, G[e][cf(A)]), (o, G[o][cf(A)][:1]))
        e, o = [(x, y) for x, y in ((E[0][0], E[1][0]), (E[1][0], E[0][0])) if G[x][cf(S)]][0]
        se = rng.choice(G[e][cf(S)]); four = (se, kids(t, se, e))
        opts = [(k, z) for k in (cf(S), cf(B), cf(A)) for z in G[o][k]]; assert opts
        k, z = rng.choice(opts)
        if k == cf(A): t.piece('43.col.A4L', (o, [z]), four)
        t.piece('43.col.LL4L', (z, kids(t, z, o)[:2]), four)
    # equal colours
    for e, br in E:
        g = G[e]; s = len(g[cf(S)]); a = len(g[cf(A)]); b = len(g[cf(B)])
        if s >= 2 and a: t.piece('43.H1', (e, g[cf(S)][:2]+g[cf(A)][:1]))
        if s == 1 and a == 2 and b == 1: t.piece('43.H2', (e, br))
        if s >= 6: t.piece('43.H3', (e, g[cf(S)][:6]))
    def typ(e):
        g = G[e]; s = len(g[cf(S)]); a = len(g[cf(A)]); b = len(g[cf(B)])
        if s == 0: return 'E0'
        if s == 1: return {(1,0):'S+A',(2,0):'S+A+A',(0,1):'S+B',(1,1):'S+B+A'}[(a,b)]
        assert 2 <= s <= 5 and a == 0; return 'sS+B' if b else 'sS'
    ty = {e: typ(e) for e in (u, w)}
    def S_(e): return G[e][cf(S)]
    def Sn(e): return len(S_(e))
    pairs = [(u, w), (w, u)]; rng.shuffle(pairs)
    rows = []
    for e, o in pairs:
        ge, go = G[e], G[o]
        if ty[e] == 'sS' and Sn(o):
            def r1(e=e, o=o):
                s = Sn(e); so = rng.choice(S_(o))
                if s == 5: t.piece('43.r1.J5', (e, S_(e)), (o, [so]))
                n = {2:2, 3:3, 4:4}[s]
                t.piece('43.r1.J%d' % s, (e, S_(e)), (so, kids(t, so, o)[:n]))
            rows.append(r1)
        if Sn(e) >= 2 and go[cf(B)]:
            def r2(e=e, o=o):
                z = G[o][cf(B)][0]; t.piece('43.r2.J6', (e, S_(e)[:2]), (z, kids(t, z, o)))
            rows.append(r2)
        if ty[e] in ('S+A', 'S+A+A', 'S+B') and Sn(o):
            def r3(e=e, o=o):
                so = rng.choice(S_(o))
                if ty[e] == 'S+A': t.piece('43.r3.K1', (e, S_(e)+G[e][cf(A)]), (o, [so]))
                if ty[e] == 'S+A+A': t.piece('43.r4.K2', (e, S_(e)+G[e][cf(A)]), (so, kids(t, so, o)[:3]))
                t.piece('43.r5.K3', (e, S_(e)+G[e][cf(B)]), (so, kids(t, so, o)))
            rows.append(r3)
        if ty[e] == 'S+B+A' and ty[o] == 'S+B+A':
            rows.append(lambda e=e, o=o: t.piece('43.r6.K5', (e, S_(e)+G[e][cf(A)]), (o, G[o][cf(B)]+G[o][cf(A)])))
        if ty[e] == 'E0':
            if ty[o] == 'E0':
                rows.append(lambda e=e, o=o: t.piece('43.r7.K4', (e, G[e][cf(B)]+G[e][cf(A)]), (o, G[o][cf(B)]+G[o][cf(A)][:1])))
            if ty[o] in ('S+A', 'S+A+A', 'S+B+A'):
                rows.append(lambda e=e, o=o: t.piece('43.r8.K5', (o, S_(o)+G[o][cf(A)][:1]), (e, G[e][cf(B)]+G[e][cf(A)][:1])))
            if ty[o] == 'S+B':
                rows.append(lambda e=e, o=o: t.piece('43.r9.K6', (o, S_(o)+G[o][cf(B)]), (e, G[e][cf(A)])))
    assert rows, ('table does not cover', ty)
    for r in rows:            # every applicable row must give a listed piece
        try: r()
        except Found: pass
    raise Found('table')

def follow(t, rng):
    try:
        cents = [r for r in range(t.n) if all(2*t.sz(r, x) <= t.n for x in t.adj[r])]
        r = rng.choice(cents)
        if all(t.sz(r, x) <= 5 for x in t.adj[r]): lemma4(t, r, rng)
        big = [x for x in t.adj[r] if t.sz(r, x) > 5]
        assert big
        def descend(p, v):
            while True:
                k = t.sz(p, v)
                if k == 6: t.piece('L5.6', (p, [v]))
                if k == 7: t.piece('L5.7', (v, kids(t, v, p)))
                assert k >= 8
                bb = [y for y in kids(t, v, p) if t.sz(v, y) > 5]
                if not bb: return v, p
                p, v = v, rng.choice(bb)
        D = rng.choice(big)
        u, ku = descend(r, D)
        others = [x for x in t.adj[r] if x != D]
        assert t.sz(r, D) <= (t.n-1+1)//2 and sum(t.sz(r, x) for x in others) >= t.sz(r, D) - 1 >= 7
        ob = [x for x in others if t.sz(r, x) > 5]
        if ob: w, kw = descend(r, rng.choice(ob))
        else: w, kw = r, D
        ends_case(t, u, ku, w, kw, rng)
        raise AssertionError('nothing found')
    except Found:
        return True

# ---------- generators ----------
def from_parents(par):
    adj = [[] for _ in range(len(par)+1)]
    for i, p in enumerate(par, 1): adj[i].append(p); adj[p].append(i)
    return adj
def attach(adj, v, f):
    for t in split(f):
        w = len(adj); adj.append([v]); adj[v].append(w); attach(adj, w, t[1:-1])

def free_trees(n):     # Wright-Richmond-Odlyzko-McKay via networkx
    import networkx as nx
    for g in nx.nonisomorphic_trees(n):
        yield [list(g[i]) for i in range(n)]

def run(adj, rng):
    perm = list(range(len(adj))); rng.shuffle(perm)
    new = [None]*len(adj)
    for i, ns in enumerate(adj): new[perm[i]] = [perm[j] for j in ns]; rng.shuffle(new[perm[i]])
    t = T(new)
    try: follow(t, rng)
    except AssertionError:
        print('FAIL', adj); raise

SMALL = [L, A, P3, B, S]
ALL = [x for k in range(1, 6) for x in trees(k)]

def rand_end(rng):
    r = rng.random()
    if r < .15: return B+A+A
    if r < .25: return P3+A+A
    if r < .75:
        s = rng.choice([1,1,1,2,2,3,4,5,6,7])
        return S*s + rng.choice(['', B, B, P3]) + A*rng.choice([0,0,1,2])
    if r < .9: return ''.join(rng.choice(SMALL) for _ in range(rng.randint(2, 6)))
    return ''.join(rng.choice(ALL) for _ in range(rng.randint(2, 4)))

def two_ends(rng):
    while True:
        x, y = rand_end(rng), rand_end(rng)
        if size(x) >= 7 and size(y) >= 7: break
    adj = [[]]; prev = 0
    for i in range(rng.choice([0,0,1,1,2,2,3,4,5,8])):
        adj.append([prev]); adj[prev].append(len(adj)-1)
        if rng.random() < .25: attach(adj, prev, rng.choice(SMALL[:3]))
        prev = len(adj)-1
    if prev == 0: adj.append([0]); adj[0].append(1); prev = 1
    attach(adj, 0, x); attach(adj, prev, y)
    return adj

def three_ends(rng):
    adj = [[]]
    for _ in range(rng.choice([2,3,3,4])):
        prev = 0
        for i in range(rng.choice([1,1,2,3])):
            adj.append([prev]); adj[prev].append(len(adj)-1); prev = len(adj)-1
        x = rand_end(rng); attach(adj, prev, x)
    if rng.random() < .5: attach(adj, 0, rng.choice(SMALL))
    return adj

def centre(rng):
    adj = [[]]
    pool = rng.choice([SMALL, ALL, [S], [S, A], [S, B], [S, A, B], [P3, A], [B, A], [S, L], [C, A], [P4, A, L]])
    for _ in range(rng.randint(2, 9)): attach(adj, 0, rng.choice(pool))
    return adj

if __name__ == '__main__':
    part = sys.argv[1]; rng = random.Random(int(sys.argv[3]) if len(sys.argv) > 3 else 1)
    N = int(sys.argv[2]) if len(sys.argv) > 2 else 0
    cnt = 0
    if part == 'list': check_list(); sys.exit()
    if part == 'small':
        for n in range(7, N+1):
            for adj in free_trees(n):
                for _ in range(3 if n <= 15 else 1): run(adj, rng)
                cnt += 1
            print('n', n, 'trees so far', cnt, flush=True)
    else:
        for i in range(N):
            if part == 'random':
                n = rng.randint(7, 120); mode = rng.randrange(3)
                par = [rng.randrange(v) if mode == 0 else max(0, v-1-int(rng.expovariate(1.5))) if mode == 1 else rng.randrange(max(1, int(v**.5))) for v in range(1, n)]
                adj = from_parents(par)
            else:
                adj = rng.choice([two_ends, two_ends, two_ends, three_ends, centre])(rng)
            if len(adj) < 7: continue
            run(adj, rng); cnt += 1
    print(part, 'trees', cnt, 'failures 0')
    for k in sorted(HITS): print('  ', k, HITS[k])
