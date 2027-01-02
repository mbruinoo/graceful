# Reader B, Theorem N, sections 3 to 5: the prescribed part of the outer opening, laid out on real trees by the rules of theoremN_B.md
# with small constants (L=4, g=2, Lambda=20000, f^2 about 4 Lambda, E=400, h=12). Written from the page; no earlier program opened for it.
# Tested, from places and edges alone:  every place and every sum once;  outside the low part all g apart;  how much of each offered
# range is forbidden;  the counts of (I1) with the exact totals, i.e. (I4) and (I4');  W(t) from its definition;  the count (C).
import random, sys, bisect
import numpy as np
L, g, LAM, E, h = 4, 2, 20000, 400, 12
f = 284; f2 = f*f; P0 = 10*f2; Q0 = 3*L*L
def C2(x): return x*(x-1)//2

class Tree:
    """stretch-level tree, rooted at v=0: par[c], length[c] = stretch from c up to its parent"""
    def __init__(s, n, rnd, kind, dv):
        while 1:
            par = {}; ch = {0: []}
            for c in range(1, n):
                old = list(ch); w = [1 if kind == 'random' else 1+5*len(ch[o])**2 if kind == 'hubs' else 6.0**(-abs(o-c+1)) for o in old]
                if len(ch[0]) >= dv: w[0] = 0
                if not any(w): w = [1 if o else 0 for o in old]
                par[c] = rnd.choices(old, w)[0]; ch[par[c]].append(c); ch[c] = []
            for c in list(ch):                     # no node of degree 2 but v
                if c and len(ch[c]) == 1: new = len(ch); par[new] = c; ch[c].append(new); ch[new] = []
            if len(ch[0]) >= 2: break
        s.par, s.ch, s.n = par, ch, len(ch)
        s.len = {c: rnd.choice([1, 1, 2, 3, 5, 17, 40, rnd.randint(1, 200)]) for c in par}; s.long = set()
    def up(s, c):
        r = [c]
        while c: c = s.par[c]; r.append(c)
        return r[::-1]

class Lay:
    def __init__(s, rnd):
        s.rnd = rnd; s.pl = {}; s.col = {}; s.taken = {}; s.sums = {}; s.edges = []; s.low = set(); s.worst = {}
    def near(s, D, x): return any(y in D for y in range(x-g, x+g+1))
    def ok(s, x, nb): return not s.near(s.taken, x) and not any(s.near(s.sums, x+y) for y in nb)
    def put(s, node, col, x, nb, low=False):
        assert x not in s.taken or s.col[s.taken[x]] != col or not low
        s.pl[node] = x; s.col[node] = col
        s.taken[x] = node
        if low: s.low.add(node)
        for q in nb: s.edge(node, q)
    def edge(s, a, b):
        z = s.pl[a]+s.pl[b]; assert s.col[a] != s.col[b], 'colours'; assert z not in s.sums, ('sum twice', z)
        s.sums[z] = 1; s.edges.append((a, b))
    def pick(s, node, col, lo, hi, nb, kind, parity=None):
        """a free place in [lo,hi), at random; nb = neighbours already placed"""
        lo, hi = int(lo)+1, int(hi); ys = [s.pl[q] for q in nb]; bad = tot = 0
        xs = range(lo, hi) if hi-lo < 400 else [s.rnd.randrange(lo, hi) for _ in range(400)]
        good = [x for x in xs if s.ok(x, ys)]
        s.worst[kind] = max(s.worst.get(kind, 0), 1-len(good)/max(1, len(xs)))
        if parity is not None: good = [x for x in good if x % 2 == parity]
        assert good, ('no room', kind, lo, hi)
        s.put(node, col, s.rnd.choice(good), nb)

def node_on(t, c, i):                              # node at distance i from the parent's end on the stretch of c
    return ('p', t.par[c]) if i == 0 else ('p', c) if i == t.len[c] else ('s', c, i)
def way(t, c, start=0):                            # nodes from v to the principal node c
    out = [('p', 0)]
    for q in t.up(c)[1:]: out += [node_on(t, q, i) for i in range(1, t.len[q]+1)]
    return out

def squares_arms():                                # the two arms that leave place 0 of X, as lists of (list, place)
    A = {}
    for r in range(f):
        for b in (r*r-r if r else 0, r*r+r+1 if r else 1):
            for i in range(2*r+1):
                x, y = ('X', b+i), ('Y', r*r+(i+r) % (2*r+1)); A.setdefault(x, []).append(y); A.setdefault(y, []).append(x)
    arms = []
    for first in A['X', 0]:
        prev, cur, a = ('X', 0), first, [first]
        while len(A[cur]) == 2: prev, cur = cur, [w for w in A[cur] if w != prev][0]; a.append(cur)
        arms.append(a)
    assert sorted(x[1]+y[1] for x in A if x[0] == 'X' for y in A[x]) == list(range(2*f2))
    return arms
ARMS = squares_arms()

def build(rnd, n, kind, start, regime, dv):
    t = Tree(n, rnd, kind, dv); s = Lay(rnd)
    kids = [c for c in t.par]
    deep = lambda c: rnd.randint(7*f2+2000, 7*f2+9000) if start == 'B' else rnd.randint(4000, 9000)
    for c in kids:
        if rnd.random() < .12: t.long.add(c)
    first = rnd.choice(t.ch[0]); second = rnd.choice([c for c in t.ch[0] if c != first])
    def down(c):                                   # a way down from c to a node, ending in a long stretch
        r = [c]
        while t.ch[r[-1]] and rnd.random() < .5: r.append(rnd.choice(t.ch[r[-1]]))
        return r
    if start == 'A':                               # x = v, or a branch node two stretches below
        x = 0
        if t.ch[first] and rnd.random() < .6: x = first
        a, b = rnd.sample(t.ch[x], 2); a, b = down(a), down(b)
        for c in a+b: t.long.discard(c)
        t.long.discard(x); t.long |= {a[-1], b[-1]}
    else:
        a = down(first)
        for c in a: t.long.discard(c)
        t.long.add(a[-1]); b = None; x = None; t.long.discard(second)
    for c in t.long: t.len[c] = deep(c)
    depth = {0: 0}
    for c in kids: depth[c] = depth[t.par[c]]+t.len[c]      # parents have smaller numbers
    inner = set(); cut = None
    if regime == 1:                                # inner piece: the part below a long stretch at the end of the way, below it nothing long
        cut = a[-1]; st = [cut]
        while st: c = st.pop(); inner.add(c); st += t.ch[c]
        t.long -= inner-{cut}
        for c in inner-{cut}:
            if t.len[c] > 200: t.len[c] = 7
    lowend = {}                                    # stretch c -> how many of its edges are in the low part (from the parent's end)
    flip = 0
    def colour(nd): dep = depth[nd[1]] if nd[0] == 'p' else depth[t.par[nd[1]]]+nd[2]; return 'XY'[(dep+flip) % 2]
    def mark(nd):
        if nd[0] == 's': lowend[nd[1]] = max(lowend.get(nd[1], 0), nd[2])
        else: lowend[nd[1]] = t.len.get(nd[1], 0)
    def climb(prev, it):
        cur = prev
        while s.pl[cur] < P0-f2//L:
            nd = next(it); s.pick(nd, colour(nd), s.pl[cur]+f2//L-f2//(8*L), s.pl[cur]+f2//L, [cur], 'climb'); s.low.add(nd); mark(nd); cur = nd
        return cur
    if start == 'A':
        W = way(t, x); d = len(W)-1; flip = d % 2; assert d <= 6*f2
        for i, nd in enumerate(W): s.put(nd, colour(nd), i//2, [W[i-1]] if i else [], True); mark(nd)
        p = d//2; fy = p+d % 2; assert colour(('p', x)) == 'X' and s.pl['p', x] == p
        its = []
        for arm, c in zip(ARMS, (a, b)):
            it = iter(way(t, c[-1])[d+1:]); prev = ('p', x)
            for q, j in arm: nd = next(it); s.put(nd, q, j+(p if q == 'X' else fy), [prev], True); mark(nd); prev = nd; assert colour(nd) == q
            its.append((prev, it))
        for prev, it in its: climb(prev, it)
        topsum = d+2*f2; t0 = p+f2; zq = f-1
    else:
        W = iter(way(t, a[-1])); z = rnd.randint(6*f2, 7*f2); prev = None
        for i in range(z+1): nd = next(W); s.put(nd, colour(nd), i//2, [prev] if prev else [], True); mark(nd); prev = nd
        u = node_on(t, second, 1); s.put(u, 'Y', z, [('p', 0)], True); mark(u)
        nd = next(W); e0 = s.pl[prev]; s.pick(nd, colour(nd), e0+2*f2+2, e0+2.1*f2, [prev], 'jump'); s.low.add(nd); mark(nd)
        climb(nd, W); topsum = z+1+2*f2; t0 = z//2+1+f2; zq = f
    # principal nodes: breadth first, the low part is number 0
    lowp = [nd[1] for nd in s.low if nd[0] == 'p']; hang = []
    for c in kids:
        if c in inner and c != cut: continue
        if ('p', c) in s.low: continue
        if t.par[c] in lowp or lowend.get(c): hang.append(c)
    hang = [c for c in hang if c != cut]
    num = []; i = j = 0; coord = {}; queue = [(0, hang)]; qi = 0; order = []
    while qi < len(queue):
        ip, cs = queue[qi]; qi += 1
        for c in cs:
            sub = [q for q in t.ch[c] if q != cut]
            if sub: i += 1; coord[c] = 2*LAM*i; queue.append((i, sub))
            else: j += 1; coord[c] = LAM*(2*ip+2*j+1); last = c
            order.append(c)
    hi = [c for c in order if not [q for q in t.ch[c] if q != cut]]; moved = None
    mO = len(order)+len(lowp); Tp = 32*LAM*mO; T = P0+Tp
    if regime == 1 and hi: moved = hi[-1]; coord[moved] = 10*LAM*mO
    top = lambda c: ('p', t.par[c]) if not lowend.get(c) else node_on(t, c, lowend[c])
    rest = lambda c: t.len[c]-lowend.get(c, 0)
    for c in sorted((c for c in order if c != moved), key=lambda c: coord[c]):
        nb = [top(c)] if rest(c) == 1 else []
        s.pick(('p', c), colour(('p', c)), P0+coord[c], P0+coord[c]+LAM//8, nb, 'principal')
    outer = [('p', c) for c in range(t.n) if c not in inner or False]
    outer = [q for q in outer if q in s.pl or q[1] == moved]
    degree = {q: len(t.ch[q[1]])+(q[1] != 0) for q in outer}
    Del = sum(2-degree[q] for q in outer if colour(q) == 'X')
    S = sum((2-degree[q])*s.pl[q] for q in outer if q in s.pl)
    tried = 0
    if regime == 1:
        if moved is None: return None
        base = S+P0+coord[moved]; k = 5
        while k*(k-1)+C2(Del) < base: k += 3
        while 1:                                   # candidates for k; a conflict passes to the next one
            x_ = k*(k-1)+C2(Del)-S; tried += 1
            if s.ok(x_, [s.pl[top(moved)]] if rest(moved) == 1 else []): break
            k += 3
        assert x_ <= P0+11*LAM*mO, ('excess', x_-P0, LAM*mO)
        s.put(('p', moved), colour(('p', moved)), x_, [top(moved)] if rest(moved) == 1 else []); S += x_; ys = None
    else:
        k = 5
        while S-(k+3)*(k+2)-C2(Del) >= S*.55: k += 3
        ys = S-k*(k-1)-C2(Del)
    # stretches, by increasing coordinate
    inc = []                                       # incidences: (node reached, colour, name)
    anchors = []; ends = {}
    def I(q, j): return P0+(1+j/L)*q, P0+(1+(j+.5)/L)*q
    Em = E*mO
    def side(c, q, nd0, ln, conn, which):          # one step into each I_j, then the anchor
        prev = nd0; i = 0; n_ = 0
        for jj in range(L*L+1):
            lo, up = I(q, jj)
            if up >= T: break
            n_ += 1; i = lowend.get(c, 0)+n_ if which == 'up' else t.len[c]-n_
            nd = ('s', c, i); s.pick(nd, colour(nd), lo, up, [prev], 'inner'); prev = nd
        n_ += 1; i = lowend.get(c, 0)+n_ if which == 'up' else t.len[c]-n_
        nd = ('s', c, i); s.pick(nd, colour(nd), T, T+Em, [prev], 'anchor'); return nd, n_
    todo = []
    for c in sorted(order, key=lambda c: s.pl['p', c]):
        q = s.pl['p', c]-P0; r = rest(c)
        if r == 1: continue
        if c not in t.long and r <= Q0:
            lo, up = I(q, 0); w = (up-lo)/(r-1); prev = top(c)
            for i in range(1, r):
                nd = ('s', c, lowend.get(c, 0)+i); nb = [prev]+([('p', c)] if i == r-1 else [])
                s.pick(nd, colour(nd), lo+(i-1)*w, lo+i*w, nb, 'inner'); prev = nd
            continue
        A1, n1_ = side(c, q, top(c), r, 0, 'up'); A2, n2_ = side(c, q, ('p', c), r, 0, 'down')
        if c in t.long: inc += [(A1, +1), (A2, -1)]
        else: todo.append((c, A1[2], A2[2]))
    if regime == 1:
        nd = ('s', cut, lowend.get(cut, 0)+1); s.pick(nd, colour(nd), T, T+Em, [top(cut)], 'anchor'); inc.append((nd, 1))
    for c, i1, i2 in todo:                         # middles, distance from the nearer anchor = band
        m_ = [(min(i-i1, i2-i), i) for i in range(i1+1, i2)]
        for b_, i in sorted(m_):
            nb = [('s', c, q) for q in (i-1, i+1) if ('s', c, q) in s.pl]; nd = ('s', c, i)
            s.pick(nd, colour(nd), T+b_*Em, T+(b_+1)*Em, nb, 'band')
    s0 = (len(inc)+(regime == 1))//2
    # the special edge, and the continuations
    spec = None
    if regime == 2:
        cs = [q for q in inc if q[1] == -1]; q = rnd.choice(cs); inc.remove(q); nd, dr = q
        if colour(nd) == 'Y': n2 = ('s', nd[1], nd[2]-1); s.pick(n2, 'X', T+Em, T+2*Em, [nd], 'band'); nd = n2
        spec = nd; z = s.pl[nd]+ys; assert ys > 0 and z not in s.sums; s.sums[z] = 1
        sg = -(-ys//(2*h)); step = [(T+i*sg, T+i*sg+sg//10) for i in range(1, h+2)]; Ju = 12*k; F = step[-1][1]+Ju
        assert s.pl[nd] <= 2*T
    else:
        K = 9; step = [(T+i*K*Em, T+(i*K+1)*Em) for i in range(1, h+2)]; Ju = 12*k; F = step[-1][1]+Ju
    kp = k-s0; U = F+kp; V = F-Del-s0+1; fin = []
    assert kp > 0
    for rank in range(h+1):                        # step by step
        for a_, (nd, dr) in enumerate(inc):
            if rank == h and colour(nd) == 'Y': continue        # the next node is a mark on X
            n2 = ('s', nd[1], nd[2]+dr); s.pick(n2, colour(n2), *step[rank], [nd], 'window' if regime == 2 else 'bands K'); inc[a_] = (n2, dr)
    for nd, dr in inc:
        n2 = ('s', nd[1], nd[2]+dr); assert colour(n2) == 'X'
        s.pick(n2, 'X', U-1.6*k, U-1.3*k, [nd], 'mark'); fin.append(n2)
    # ---------------- tests
    px = sorted(s.pl[q] for q in s.pl if s.col[q] == 'X'); py = sorted(s.pl[q] for q in s.pl if s.col[q] == 'Y')
    assert len(set(px)) == len(px) and len(set(py)) == len(py)
    hi_ = sorted(s.pl[q] for q in s.pl if q not in s.low); assert min(b-a for a, b in zip(hi_, hi_[1:])) > g
    sm = np.array(sorted(s.sums), dtype=np.int64); big = sm[sm >= P0]; assert (np.diff(big) > g).all()
    px = np.array(px, dtype=np.int64); py = np.array(py, dtype=np.int64); M = U+V-k
    assert px[-1] < F and py[-1] < V and sm[-1] < M and (ys is None or F >= (s.pl[spec]+ys)/2)
    bX, bY, bZ = F-len(px), V-len(py), M-len(sm); assert bX == bY and bZ == 2*bX, (bX, bY, bZ)
    marks = []; x_ = U-1; P = set(px.tolist())
    while len(marks) < 2*kp:
        if x_ not in P: marks.append(x_)
        x_ -= 1
    allp = set(marks) | {s.pl[q] for q in fin}; assert allp == set(range(U-2*k+1, U))
    assert 2*(C2(U)-int(px.sum()))+2*(C2(V)-int(py.sum()))-sum(marks) == C2(M)-int(sm.sum()), 'I1'
    pl = np.sort(np.concatenate([px, py])); cp, cs_ = np.cumsum(pl), np.cumsum(sm)
    def Wd(t):
        a_, b_ = np.searchsorted(pl, t), np.searchsorted(sm, 2*t)
        return t-2*(a_*t-(cp[a_-1] if a_ else 0))+(b_*2*t-(cs_[b_-1] if b_ else 0))
    grid = np.unique(np.concatenate([np.linspace(t0, P0, 300), np.linspace(P0, T, 600), np.linspace(T, F, 300)]).astype(np.int64))
    WW = [int(Wd(int(t_))) for t_ in grid]; w0 = max(1, WW[0])**.5
    cnt = max(abs(int(np.searchsorted(px, t_))-int(np.searchsorted(py, t_)))+abs(int(np.searchsorted(sm, 2*t_))-int(np.searchsorted(pl, t_))) for t_ in grid)
    lowW = min(w/f2 for w, t_ in zip(WW, grid) if t_ <= P0)
    # from T on: W = S-place-term (I), or S-2t+e and then S-y* (II), less at most half the length of each straddling edge, and k for a mark
    half = max([Em, Ju+2*k+step[-1][1]-step[-2][0], step[1][1]-T])
    after = 0
    for w, t_ in zip(WW, grid):
        if t_ >= T:
            loss = (S if regime == 1 else max(S-2*t_+s.pl[spec], S-ys))-w
            assert 0 <= loss <= 3*mO*Em+(2*s0+1)*(half/2+2*k), loss
            after = max(after, loss/((2*s0+1)*half/2))
    return dict(mO=mO, s0=s0, k=k, w0=abs(w0-zq)/zq, low=lowW, after=after, cnt=cnt, worst=s.worst, tried=tried, nodes=len(s.pl))

if __name__ == '__main__':
    rnd = random.Random(int(sys.argv[1]) if len(sys.argv) > 1 else 1); reps = int(sys.argv[2]) if len(sys.argv) > 2 else 3
    tot = {}; done = 0
    for regime in (1, 2):
        for start in 'AB':
            R = []
            for kind in ('random', 'hubs', 'deep'):
                got = 0
                while got < reps:
                    r = build(rnd, rnd.choice([14, 40, 90]), kind, start, regime, rnd.choice([2, 2, 3, 12]))
                    if r: got += 1; R.append(r)
            for r in R:
                for q, x in r['worst'].items(): tot[q] = max(tot.get(q, 0), x)
            done += len(R)
            print('regime %d, start %s: %d trees, m_O %d..%d, connections %d..%d; |w(b0)/q0-1| <= %.3f; least W/f^2 to P0 %.2f; W from T on: cost of straddling edges <= %.2f of (edges)*(half the longest); (C) <= %d; k tried <= %d' % (
                regime, start, len(R), min(r['mO'] for r in R), max(r['mO'] for r in R), min(r['s0'] for r in R), max(r['s0'] for r in R), max(r['w0'] for r in R),
                min(r['low'] for r in R), max(r['after'] for r in R), max(r['cnt'] for r in R), max(r['tried'] for r in R)), flush=True)
    print('largest share of an offered range that was forbidden:', {q: round(x, 3) for q, x in sorted(tot.items())})
    print('outer_rules.py:', done, 'trees: places and sums once, spacing, (I1) exact: pass')
