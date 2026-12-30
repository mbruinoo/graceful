#!/usr/bin/env python3
"""Referee: section 5 (k = 7) of gracious6_B_30dec.md as a constructive procedure (see follow.py).
Usage: follow7.py list | exhaust | small N | random N seed | ends N seed"""
import json, random, sys, itertools, collections, os
import follow as F6
from follow import (split, cf, size, trees, forests, T, Found, HITS, from_parents, attach, free_trees, find_A_or_LL,
                    L, A, B, C, S, P3, P4)
TT = '(()()()()())'
CERT = os.path.join(F6.ROOT, 'notes/proofs/check_gracious6_B/short_k7.jsonl')
def c(f): return cf(f) if f else ''

def load():
    out = []
    for l in open(CERT):
        d = json.loads(l); assert d['k'] == 7
        cuts = d['cuts']; need = [0]*len(cuts)
        for k, v in d['repair'].items(): need[v[0]] = 1
        for i, x in enumerate(cuts): assert not need[i] or x[2] == 1
        out.append(([(cf(x[1]), need[i]) for i, x in enumerate(cuts)],
                    None if len(cuts) == 1 else cuts[0][0] == cuts[1][0], [x[2] for x in cuts], bool(d['repair'])))
    return out
CERTS = load()
# piece() of follow.T looks in F6.INDEX
F6.INDEX.clear()
for fs, same, _, _ in CERTS: F6.INDEX[F6.key([f for f, _ in fs], same)].append(fs)

def text_list():
    out = []; both = (True, False)
    def one(n, f): out.append((n, [(cf(f), 0)], None))
    def two(n, x, y, sames, a=0, b=0):
        for s in sames: out.append((n, [(cf(x), a), (cf(y), b)], s))
    for f in forests(7):
        if f not in (cf(A+S), cf(B+C)): out.append(('G0', [(f, 0)], None))
    for x in trees(6):
        if x != cf(TT): two('G1', L, x, both)
    for x in (A*3, P3+P3, P3+B, B+B): two('G1', L, x, both)
    two('G1', L, TT, (True,))
    for x in trees(5):
        two('G2', L+L, x, both)
        if x != cf(S): two('G2', A, x, both)
    two('G2', A, L*5, both)
    for x in trees(4):
        for z in (P3, B, L+A, L*3):
            if not (x == cf(C) and z == B): two('G3', x, z, both)
    two('G4', P3, L*4, both); two('G4', B, L*4, both)
    one('M7', TT*7)
    for i in (2, 3, 4, 5): two('M%d' % i, TT*i, L*i, (False,), 1, int(i == 5))
    two('M6', TT*6, TT, (True,), 1, 0)
    return out

def check_list():
    t = text_list()
    print('text list', len(t), sorted(collections.Counter(n for n, _, _ in t).items()))
    # marks: the certificate's full flags (a mark without a repair is harmless)
    a = collections.Counter((tuple(sorted(f for f, _ in fs)), s) for _, fs, s in t)
    b = collections.Counter((tuple(sorted(f for f, _ in fs)), s) for fs, s, _, _ in CERTS)
    print('certificate', len(CERTS), 'with repairs', sum(r for *_, r in CERTS))
    print('text not cert', list((a-b).elements()), 'cert not text', list((b-a).elements()))
    for n, fs, s in t:
        line = [(fs2, marks, r) for fs2, s2, marks, r in CERTS if s2 == s and sorted(f for f, _ in fs2) == sorted(f for f, _ in fs)]
        assert len(line) == 1
        fs2, marks, r = line[0]
        need = dict(fs) if len(fs) == 2 else {fs[0][0]: fs[0][1]}
        for f, nd in fs2:
            if nd and not need[f]: print('cert repair needs a full node the text does not state:', n, fs)
        if n[0] == 'M' and n != 'M7': print(' ', n, 'text full', [x for _, x in fs], 'cert full', marks, 'repair', r)

def kids(t, v, p): return [y for y in t.adj[v] if y != p]
def leaves_in(t, w, y):     # (parent, leaf) for every leaf inside branch y at w
    out = []; st = [(y, w)]
    while st:
        v, p = st.pop(); ch = kids(t, v, p)
        if not ch: out.append((p, v))
        st += [(z, v) for z in ch]
    return out

def choose7(t, u, nbrs, rng):
    """a choice of 7 edges other than A+S, B+C, or None (all choices tried)"""
    nbrs = list(nbrs); rng.shuffle(nbrs)
    seen = set(); res = [None]
    def rec(i, cur, tot):
        if res[0]: return
        if tot == 7:
            if ''.join(sorted(t.f(u, x) for x in cur)) not in (cf(A+S), cf(B+C)): res[0] = list(cur)
            return
        if i == len(nbrs) or (i, tot, tuple(sorted(t.f(u, x) for x in cur))) in seen: return
        seen.add((i, tot, tuple(sorted(t.f(u, x) for x in cur))))
        k = t.sz(u, nbrs[i])
        if tot + k <= 7: rec(i+1, cur+[nbrs[i]], tot+k)
        rec(i+1, cur, tot)
    rec(0, [], 0)
    return res[0]
def G0(t, u, nbrs, rng, site):
    x = choose7(t, u, nbrs, rng)
    if x: t.piece(site, (u, x))

def lemma6(t, u, x, w, y, rng):
    if t.sz(u, x) < t.sz(w, y): u, x, w, y = w, y, u, x
    a, b = t.sz(u, x), t.sz(w, y); fx, fy = t.f(u, x), t.f(w, y)
    assert 2 <= b <= a <= 6
    same = t.col[u] == t.col[w]
    if a <= 3: return
    if a == 6:
        lv = leaves_in(t, w, y)
        if fx != cf(TT): p, v = rng.choice(lv); t.piece('6.X6.G1', (u, [x]), (p, [v]))
        for p, v in lv:
            if t.col[p] == t.col[u]: t.piece('6.X6.G1T', (u, [x]), (p, [v]))
        five = kids(t, x, u); assert len(five) == 5
        if fy == cf(A): t.piece('6.X6.A5L', (w, [y]), (x, five))
        if b == 3: assert fy in (cf(P3), cf(B)); t.piece('6.X6.G4', (w, [y]), (x, five[:4]))
        if b == 4: t.piece('6.X6.G3', (w, [y]), (x, five[:3]))
        if b == 5: t.piece('6.X6.G2', (w, [y]), (x, five[:2]))
        if b == 6:
            if fy != cf(TT):      # roles exchanged
                p, v = rng.choice(leaves_in(t, u, x)); t.piece('6.X6.swap', (w, [y]), (p, [v]))
            for p, v in leaves_in(t, u, x):
                if t.col[p] == t.col[w]: t.piece('6.X6.swapT', (w, [y]), (p, [v]))
            assert fy == cf(TT) and same
            return
        raise AssertionError(('X6 fell', fx, fy))
    if a == 5:
        def LL():
            st = [(y, w)]
            while st:
                v, p = st.pop(); ch = kids(t, v, p)
                l = [z for z in ch if len(t.adj[z]) == 1]
                if len(l) >= 2: t.piece('6.X5.LL', (u, [x]), (v, l[:2]))
                st += [(z, v) for z in ch]
        LL()
        kind, cc, ns = find_A_or_LL(t, w, y); assert kind == 'A'
        if fx != cf(S): t.piece('6.X5.A', (u, [x]), (cc, ns))
        if b == 5:
            assert fy != cf(S)    # contains L+L
            # exchanging roles
            st = [(x, u)]
            while st:
                v, p = st.pop(); ch = kids(t, v, p)
                l = [z for z in ch if len(t.adj[z]) == 1]
                if len(l) >= 2: t.piece('6.X5.55LL', (w, [y]), (v, l[:2]))
                st += [(z, v) for z in ch]
            raise AssertionError('55 fell')
        four = kids(t, x, u); assert len(four) == 4
        if b == 4: t.piece('6.X5.G3', (w, [y]), (x, four[:3]))
        if b == 3: assert fy == cf(P3); t.piece('6.X5.G4', (w, [y]), (x, four))
        assert fx == cf(S) and fy == cf(A)
        return
    assert a == 4
    if b == 4:
        top = kids(t, y, w); ft = ''.join(sorted(t.f(y, z) for z in top))
        assert ft in (cf(P3), cf(B), cf(L+A), cf(L*3))
        if not (fx == cf(C) and ft == cf(B)): t.piece('6.44.G3', (u, [x]), (y, top))
        t.piece('6.44.C', (x, kids(t, x, u)), (w, [y]))
    if b == 3:
        if not (fx == cf(C) and fy == cf(B)): t.piece('6.43.G3', (u, [x]), (w, [y]))
        return
    assert fy == cf(A)

def lemma7(t, r, br, c_, leaf, rng):
    """branches br at r, all <=3, total >=7; leaf at node c_ outside"""
    assert all(t.sz(r, x) <= 3 for x in br) and sum(t.sz(r, x) for x in br) >= 7
    assert c_ != r and not any(c_ in t.nodes(r, x) or leaf in t.nodes(r, x) for x in br)
    th = [x for x in br if t.sz(r, x) == 3]; As = [x for x in br if t.sz(r, x) == 2]
    if len(th) >= 2: t.piece('7.two3', (r, th[:2]), (c_, [leaf]))
    if len(As) >= 3: t.piece('7.3A', (r, As[:3]), (c_, [leaf]))
    G0(t, r, br, rng, '7.G0')
    raise AssertionError('L7 no 7')

def lemma8(t, r, rng):
    nb = list(t.adj[r]); rng.shuffle(nb)
    G0(t, r, nb, rng, '8.G0')
    assert t.n-1 >= 7
    X = max(nb, key=lambda x: t.sz(r, x)); k = t.sz(r, X); fx = t.f(r, X)
    others = [x for x in nb if x != X]
    Ls = [x for x in others if t.sz(r, x) == 1]
    if k == 6:
        assert not Ls and others
        for y in others: lemma6(t, r, X, r, y, rng)
        assert all(t.f(r, x) == cf(TT) for x in nb)
        n = len(nb); assert n >= 2
        if n == 2: t.piece('8.T2', (kids(t, nb[0], r)[0] if False else nb[0], [r]))
        if n <= 6:
            last = nb[-1]; t.piece('8.M%d' % (n-1), (r, nb[:-1]), (last, kids(t, last, r)[:n-1]))
        t.piece('8.M7', (r, nb[:7]))
    if k == 5:
        assert len(Ls) <= 1 and sum(t.sz(r, x) for x in others) >= 2
        for y in others:
            if t.sz(r, y) >= 2: lemma6(t, r, X, r, y, rng)
        assert fx == cf(S) and all(t.f(r, y) in (cf(A), cf(L)) for y in others)
        As = [y for y in others if t.sz(r, y) == 2]; a, l = len(As), len(Ls); assert a >= 1
        if a >= 3: t.piece('8.5.3A', (r, As[:3]), (X, kids(t, X, r)[:1]))
        j = 1+2*a+l; assert 3 <= j <= 6
        t.piece('8.5.G0', (X, [r] + kids(t, X, r)[:7-j]))
    if k == 4:
        assert len(Ls) <= 2 and sum(t.sz(r, x) for x in others) >= 3
        for y in others:
            if t.sz(r, y) >= 2:
                lemma6(t, r, X, r, y, rng)
                assert t.f(r, y) == cf(A) or (fx == cf(C) and t.f(r, y) == cf(B))
        Bs = [y for y in others if t.f(r, y) == cf(B)]; As = [y for y in others if t.f(r, y) == cf(A)]
        p, v = rng.choice(leaves_in(t, r, X))
        if len(Bs) >= 2: t.piece('8.4.BB', (r, Bs[:2]), (p, [v]))
        if len(As) >= 3: t.piece('8.4.3A', (r, As[:3]), (p, [v]))
        if As and Ls: t.piece('8.4.AL', (r, [X, As[0], Ls[0]]))
        if not Bs:
            assert len(As) == 2 and not Ls
            t.piece('8.4.noB', (As[0], [r]))
        assert len(Bs) == 1 and fx == cf(C)
        if len(As) >= 2: t.piece('8.4.BAA', (r, Bs+As[:2]))
        rest = sum(t.sz(r, y) for y in others if y != Bs[0]); assert rest in (0, 1, 2)
        t.piece('8.4.C', (X, [r] + kids(t, X, r)[:3-rest]))
    assert k <= 3
    th = [x for x in nb if t.sz(r, x) == 3]; As = [x for x in nb if t.sz(r, x) == 2]
    for six, site in ((th[:2], '3'), (As[:3], 'A')):
        if (site == '3' and len(six) == 2) or (site == 'A' and len(six) == 3):
            further = [x for x in nb if x not in six]; assert further
            y = rng.choice(further)
            if t.sz(r, y) == 1: t.piece('8.3.%s.L' % site, (r, six+[y]))
            p, v = rng.choice(leaves_in(t, r, y)); t.piece('8.3.%s.G1' % site, (r, six), (p, [v]))
    G0(t, r, nb, rng, '8.3.G0')
    raise AssertionError('L8 <=3 fell')

def ends_case(t, u, ku, w, kw, rng):
    U = [x for x in t.adj[u] if x != ku]; W = [x for x in t.adj[w] if x != kw]
    E = [(u, U), (w, W)]
    for e, br in E: assert all(t.sz(e, x) <= 6 for x in br) and sum(t.sz(e, x) for x in br) >= 7
    um = set().union(*(t.nodes(u, x) for x in U)); wm = set().union(*(t.nodes(w, x) for x in W))
    assert u != w and not (um & wm) and u not in wm and w not in um and u not in um and w not in wm
    if rng.random() < .5: E.reverse()
    for e, br in E: G0(t, e, br, rng, '53.G0')
    for (e, br), (o, obr) in (E, E[::-1]):
        if all(t.sz(e, x) <= 3 for x in br):
            lv = [(o, x) for x in obr if t.sz(o, x) == 1]
            for x in obr:
                if t.sz(o, x) >= 2: lv += leaves_in(t, o, x)
            p, v = rng.choice(lv); lemma7(t, e, br, p, v, rng)
    (u, U), (w, W) = E
    X = rng.choice([x for x in U if t.sz(u, x) >= 4]); Y = rng.choice([y for y in W if t.sz(w, y) >= 4])
    lemma6(t, u, X, w, Y, rng)
    assert t.f(u, X) == cf(TT) == t.f(w, Y) and t.col[u] == t.col[w]
    for y in W:
        if t.sz(w, y) >= 2: lemma6(t, u, X, w, y, rng); assert t.f(w, y) == cf(TT)
    for x in U:
        if t.sz(u, x) >= 2: lemma6(t, w, Y, u, x, rng); assert t.f(u, x) == cf(TT)
    for e, br in E:
        ls = [x for x in br if t.sz(e, x) == 1]
        if ls: t.piece('53.L', (e, [[x for x in br if t.sz(e, x) == 6][0], ls[0]]))
        if len(br) >= 7: t.piece('53.M7', (e, br[:7]))
    (u, U), (w, W) = sorted(E, key=lambda e: len(e[1]))
    a, b = len(U), len(W); assert 2 <= a <= b <= 6
    z = rng.choice(W)
    if a <= 5: t.piece('53.M%d' % a, (u, U), (z, kids(t, z, w)[:a]))
    assert a == b == 6
    t.piece('53.M6', (u, U), (w, [z]))

def follow(t, rng):
    try:
        cents = [r for r in range(t.n) if all(2*t.sz(r, x) <= t.n for x in t.adj[r])]
        r = rng.choice(cents)
        if all(t.sz(r, x) <= 6 for x in t.adj[r]): lemma8(t, r, rng)
        big = [x for x in t.adj[r] if t.sz(r, x) > 6]; assert big
        def descend(p, v):
            while True:
                k = t.sz(p, v)
                if k == 7: t.piece('5.7', (p, [v]))
                assert k >= 8
                bb = [y for y in kids(t, v, p) if t.sz(v, y) > 6]
                if not bb: return v, p
                p, v = v, rng.choice(bb)
        D = rng.choice(big); u, ku = descend(r, D)
        others = [x for x in t.adj[r] if x != D]
        assert sum(t.sz(r, x) for x in others) >= t.sz(r, D)-1 >= 7
        ob = [x for x in others if t.sz(r, x) > 6]
        if ob: w, kw = descend(r, rng.choice(ob))
        else: w, kw = r, D
        ends_case(t, u, ku, w, kw, rng)
        raise AssertionError('nothing')
    except Found:
        return True

def run(adj, rng):
    perm = list(range(len(adj))); rng.shuffle(perm)
    new = [None]*len(adj)
    for i, ns in enumerate(adj): new[perm[i]] = [perm[j] for j in ns]; rng.shuffle(new[perm[i]])
    try: follow(T(new), rng)
    except AssertionError:
        print('FAIL', adj); raise

SMALL = [L, A, P3, B, C, S, TT]
ALL = [x for k in range(1, 7) for x in trees(k)]

def rand_end(rng):
    r = rng.random()
    if r < .5: return TT*rng.choice([2,2,3,4,5,6,6,7]) + rng.choice(['', '', '', L, A, S])
    if r < .75: return ''.join(rng.choice([L, A, P3, B]) for _ in range(rng.randint(3, 8)))
    if r < .9: return ''.join(rng.choice(SMALL) for _ in range(rng.randint(2, 6)))
    return ''.join(rng.choice(ALL) for _ in range(rng.randint(2, 4)))
def two_ends(rng):
    while True:
        x, y = rand_end(rng), rand_end(rng)
        if size(x) >= 7 and size(y) >= 7: break
    d = rng.choice([1,1,2,2,3,4,5,8]); adj, p = F6_join(x, y, d)
    if d > 1 and rng.random() < .3: attach(adj, rng.randrange(1, d), rng.choice([L, A]))
    return adj
def F6_join(x, y, d):
    adj = [[]]; p = 0
    for i in range(d): adj.append([p]); adj[p].append(len(adj)-1); p = len(adj)-1
    for f in split(x): attach(adj, 0, f)
    for f in split(y): attach(adj, p, f)
    return adj, p
def centre(rng):
    adj = [[]]
    pool = rng.choice([SMALL, ALL, [TT], [TT, A], [TT, L], [S, A, L], [C, B, A, L], [P4, A, L], [P3, B, A, L]])
    for _ in range(rng.randint(2, 9)): attach(adj, 0, rng.choice(pool))
    return adj

def exhaust():   # the L8 lines were run once (850584 and 19410 centres, no failure), then switched off
    rng = random.Random(3)
    def l8(types, maxk):
        n = 0
        for k in range(2, maxk+1):
            for ms in itertools.combinations_with_replacement(types, k):
                if sum(map(size, ms)) < 7: continue
                adj = [[]]
                for f in ms: attach(adj, 0, f)
                try: lemma8(T(adj), 0, rng)
                except Found: pass
                else: raise AssertionError(ms)
                n += 1
        return n
    if 0: print('L8 all', len(ALL), 'types, up to 5 branches', l8(ALL, 5))
    if 0: print('L8', len(SMALL), 'named types, up to 10 branches', l8(SMALL, 10))
    def noG0(ms):
        for k in range(1, len(ms)+1):
            for s in itertools.combinations(ms, k):
                if sum(map(size, s)) == 7 and cf(*s) not in (cf(A+S), cf(B+C)): return False
        return True
    def ends(types, maxtot):
        out = []
        def rec(i, cur, tot):
            if tot >= 7: out.append(cur)
            for j in range(i, len(types)):
                f = types[j]
                if tot+size(f) <= maxtot and noG0(cur+[f]): rec(j, cur+[f], tot+size(f))
        rec(0, [], 0)
        return out
    E = ends(SMALL, 36); E2 = ends(ALL, 13)
    print('G0-free ends: named types', len(E), '; all types to 13 edges', len(E2))
    n = 0
    def pairs():
        for _ in range(100000): yield rng.choice(E), rng.choice(E)
        for _ in range(40000): yield rng.choice(E2), rng.choice(E2+E)
    for x, y in pairs():
        for d in (1, 2):
            adj, p = F6_join(''.join(x), ''.join(y), d)
            t = T(adj)
            for _ in range(2):
                try: ends_case(t, 0, 1, p, p-1 if d > 1 else 0, rng); raise AssertionError('none')
                except Found: pass
                except AssertionError: print('FAIL', x, y, d); raise
            n += 1
    print('pairs of ends x distance', n)
    for k in sorted(HITS): print('  ', k, HITS[k])

if __name__ == '__main__':
    part = sys.argv[1]
    if part == 'list': check_list(); sys.exit()
    N = int(sys.argv[2]) if len(sys.argv) > 2 else 0
    rng = random.Random(int(sys.argv[3]) if len(sys.argv) > 3 else 1)
    cnt = 0
    if part == 'exhaust': exhaust()
    elif part == 'small':
        for n in range(8, N+1):
            for adj in free_trees(n): run(adj, rng); cnt += 1
            print('n', n, 'trees so far', cnt, flush=True)
    else:
        for i in range(N):
            if part == 'random':
                n = rng.randint(8, 150); mode = rng.randrange(3)
                adj = from_parents([rng.randrange(v) if mode == 0 else max(0, v-1-int(rng.expovariate(1.5))) if mode == 1 else rng.randrange(max(1, int(v**.5))) for v in range(1, n)])
            else: adj = rng.choice([two_ends, two_ends, centre])(rng)
            if len(adj) < 8: continue
            run(adj, rng); cnt += 1
    print(part, 'done', cnt, 'failures 0')
    for k in sorted(HITS): print('  ', k, HITS[k])
