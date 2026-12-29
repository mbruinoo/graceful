#!/usr/bin/env python3
"""Reader B's check of long_arms_8_B_29dec.md, written from that file.
  rough N SEED [control]  -- section 2 at the theorem's sizes: the sets G exactly, the bound, labellings rebuilt and re-checked,
                             then the end places of section 3 with rounded cuts and random colour differences.
  real H N SEED [control] -- whole trees (smaller sizes): words, pieces labelled, stacked, tested from the definition.
"""
import sys, random, subprocess, os
from fractions import Fraction as Q

# ---------- interval sets ----------
def norm(s):
    out = []
    for a, b in sorted((a, b) for a, b in s if a <= b):
        if out and a <= out[-1][1]: out[-1][1] = max(out[-1][1], b)
        else: out.append([a, b])
    return out
def cap(s, t):
    out = []; i = j = 0
    while i < len(s) and j < len(t):
        a = max(s[i][0], t[j][0]); b = min(s[i][1], t[j][1])
        if a <= b: out.append([a, b])
        if s[i][1] < t[j][1]: i += 1
        else: j += 1
    return out
shift = lambda s, c: [[a + c, b + c] for a, b in s]
refl = lambda s, c: [[c - b, c - a] for a, b in reversed(s)]     # x = c - z
meas = lambda s: sum(b - a for a, b in s)
has = lambda s, x: any(a <= x <= b for a, b in s)

# ---------- branches ----------
class Br:
    def __init__(s, size=None, R=None, kids=None):
        s.kids = kids; s.R = R; s.s = size
    @property
    def size(s): return s.s if not s.kids else s.R + s.kids[0].size + s.kids[1].size
    @property
    def height(s): return 0 if not s.kids else 1 + max(k.height for k in s.kids)
def walk(N):
    yield N
    for k in N.kids or []: yield from walk(k)

def prepare(T, mu):
    """m(N), G(N), Fr(N) as in 2.2-2.5"""
    def down(N, above):
        N.m = mu + above
        for k in N.kids or []: down(k, above + N.R)
    down(T, 0)
    def up(N):
        m = N.m; s = N.size
        if not N.kids:
            N.G = norm([[m, Q(s - m, 2)], [Q(s + m, 2), s - m], [s, s]]) if s > 3 * m else [[s, s]]
            N.Fr = norm([[m, s - m]])
            return
        for k in N.kids: up(k)
        G = []
        for P, F in (N.kids, N.kids[::-1]):
            w = N.R
            # F above: z = t+w, x = |P|+w-t = |P|+2w-z
            G += cap(shift(P.G, w), refl(F.Fr, P.size + 2 * w))
            # F below: z = |F|+t+w, x = |F|-t = 2|F|+w-z
            G += cap(shift(P.G, F.size + w), refl(F.Fr, 2 * F.size + w))
        N.G = norm(G)
        N.Fr = cap(shift(N.G, -Q(N.R, 2)), [[0, s]])
    up(T)

class Blk:
    def __init__(s, br, kind, lam, part=None):
        s.br, s.kind, s.lam, s.part = br, kind, lam, part   # kind 'j' junction, 'p' piece
# an edge is [end, end]; an end is dict(b=block, name='j'|'first'|'last', type='pin0'|'pin1'|'free', off=offset in block)
def E(b, name, typ, off): return dict(b=b, name=name, type=typ, off=off)

def root_end(N, A, typ, off):
    # end stretch: the root is the first spine node of its word; parent stretch: the last
    return E(A, 'last' if N.kids else 'first', typ, off)

def build(N, z, rng):
    """N with root on top at z: (order, edges of the boundaries, root block)"""
    if not N.kids:
        s = N.size
        if z == s:
            A = Blk(N, 'p', Q(s), 'all'); return [A], [], A
        t = z; A = Blk(N, 'p', Q(t), 'A'); B = Blk(N, 'p', Q(s - t), 'B')
        if t > Q(s, 2): e = [E(A, 'last', 'free', 2 * t - s), E(B, 'first', 'pin1', s - t)]
        else:
            assert t < Q(s, 2)
            e = [E(A, 'last', 'pin0', 0), E(B, 'first', 'free', t)]
        return [A, B], [e], A
    w = N.R
    ch = []
    for P, F in (N.kids, N.kids[::-1]):
        for above in (True, False):
            t = z - w if above else z - F.size - w
            x = P.size + w - t if above else F.size - t
            if has(P.G, t) and has(F.Fr, x): ch.append((P, F, above, t, x))
    assert ch, "z in G(N) but no row"
    P, F, above, t, x = rng.choice(ch)
    po, pe, A = build(P, t, rng)
    if F.kids:
        fo, fe, FA = build(F, x + Q(F.R, 2), rng)
        fpos = positions(fo); froot = E(FA, 'last', 'free', x - fpos[id(FA)])
        assert froot['off'] == Q(F.R, 2)
    else:
        FA = Blk(F, 'p', Q(F.size), 'all'); fo, fe = [FA], []; froot = E(FA, 'first', 'free', x)
    u = Blk(N, 'j', Q(0)); R = Blk(N, 'p', Q(w), 'R')
    i = po.index(A)
    crossing = [e for e in pe if (po.index(e[0]['b']) <= i) != (po.index(e[1]['b']) <= i)]
    order = po[:i + 1] + [u, R] + po[i + 1:]
    e1 = [root_end(P, A, 'pin1', A.lam), E(u, 'j', 'pin0', 0)]
    e2 = [E(u, 'j', 'pin0', 0), E(R, 'first', 'pin0', 0)]
    edges = pe[:i] + [e1, e2] + pe[i:]          # P's boundary above A is now the boundary above R
    link = [E(u, 'j', 'pin0', 0), froot]
    if above: edges = edges + [link] + fe; order = order + fo
    else:     edges = fe + [link] + edges; order = fo + order
    pos = positions(order)
    for k, e in enumerate(edges):
        if any(e is c for c in crossing):
            f = [j for j in (0, 1) if e[j]['type'] == 'free']; assert f, "(a) broken in P"
            j = f[0]; bd = pos[id(order[k])] + order[k].lam
            need = 2 * bd - (pos[id(e[1 - j]['b'])] + e[1 - j]['off']) - pos[id(e[j]['b'])]
            assert abs(need - e[j]['off']) == w, "repair is not by w"
            e[j]['off'] = need
    return order, edges, R

def positions(order):
    p = {}; x = Q(0)
    for b in order: p[id(b)] = x; x += b.lam
    return p

def verify(T, order, edges, A, z, mu):
    pos = positions(order); idx = {id(b): i for i, b in enumerate(order)}
    assert len(edges) == len(order) - 1 and sum(b.lam for b in order) == T.size
    assert pos[id(A)] + A.lam == z
    seen = {}
    for k, e in enumerate(edges):
        bd = pos[id(order[k])] + order[k].lam
        i, j = idx[id(e[0]['b'])], idx[id(e[1]['b'])]
        assert (i <= k) != (j <= k), "edge does not cross its boundary"
        pts = []
        for d in e:
            b = d['b']
            if d['type'] == 'free': assert b.kind == 'p' and T.m <= d['off'] <= b.lam - T.m, "(d)"
            elif b.kind == 'p': assert d['off'] == (0 if d['type'] == 'pin0' else b.lam), "rim"
            else: assert d['off'] == 0
            pts.append(pos[id(b)] + d['off'])
            if b.kind == 'p':
                assert d['name'] not in seen.setdefault(id(b), {}); seen[id(b)][d['name']] = d['type']
        assert pts[0] + pts[1] == 2 * bd, "not halfway"
        if all(d['type'] != 'free' for d in e):
            assert 'j' in (e[0]['b'].kind, e[1]['b'].kind) and abs(i - j) == 1, "(b)"
    iA = idx[id(A)]
    for e in edges:
        if (idx[id(e[0]['b'])] <= iA) != (idx[id(e[1]['b'])] <= iA):
            assert any(d['type'] == 'free' for d in e), "(a)"
    seen.setdefault(id(A), {})['last' if T.kids else 'first'] = 'pin1'
    for b in order:
        if b.kind == 'p':
            assert b.lam >= mu
            t = sorted(seen.get(id(b), {}).values())
            assert t.count('free') <= 1 and t not in (['pin0', 'pin0'], ['pin1', 'pin1']), "(c)"
    return seen

# ---------- section 3 on counts ----------
def ends_of(order, edges):
    d = {}
    for k, e in enumerate(edges):
        for j in (0, 1):
            if e[j]['b'].kind == 'p': d.setdefault(id(e[j]['b']), {})[e[j]['name']] = e[j]['type']
    return d

def choose(order, edges, count, root_block):
    """count[id(b)] = (nodes of colour 0, nodes of colour 1); end colours in col[(id(b),name)].
       Returns the places the file prescribes, keyed (id(b), name), and the smallest q, depth of a free end."""
    idx = {id(b): i for i, b in enumerate(order)}
    below = [(0, 0)]
    for b in order: below.append((below[-1][0] + count[id(b)][0], below[-1][1] + count[id(b)][1]))
    return idx, below

def places(order, edges, count, col, noD=False):
    idx, below = choose(order, edges, count, None)
    pl = {}; worst = [10**30, 10**30]
    size = lambda b, c: count[id(b)][c]
    def put(b, name, v): assert (id(b), name) not in pl; pl[(id(b), name)] = v
    for k, e in enumerate(edges):
        M = sum(below[k + 1])
        types = [d['type'] for d in e]
        if 'free' not in types:
            j, z = (e[0], e[1]) if e[0]['b'].kind == 'j' else (e[1], e[0])
            put(j['b'], 'j', 0) if (id(j['b']), 'j') not in pl else None
            c = col[(id(z['b']), z['name'])]
            put(z['b'], z['name'], 0 if z['type'] == 'pin0' else size(z['b'], c) - 1)
            vals = [(j['b'], 'j'), (z['b'], z['name'])]
        else:
            f = types.index('free'); x, y = e[1 - f], e[f]
            cx = col[(id(x['b']), x['name'])]; cy = col[(id(y['b']), y['name'])]
            if x['b'].kind == 'j': px = 0; pl[(id(x['b']), 'j')] = 0
            else:
                px = 1 if x['type'] == 'pin0' else size(x['b'], cx) - 2
                put(x['b'], x['name'], px)
            fx = below[idx[id(x['b'])]][cx] + px
            if noD:   # control: pretend the colours are balanced below every block
                fx = sum(below[idx[id(x['b'])]]) // 2 + px
                q = M - 1 - fx - sum(below[idx[id(y['b'])]]) // 2
            else: q = M - 1 - fx - below[idx[id(y['b'])]][cy]
            put(y['b'], y['name'], q)
    return pl, idx, below

def unused(order, edges, pl, count, col, ends):
    for b in order:
        if b.kind != 'p': continue
        got = ends.get(id(b), {})
        for name, other in (('first', 'last'), ('last', 'first')):
            if (id(b), name) not in pl and name not in got:
                t = got.get(other); c = col[(id(b), name)]
                assert t is not None
                pl[(id(b), name)] = count[id(b)][c] - 2 if t == 'pin0' else 1

def meets_D(b, pl, count, col):
    p, q = pl[(id(b), 'first')], pl[(id(b), 'last')]
    cp, cq = col[(id(b), 'first')], col[(id(b), 'last')]
    A, B = count[id(b)][cp], count[id(b)][cq]
    if not (0 <= p < A and 0 <= q < B): return False
    ok = lambda x, y: min(x, y) <= 4 and (min(x, y) > 0 or max(x, y) >= 5) and (cp != cq or x != y)
    return ok(p, q) or ok(A - 1 - p, B - 1 - q)

# ---------- shapes ----------
def shape(H, rng, parent, wsize, esize):
    w = wsize(parent)
    def br(h, w_above):
        if h == 0: return Br(size=esize())
        R = wsize(w_above)
        h2 = rng.randrange(h)
        k = [br(h - 1, R), br(h2, R)]; rng.shuffle(k)
        return Br(R=R, kids=k)
    R = wsize(None)
    k = [br(H - 1, R), br(rng.randrange(H), R)]; rng.shuffle(k)
    return Br(R=R, kids=k)

def balance(T, rng, ratio):
    for _ in range(200):
        bad = False
        for N in walk(T):
            if not N.kids: continue
            a, b = sorted(N.kids, key=lambda k: k.size)
            if b.size > ratio * a.size:
                bad = True
                f = Q(b.size, a.size) / Q(rng.randint(10, int(10 * ratio) - 2), 10)
                for M in walk(a):
                    if not M.kids: M.s = int(M.s * f) + 1
        if not bad: return True
    return False

def rough(ntree, seed, control):
    rng = random.Random(seed); done = lab = cuts = 0; fail = 0; badbound = 0; minq = minc = 10**30; worstfrac = 0
    for it in range(ntree):
        H = 1 + it % 4; e = rng.choice([1, 5, 50])
        base = 2**H * (320 * e + 1200)
        wsize = lambda above: base + rng.randrange(base) if above is None else above * 8 + rng.randrange(above)
        T = shape(H, rng, None, wsize, lambda: 1)
        W = max(N.R for N in walk(T) if N.kids); wmin = min(N.R for N in walk(T) if N.kids)
        ell = 100 * 8**H * W
        for N in walk(T):
            if not N.kids: N.s = ell + rng.randrange(ell)
        if not balance(T, rng, 2.9): continue
        if control == 'lopsided':
            a, b = sorted(T.kids, key=lambda k: k.size)
            for M in walk(b):
                if not M.kids: M.s *= 12
        mu = Q(wmin, 20); prepare(T, mu); done += 1
        for N in walk(T):
            miss = N.size - meas(N.G); bound = 8**(N.height + 1) * W - 3 * W
            worstfrac = max(worstfrac, float(miss / bound))
            if miss > bound: badbound += 1
        if control == 'lopsided': continue
        pts = [x for iv in T.G for x in iv]
        zs = rng.sample(pts, min(8, len(pts)))
        for _ in range(8):
            a, b = rng.choice(T.G); zs.append(a + (b - a) * Q(rng.randint(0, 1000), 1000))
        for z in zs:
            order, edges, A = build(T, z, rng)
            verify(T, order, edges, A, z, mu); lab += 1
            count = {}; col = {}; cut = {}
            for b in order:
                if b.kind == 'j':
                    c = rng.randrange(2); count[id(b)] = (1 - c, c); col[(id(b), 'j')] = c
                    continue
                if b.part in ('A', 'B'):
                    s = b.br.size; t = b.lam if b.part == 'A' else s - b.lam
                    if b.br not in cut: cut[b.br] = round(t) + rng.randint(-1, 1)
                    n = cut[b.br] if b.part == 'A' else s - cut[b.br]
                else: n = int(b.lam)
                assert abs(n - b.lam) <= 2
                d = rng.choice([-2 * e, 2 * e, rng.randint(-2 * e, 2 * e)])
                if (n - d) % 2: d += -1 if d > 0 else 1
                if control == 'onecolour': d = n - 2 * (n // 3)
                count[id(b)] = ((n + d) // 2, (n - d) // 2)
                col[(id(b), 'first')] = rng.randrange(2); col[(id(b), 'last')] = rng.randrange(2)
            pl, idx, below = places(order, edges, count, col)
            unused(order, edges, pl, count, col, ends_of(order, edges))
            for ed in edges:
                for d in ed:
                    if d['type'] == 'free':
                        q = pl[(id(d['b']), d['name'])]; c = count[id(d['b'])][col[(id(d['b']), d['name'])]]
                        cuts += 1; minq = min(minq, q); minc = min(minc, c - 1 - q)
                        if q < 8 or c - 1 - q < 7: fail += 1
            for b in order:
                if b.kind == 'p' and not meets_D(b, pl, count, col):
                    fail += 1
    print(f"rough seed={seed} control={control}: {done} trees, {lab} rough labellings built and re-checked, {cuts} free ends, "
          f"smallest place {minq if cuts else '-'} depth {minc if cuts else '-'}; failures {fail}; "
          f"bound 8^(h+1)W-3W broken {badbound} times (largest miss/bound {worstfrac:.3f})")

# ---------- whole trees ----------
def nodes(w): return sum(c + 1 for c in w)
def word(n, e, rng, side_start=0):
    """letters 0..3, at least n nodes, section 5 (conditions of the theorem)"""
    OWN = (1, 1, 2, 3); OTH = (0, 1, 1, 1)
    w = []; diff = 0; total = 0
    while total < n:
        for _ in range(100):
            c = rng.randrange(4); sg = 1 if len(w) % 2 == 0 else -1
            nd = diff + sg * (OWN[c] - OTH[c])
            if abs(nd) > e or w[-2:] + [c] == [0, 0, 0]: continue
            t = w[-14:] + [c]
            if len(t) == 15 and (all(x in (1, 3) for x in t) or all(x in (0, 2) and x != y for x, y in zip(t, t[1:])) and t[-1] in (0, 2)): continue
            break
        else:                                   # stuck: take three letters back
            for _ in range(min(3, len(w))):
                c = w.pop(); diff -= (1 if len(w) % 2 == 0 else -1) * (OWN[c] - OTH[c]); total -= c + 1
            continue
        w.append(c); diff = nd; total += c + 1
    return w

def piece_graph(w):
    """nodes in the order of lib.h: each letter: spine node, then what it carries"""
    edges = []; side = []; spine = []; n = 0; s = 0
    for c in w:
        v = n; n += 1; side.append(s)
        if spine: edges.append((spine[-1], v))
        spine.append(v)
        if c:
            m = n; n += 1; side.append(1 - s); edges.append((v, m))
            for k in range(1, c): edges.append((m, n)); n += 1; side.append(s)
        s ^= 1
    return n, edges, side, spine[0], spine[-1]

ORACLE = None
def oracle(w, p, q):
    global ORACLE
    if ORACLE is None:
        ORACLE = subprocess.Popen([os.environ.get('ORACLE', './oracle')], stdin=subprocess.PIPE, stdout=subprocess.PIPE, text=True)
    ORACLE.stdin.write(f"{''.join(map(str, w))} {p} {q}\n"); ORACLE.stdin.flush()
    r = ORACLE.stdout.readline().split()
    return None if r[0] == 'FAIL' else [int(x) for x in r]

def is_alpha(n, edges, colour, pl):
    for c in (0, 1):
        v = sorted(pl[i] for i in range(n) if colour[i] == c)
        if v != list(range(len(v))): return False
    return len(edges) == n - 1 and sorted(pl[a] + pl[b] for a, b in edges) == list(range(n - 1))

def real(H, ntree, seed, control):
    rng = random.Random(seed); good = bad = nofit = nolab = 0; biggest = 0
    for it in range(ntree):
        e = 2 if H == 1 else 1
        K = 4 * 2**H - 2; mu = 8 * K + 2 * K * (2 * e + 1) + 20       # section 3's demand; conditions 1 and 4 relaxed
        w0 = 20 * mu
        fac = 8 if H == 1 else 3
        wsize = lambda above: w0 + rng.randrange(50) if above is None else above * fac + rng.randrange(50)
        T = shape(H, rng, None, wsize, lambda: 1)
        W = max(N.R for N in walk(T) if N.kids)
        ell = (14 if H == 1 else 7) * W
        for N in walk(T):
            if not N.kids: N.s = ell + rng.randrange(ell // 2)
        balance(T, rng, 2.2)
        # words fix the sizes exactly
        for N in walk(T):
            if not N.kids: N.word = word(N.s, e, rng); N.s = nodes(N.word)
            else: N.word = word(N.R, e, rng); N.R = nodes(N.word)
        wmin = min(N.R for N in walk(T) if N.kids)
        prepare(T, Q(wmin, 20)); assert Q(wmin, 20) >= mu
        if not T.G: nofit += 1; continue
        a, b = rng.choice(T.G); z = a + (b - a) * Q(rng.randint(0, 100), 100)
        order, edges, A = build(T, z, rng); verify(T, order, edges, A, z, Q(wmin, 20))
        # real blocks
        info = {}
        for b in order:
            if b.kind == 'j': continue
            if b.part in ('A', 'B'):
                wd = b.br.word; t = b.lam if b.part == 'A' else b.br.size - b.lam
                pref = [0]
                for c in wd: pref.append(pref[-1] + c + 1)
                k = min(range(len(pref)), key=lambda i: abs(pref[i] - t))
                info[id(b)] = wd[:k] if b.part == 'A' else wd[k:]
            else: info[id(b)] = b.br.word
        # the tree itself
        n = 0; tedges = []; blocknodes = {}; endnode = {}; graph = {}
        for b in order:
            if b.kind == 'j':
                blocknodes[id(b)] = range(n, n + 1); endnode[(id(b), 'j')] = n; n += 1; continue
            g = piece_graph(info[id(b)]); graph[id(b)] = g
            blocknodes[id(b)] = range(n, n + g[0]); tedges += [(n + x, n + y) for x, y in g[1]]
            endnode[(id(b), 'first')] = n + g[3]; endnode[(id(b), 'last')] = n + g[4]; n += g[0]
        tedges += [(endnode[(id(x['b']), x['name'])], endnode[(id(y['b']), y['name'])]) for x, y in edges]
        adj = [[] for _ in range(n)]
        for x, y in tedges: adj[x].append(y); adj[y].append(x)
        colour = [-1] * n; colour[0] = 0; st = [0]; got = 1
        while st:
            v = st.pop()
            for u in adj[v]:
                if colour[u] < 0: colour[u] = 1 - colour[v]; st.append(u); got += 1
        assert got == n and max(map(len, adj)) <= 3
        count = {k: (sum(1 for v in r if colour[v] == 0), sum(1 for v in r if colour[v] == 1)) for k, r in blocknodes.items()}
        col = {k: colour[v] for k, v in endnode.items()}
        pl, idx, below = places(order, edges, count, col, noD=(control == 'noD'))
        unused(order, edges, pl, count, col, ends_of(order, edges))
        final = [0] * n; ok = True
        for i, b in enumerate(order):
            r = blocknodes[id(b)]
            if b.kind == 'j': local = [0]
            else:
                if not meets_D(b, pl, count, col): ok = False; break
                first = colour[endnode[(id(b), 'first')]]
                local = oracle(info[id(b)], pl[(id(b), 'first')], pl[(id(b), 'last')])
                if local is None: nolab += 1; ok = None; break
            for v, p in zip(r, local): final[v] = below[i][colour[v]] + p
        if ok is None: continue
        if ok and is_alpha(n, tedges, colour, final): good += 1; biggest = max(biggest, n)
        else: bad += 1
    print(f"real H={H} seed={seed} control={control}: {good} whole trees right (largest {biggest} nodes), {bad} wrong, "
          f"{nofit} with no rough labelling at these sizes, {nolab} where the piece search failed")

if __name__ == '__main__':
    sys.setrecursionlimit(10000)
    a = sys.argv[1:]
    if a[0] == 'rough': rough(int(a[1]), int(a[2]), a[3] if len(a) > 3 else None)
    else: real(int(a[1]), int(a[2]), int(a[3]), a[4] if len(a) > 4 else None)
