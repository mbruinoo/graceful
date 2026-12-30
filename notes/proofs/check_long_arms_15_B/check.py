# Reader B's check of ../long_arms_15_B_29dec.md. Written from that file and [B8]; no program of the page, the referee or
# an earlier reader is imported. The one borrowed part is the piece labeller ../check_long_arms_8_B/oracle.cpp, which only
# proposes: every whole tree is tested from the definition here.
#   python3 check.py rough N SEED | controls | real CASE
import sys, os, random, subprocess
from fractions import Fraction as Q

# ---------- a rough labelling: blocks on a line, one edge per boundary ----------
# block = [name, length, is_junction]; an end = (block, kind, endname), kind bot|top|free|j; edge = [above_block, end, end]
class L:
    def __init__(s, blocks, edges, root): s.b, s.e, s.root = blocks, edges, root     # root = (block, endname): on top
_n = [0]
def blk(length, j=False):
    _n[0] += 1; return [_n[0], length, j]

def end_stretch(s, t, M, tag):
    """the end stretch tag of length s with its root (end 'first') on top at t: whole, two pieces, or three"""
    def two():
        A, C = blk(t), blk(s - t)
        e = [A, (A, 'bot', 'last'), (C, 'free', 'last')] if 2*t < s else [A, (C, 'top', 'last'), (A, 'free', 'last')]
        if 2*t < s: e = [A, (A, 'bot', 'cutA'), (C, 'free', 'cutC')]
        else: e = [A, (C, 'top', 'cutC'), (A, 'free', 'cutA')]
        l = L([A, C], [e], (A, 'first')); l.src = {A[0]: (tag, 'low'), C[0]: (tag, 'high')}; return l
    def three():
        p2, p0, p1 = blk(t - M), blk(M), blk(s - t)
        l = L([p2, p0, p1], [[p0, (p0, 'bot', 'cut0'), (p1, 'free', 'cut1')],
                             [p2, (p1, 'bot', 'cut2'), (p2, 'free', 'cut3')]], (p0, 'first'))
        l.src = {p0[0]: (tag, 0), p1[0]: (tag, 1), p2[0]: (tag, 2)}; return l
    return two, three

def whole(s, tag, kind='top'):
    A = blk(s); l = L([A], [], (A, 'first')); l.src = {A[0]: (tag, 'all')}; return l

def stretch(s, t, M, sig, v, tag):
    """section 2.1: the shape named for t (None outside the ranges of the table)"""
    two, three = end_stretch(s, t, M, tag)
    if sig == 0 and t == s: return whole(s, tag)
    room = sig + v if sig else 0
    if M <= t <= (s - sig - M)/2: return two()
    if (s + M)/2 <= t <= s - room - M: return two()
    if 3*M + (v + sig if sig else 0) <= t <= s - 2*M - (v + sig if sig else 0): return three()
    return None

def join(P, F, w, above, tag):
    """[B8] section 2.4: junction u and parent stretch R above P's root block; F's line above or below, its root free"""
    A = P.root[0]; u, R = blk(0, True), blk(w)
    i = [x[0] for x in P.b].index(A[0])
    pb = P.b[:i+1] + [u, R] + P.b[i+1:]
    pe = [[R if e[0][0] == A[0] else e[0], e[1], e[2]] for e in P.e]
    pe += [[A, (A, 'top', P.root[1]), (u, 'j', 'j')], [u, (u, 'j', 'j'), (R, 'bot', 'first')]]
    fr = (F.root[0], 'free', F.root[1])
    if above: line = pb + F.b; pe += [[pb[-1], (u, 'j', 'j'), fr]]
    else: line = F.b + pb; pe += [[F.b[-1], (u, 'j', 'j'), fr]]
    l = L(line, pe + F.e, (R, 'last')); l.src = {**P.src, **F.src, R[0]: (tag, 'all')}
    return l

def inside(B, S, v, w):
    """section 2.3, first row: S's root piece A, u, R and S's other piece C in the gap just above R_B"""
    RB = B.root[0]; i = [x[0] for x in B.b].index(RB[0])
    A, u, R, C = blk(v/2), blk(0, True), blk(w), blk(S - v/2)
    line = B.b[:i+1] + [A, u, R, C] + B.b[i+1:]
    e = [[C if x[0][0] == RB[0] else x[0], x[1], x[2]] for x in B.e]
    e += [[RB, (u, 'j', 'j'), (RB, 'free', B.root[1])], [A, (A, 'top', 'first'), (u, 'j', 'j')],
          [u, (u, 'j', 'j'), (R, 'bot', 'first')], [R, (A, 'bot', 'cutA'), (C, 'free', 'cutC')]]
    l = L(line, e, (R, 'last')); l.src = {**B.src, A[0]: ('S', 'low'), C[0]: ('S', 'high'), R[0]: ('RN', 'all')}
    return l

def verify(l, z, margin, mu):
    """positions of free ends from their boundaries, then halfway, (a)-(d), depths; raises on failure"""
    idx = {x[0]: i for i, x in enumerate(l.b)}; lo = []; p = 0
    for x in l.b: lo.append(p); p += x[1]
    def pinned(end):
        b, kind, _ = end; i = idx[b[0]]
        return lo[i] if kind in ('bot', 'j') else lo[i] + b[1]
    seen = {}; ends = {}; pos = {}
    for k, (after, x, y) in enumerate(l.e):
        i = idx[after[0]]; assert i < len(l.b) - 1 and i not in seen, 'boundary used twice'; seen[i] = k
        bd = lo[i] + l.b[i][1]
        assert (idx[x[0][0]] <= i) != (idx[y[0][0]] <= i), 'does not cross'
        kinds = (x[1], y[1])
        if 'free' in kinds:
            assert kinds != ('free', 'free'); a, f = (x, y) if y[1] == 'free' else (y, x)
            fp = 2*bd - pinned(a); j = idx[f[0][0]]
            assert f[0][1] >= mu and margin <= fp - lo[j] <= f[0][1] - margin, '(d) %s' % (f[2],)
            pos[(f[0][0], f[2])] = fp
        else:
            assert pinned(x) + pinned(y) == 2*bd, 'not halfway'
            assert (x[1] == 'j' or y[1] == 'j') and abs(idx[x[0][0]] - idx[y[0][0]]) == 1, '(b)'
        for end in (x, y):
            if not end[0][2]:
                assert end[2] not in ends.setdefault(end[0][0], {}), 'end used twice'; ends[end[0][0]][end[2]] = end[1]
    assert len(l.e) == len(l.b) - 1, 'a boundary without an edge'
    A = l.root[0]; i = idx[A[0]]
    for after, x, y in l.e:
        if (idx[x[0][0]] <= i) != (idx[y[0][0]] <= i): assert 'free' in (x[1], y[1]), '(a)'
    ends.setdefault(A[0], {})[l.root[1]] = 'top'
    for x in l.b:
        if x[2]: continue
        assert x[1] >= mu, 'short piece'
        t = sorted(ends.get(x[0], {}).values())
        assert t.count('free') <= 1 and t not in (['bot', 'bot'], ['top', 'top']), '(c)'
    assert lo[i] + A[1] == z, 'root not at z'
    return lo, idx, ends

# ---------- the junction N = (S, B), B = (X, Y) ----------
class N:
    def __init__(s, X, Y, S, v, w):
        s.X, s.Y, s.S, s.v, s.w = X, Y, S, v, w
        s.M = Q(7, 5)*v; s.m = w/5; s.mB = s.m + w; s.mu = w/20
        s.B = X + Y + v; s.tot = s.B + S + w

    def rows_B(n, sig):
        """the z-intervals of section 2.2, computed from the ranges of t"""
        X, Y, v, M = n.X, n.Y, n.v, n.M; D = X - Y
        return [('b2', Y, X, True, M + v, Y - sig - M), ('b3', X, Y, True, D + 2*v + sig + M, X - sig - M),
                ('b4', X, Y, False, Y + v + M, 2*Y + v - M), ('b1', Y, X, False, X + v + M, X + Y - sig - M)]

    def B_at(n, z, sig):
        for name, P, F, above, a, b in n.rows_B(sig):
            if not a <= z <= b: continue
            t = z - n.v if above else z - n.v - F
            T = stretch(P, t, n.M, sig, n.v, 'PX' if P == n.X and name in ('b3', 'b4') else 'PY')
            if T is None: continue
            Ftag = 'PY' if name in ('b3', 'b4') else 'PX'
            return join(T, whole(F, Ftag), n.v, above, 'RB')
        if sig == 0 and z == n.B:
            return join(whole(n.Y, 'PY'), whole(n.X, 'PX'), n.v, False, 'RB')
        return None

    def build(n, z):
        """(row name, labelling) by the row section 2.3 names, or None"""
        S, v, w, B, M = n.S, n.v, n.w, n.B, n.M
        zB = z - v/2 - w                                            # S inside B
        if M + v <= zB <= B - (S + w) - v - M:
            Bz = n.B_at(zB, S + w)
            if Bz: return 'inside', inside(Bz, S, v, w)
        if B - S + 2*w + n.m <= z <= B - v - M + w:                 # B first, S above
            Bz = n.B_at(z - w, 0)
            if Bz: return 'Bfirst', join(Bz, whole(S, 'S'), w, True, 'RN')
        t = z - w - B                                               # S first, B below
        if Q(6, 5)*w <= t <= S - Q(6, 5)*w and (t <= v/2 or t >= 3*v):
            x = B - t; zB = B if t <= v/2 else x + v/2
            m = Q(6, 5)*w; T = None
            two, three = end_stretch(S, t, M, 'S')
            if m <= t <= (S - m)/2 or (S + m)/2 <= t <= S - m: T = two()
            elif 3*M <= t <= S - 2*M: T = three()
            Bz = n.B_at(zB, 0)
            if T and Bz: return 'Sfirst', join(T, Bz, w, False, 'RN')
        return None

    def holes(n):
        B, S, v = n.B, n.S, n.v
        return [(0, 4*v), (B - S - 2*v, B - S + v), (B - 3*v, B + 4*v), (n.tot - 2*v, n.tot)]

    def check(n, z):
        r = n.build(z)
        if not r: return None
        verify(r[1], z, n.m, n.mu)
        return r[0]

def sizes(rng, mode):
    w = Q(1); v = w*rng.choice((8, 8, 9, 17, 1000, 10**6, 10**9))
    S = v*rng.choice((6400, 6401, 10**5, 10**9))
    lowY = 4*S + 12*v
    Y = Q(rng.choice((lowY, lowY + 1, 10*S, 10**6*S, 10**12*S)))
    lo = S + 5*v if mode != 'page' else 2*S + 6*v
    hi = Y - 2*S - 6*v
    D = rng.choice((lo, hi, lo + Q(rng.randrange(10**9), 10**9)*(hi - lo)))
    if mode == 'close': D = S/2
    if mode == 'wide': D = 2*Y
    return N(Y + D, Y, S, v, w)

def run(k, seed, mode):
    rng = random.Random(seed); got = miss = 0; rows = {}; fails = []
    eps = Q(1, 10**12)
    for it in range(k):
        n = sizes(rng, mode); h = n.holes(); B, S, X, Y, v, w, M = n.B, n.S, n.X, n.Y, n.v, n.w, n.M
        # every breakpoint of every row, the same through the three rows of N, and the hole edges
        pts = {0, n.tot}
        for a, b in h: pts |= {a, b}
        brk = {0, B}
        for sig in (0, S + w):
            for row, P, F, above, a, b in n.rows_B(sig):
                brk |= {a, b}
                off = n.v if above else n.v + F
                for t in (M, (P - sig - M)/2, (P + M)/2, P - (v + sig if sig else 0) - M, 3*M + (v + sig if sig else 0),
                          P - 2*M - (v + sig if sig else 0)): brk.add(t + off)
        for b in brk: pts |= {b + v/2 + w, b + w}
        for t in (w*6/5, v/2, 3*v, 3*M, S - 2*M, (S - w*6/5)/2, (S + w*6/5)/2, S - w*6/5): pts.add(B + w + t)
        pts |= {B - S + 2*w + n.m, B - v - M + w}
        pts = sorted(p for p in pts if 0 <= p <= n.tot)
        zs = []
        for a, b in zip(pts, pts[1:]):
            if b > a: zs += [a + eps, b - eps, a + (b - a)*Q(rng.randrange(1, 997), 997), b]
        zs += [Q(rng.randrange(1, 10**12), 10**12)*n.tot for _ in range(20)]
        for z in zs:
            if not 0 < z <= n.tot or any(a <= z <= b for a, b in h): continue
            try: r = n.check(z)                             # raises if a named row does not satisfy (a)-(d)
            except AssertionError:
                if mode in ('S+5v', 'page'): raise
                r = None
            if r: got += 1; rows[r] = rows.get(r, 0) + 1
            else:
                miss += 1
                if len(fails) < 3: fails.append(tuple(float(q) for q in (v, X, Y, S, z)))
    print('rough %-6s seed %d: %d junctions, %d places built, %d missed, rows %s' % (mode, seed, k, got, miss, rows))
    if fails: print('   missed v X Y S z:', fails)
    return miss

def controls():
    ok = True
    for mode in ('close', 'wide'):
        miss = run(20, 7, mode); ok &= miss > 0
    # exchange the boundaries of two edges, or move a three-piece range past its end: verify must reject
    n = N(Q(10**7 + 10**6), Q(10**7), Q(10**6), Q(8), Q(1)); rej = 0; total = 0
    rng = random.Random(3)
    for k in range(200):
        z = Q(rng.randrange(1, 10**9), 10**9)*n.tot
        if any(a <= z <= b for a, b in n.holes()): continue
        l = n.build(z)[1]
        i, j = rng.sample(range(len(l.e)), 2); l.e[i][0], l.e[j][0] = l.e[j][0], l.e[i][0]
        total += 1
        try: verify(l, z, n.m, n.mu)
        except AssertionError: rej += 1
    print('control: two edges exchange boundaries: %d of %d rejected' % (rej, total)); ok &= rej == total
    return ok

# ---------- whole trees ----------
OWN = (1, 1, 2, 3); OTH = (0, 1, 1, 1)
def word(n, rng, e=1):
    w = []; d = 0; tot = 0
    while tot < n:
        for c in rng.sample(range(4), 4):
            nd = d + (1 if len(w) % 2 == 0 else -1)*(OWN[c] - OTH[c])
            t = w[-14:] + [c]
            if abs(nd) > e or t[-3:] == [0, 0, 0]: continue
            if len(t) == 15 and (all(x in (1, 3) for x in t) or (set(t) <= {0, 2} and all(a != b for a, b in zip(t, t[1:])))): continue
            break
        else: c = 1; nd = d
        w.append(c); d = nd; tot += c + 1
    return w

def piece_graph(w):
    """node order of the oracle: each letter: its spine node, then what that carries"""
    E = []; spine = []; n = 0
    for c in w:
        v = n; n += 1
        if spine: E.append((spine[-1], v))
        spine.append(v)
        if c:
            m = n; n += 1; E.append((v, m))
            for _ in range(c - 1): E.append((m, n)); n += 1
    return n, E, spine[0], spine[-1]

def assemble(l, words, rng, seedname, spoil=None):
    """[B8] section 3: cut at letters, stack, choose end places, label each piece, test the tree from the definition"""
    info = {}
    # cut points per stretch, from the root end, at the nearest letter boundary
    bytag = {}
    for x in l.b:
        if not x[2]: bytag.setdefault(l.src[x[0]][0], {})[l.src[x[0]][1]] = x
    for tag, parts in bytag.items():
        w = words[tag]; pre = [0]
        for c in w: pre.append(pre[-1] + c + 1)
        near = lambda t: min(range(len(pre)), key=lambda i: abs(pre[i] - t))
        if 'all' in parts: info[parts['all'][0]] = w
        elif 'low' in parts:
            k = near(parts['low'][1]); info[parts['low'][0]] = w[:k]; info[parts['high'][0]] = w[k:]
        else:
            k0 = near(parts[0][1]); k1 = near(parts[0][1] + parts[1][1])      # from the root: p0, p1, p2
            info[parts[0][0]] = w[:k0]; info[parts[1][0]] = w[k0:k1]; info[parts[2][0]] = w[k1:]
    n = 0; E = []; rng_b = {}; node = {}
    for x in l.b:
        if x[2]: rng_b[x[0]] = (n, 1); node[(x[0], 'j')] = n; n += 1; continue
        k, pe, f, la = piece_graph(info[x[0]]); rng_b[x[0]] = (n, k); E += [(n + a, n + b) for a, b in pe]
        node[(x[0], 'F')] = n + f; node[(x[0], 'L')] = n + la; n += k
    # which physical end of a piece is each named end: a piece is a run of letters; its two ends are 'F' and 'L'
    def which(x, endname):
        tag, part = l.src[x[0]]
        if part in ('all', 'low', 0): return 'F' if endname == 'first' else 'L'
        if part == 'high': return 'F' if endname in ('cutC',) else 'L'
        if part == 2: return 'F' if endname == 'cut3' else 'L'
        return 'F' if endname == 'cut1' else 'L'
    used = {}
    def nd(end):
        x, kind, name = end
        if x[2]: return node[(x[0], 'j')]
        return node[(x[0], which(x, name))]
    for after, a, b in l.e: E.append((nd(a), nd(b)))
    adj = [[] for _ in range(n)]
    for a, b in E: adj[a].append(b); adj[b].append(a)
    col = [-1]*n; col[0] = 0; st = [0]; seen = 1
    while st:
        v = st.pop()
        for u in adj[v]:
            if col[u] < 0: col[u] = 1 - col[v]; st.append(u); seen += 1
    assert seen == n and len(E) == n - 1 and max(map(len, adj)) <= 3, 'not a tree'
    idx = {x[0]: i for i, x in enumerate(l.b)}
    below = [(0, 0)]
    for x in l.b:
        s, k = rng_b[x[0]]; c1 = sum(col[s:s+k]); below.append((below[-1][0] + k - c1, below[-1][1] + c1))
    size = lambda x, c: below[idx[x[0]] + 1][c] - below[idx[x[0]]][c]
    place = {}
    def put(node_, p): assert place.setdefault(node_, p) == p, 'two places for one end'
    for k, (after, a, b) in enumerate(l.e):
        i = idx[after[0]]; M = sum(below[i + 1])
        if 'free' not in (a[1], b[1]):
            j, z = (a, b) if a[0][2] else (b, a)
            put(nd(j), 0); put(nd(z), 0 if z[1] == 'bot' else size(z[0], col[nd(z)]) - 1)
        else:
            x, y = (a, b) if b[1] == 'free' else (b, a)
            px = 0 if x[0][2] else (1 if x[1] == 'bot' else size(x[0], col[nd(x)]) - 2)
            put(nd(x), px)
            if spoil == 'colour': q = M - 1 - (sum(below[idx[x[0][0]]])//2 + px) - sum(below[idx[y[0][0]]])//2
            else: q = M - 1 - (below[idx[x[0][0]]][col[nd(x)]] + px) - below[idx[y[0][0]]][col[nd(y)]]
            if spoil == 'shift' and k == len(l.e) - 1: q += 1
            put(nd(y), q)
    # the whole tree's root and every unused end
    final = [None]*n
    for x in l.b:
        s, k = rng_b[x[0]]
        if x[2]: final[s] = below[idx[x[0]]][col[s]]; continue
        f, la = node[(x[0], 'F')], node[(x[0], 'L')]
        if x[0] == l.root[0][0]:
            r = f if which(x, l.root[1]) == 'F' else la
            put(r, size(x, col[r]) - 2)
        for u, o in ((f, la), (la, f)):
            if u not in place:
                assert o in place, 'piece with no end used'
                # other end pinned near the bottom -> this one near the top, and the reverse; free -> place 1
                kinds = [e[1] for _, a, b in l.e for e in (a, b) if e[0][0] == x[0] and nd(e) == o]
                if x[0] == l.root[0][0] and o == (f if which(x, l.root[1]) == 'F' else la): kinds = ['top']
                place[u] = size(x, col[u]) - 2 if kinds[0] == 'bot' else 1
        p, q = place[f], place[la]
        P_, Q_ = size(x, col[f]), size(x, col[la])
        if not (0 <= p < P_ and 0 <= q < Q_): return n, None, 'place out of range'
        t0 = __import__('time').time(); pl = ask(info[x[0]], p, q)
        if os.environ.get('LOG'): print('  piece', sum(c + 1 for c in info[x[0]]), p, q, P_, Q_, pl is not None, round(__import__('time').time() - t0, 1), file=sys.stderr, flush=True)
        if pl is None: return n, None, 'no piece labelling (places %d of %d, %d of %d)' % (p, P_, q, Q_)
        assert len(pl) == k and pl[f - s] == p and pl[la - s] == q
        for i2, v in enumerate(pl): final[s + i2] = below[idx[x[0]]][col[s + i2]] + v
    # test from the definition: labels 0..n-1, differences all different, one number separates the two colours
    a0 = col.count(0)
    lab = [final[v] if col[v] == 0 else n - 1 - final[v] for v in range(n)]
    good = sorted(lab) == list(range(n)) and len({abs(lab[a] - lab[b]) for a, b in E}) == n - 1 \
        and all(min(lab[a], lab[b]) < a0 <= max(lab[a], lab[b]) for a, b in E)
    return n, good, 'ok' if good else 'labelling wrong'

PROC = None
def ask(w, p, q):
    global PROC
    if PROC is None: PROC = subprocess.Popen([os.environ['ORACLE']], stdin=subprocess.PIPE, stdout=subprocess.PIPE, text=True)
    PROC.stdin.write('%s %d %d\n' % (''.join(map(str, w)), p, q)); PROC.stdin.flush()
    r = PROC.stdout.readline().split()
    return None if r[0] == 'FAIL' else [int(t) for t in r]

def real(row, pos, seed, spoil=None):
    """T = junction over (N, G): N = (S, (X, Y)) lopsided, G one end stretch comparable with |N|. row: which row of N
       builds its root place; pos: N is the first branch (root on top) or the second (root free) at the junction above."""
    rng = random.Random(seed)
    words = {'RN': word(270, rng)}; words['RT'] = word(30, rng)
    words['RB'] = word(8*sum(c + 1 for c in words['RN']), rng); v = sum(c + 1 for c in words['RB'])
    words.update(S=word(3*v, rng), PY=word(26*v, rng), PX=word(39*v, rng))
    size = lambda k: sum(c + 1 for c in words[k])
    S, Y, X, vv, ww, wt = (size(k) for k in ('S', 'PY', 'PX', 'RB', 'RN', 'RT'))
    n = N(Q(X), Q(Y), Q(S), Q(vv), Q(ww))
    n.m = Q(ww, 20) + wt; n.mu = Q(ww, 20); n.mB = n.m + ww
    assert vv >= 8*ww and ww >= 8*wt and S + 5*vv <= X - Y <= Y - 2*S - 6*vv
    words['G'] = word(int(n.tot), rng); G = size('G')
    mG = Q(ww, 20) + wt
    lo = {'inside': n.M + Q(3, 2)*vv + ww, 'Bfirst': n.B - S + 3*ww, 'Sfirst': n.B + 3*ww}[row]
    hi = {'inside': n.B - S - n.M - vv/Q(2), 'Bfirst': n.B - Q(12, 5)*vv, 'Sfirst': n.B + vv/Q(2)}[row]
    for attempt in range(200):
        z = Q(rng.randrange(int(lo) + 1, int(hi)))
        if pos == 'first':
            r = n.build(z)
            if not r or r[0] != row: continue
            Nl = r[1]; verify(Nl, z, n.m, n.mu)
            Gl = whole(G, 'G')
            # N first, G above with its root free at x = |N| + wT - z (rough lengths: junctions 0)
            x = n.tot + wt - z
            if not mG + 100 <= x <= G - mG - 100: continue
            T = join(Nl, Gl, Q(wt), True, 'RT'); zT = z + wt
        else:
            # N second: root on top at z = x + w/2, then moved to the middle of its parent stretch; G first
            x = z - ww/Q(2)                               # N's free root, in the middle of its parent stretch
            r = n.build(z)
            if not r or r[0] != row: continue
            t = G + wt - x                                # G first, N above: x = |G| + wT - t
            if not (mG + 100 <= t <= (G - mG)/2 - 100 or (G + mG)/2 + 100 <= t <= G - mG - 100): continue
            Gl = end_stretch(G, Q(t), 0, 'G')[0]()
            T = join(Gl, r[1], Q(wt), True, 'RT'); zT = Q(t) + wt
        verify(T, zT, Q(ww, 20), Q(wt, 20))
        got = assemble(T, words, rng, row, spoil)
        print('real %-6s N %-6s seed %d%s: S %d, X %d, Y %d, parents %d/%d/%d, G %d, tree %d nodes: %s' %
              (row, pos, seed, ' spoil=' + spoil if spoil else '', S, X, Y, vv, ww, wt, G, got[0], got[2]), flush=True)
        return got[1]
    raise RuntimeError('no place found for ' + row + ' ' + pos)

if __name__ == '__main__':
    a = sys.argv[1:]
    if a[0] == 'rough': sys.exit(run(int(a[1]), int(a[2]), 'S+5v') + run(int(a[1]), int(a[2]) + 1, 'page') > 0)
    if a[0] == 'controls': sys.exit(not controls())
    if a[0] == 'real':                                             # real K: case K in 0..7
        cases = [(r, p, None) for r in ('inside', 'Bfirst', 'Sfirst') for p in ('first', 'second')]
        cases += [('inside', 'first', 'colour'), ('inside', 'first', 'shift')]
        r, p, sp = cases[int(a[1])]
        good = real(r, p, 100 + (0 if sp else int(a[1])), sp)
        sys.exit((good is not True) if sp is None else (good is True))
