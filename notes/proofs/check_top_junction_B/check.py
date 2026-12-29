#!/usr/bin/env python3
"""Reader B's check of ../top_junction_B_29dec.md, written from that file and ../long_arms_8_B_29dec.md.
Whole trees: three branches at one node u, labelled by the rule, stacked, tested from the definition
(alpha-labelling, and graceful). The only borrowed part is the piece labeller (../check_long_arms_8_B/oracle.cpp);
nothing it says is trusted.
  python3 check.py SHAPE SEED [control]     control: offbyone | nocolour | nohalf
"""
import sys, os, random, subprocess, math

class Blk:
    def __init__(s, lam, word=None, root_src=None, part=None):
        s.lam, s.word, s.src, s.part = lam, word, root_src, part      # word None = junction
def End(b, name, kind, off): return [b, name, kind, off]              # kind: pin0 | pin1 | free

size = lambda w: sum(c + 1 for c in w)

class Br:
    def __init__(s, word, kids=()):
        s.word, s.kids = word, kids
        s.n = size(word) + sum(k.n for k in kids)                     # nodes on stretches
    def height(s): return 1 + max(k.height() for k in s.kids) if s.kids else 0

def setm(N, m):
    N.m = m
    for k in N.kids: setm(k, m + size(N.word))

def pos(order):
    p, x = {}, 0
    for b in order: p[b] = x; x += b.lam
    return p

def top(N, z):
    """N with root on top at z -> (order, edges, root block, root end name) or None"""
    s, m = N.n, N.m
    if not N.kids:
        if z == s:
            A = Blk(s, N.word, N, 'all'); return [A], [], A, 'first'
        if not (m <= z <= (s - m) / 2 or (s + m) / 2 <= z <= s - m): return None
        A, B = Blk(z, None if False else N.word, N, 'A'), Blk(s - z, N.word, N, 'B')
        if z > s / 2: e = [End(A, 'last', 'free', 2 * z - s), End(B, 'first', 'pin1', s - z)]
        else:         e = [End(A, 'last', 'pin0', 0),          End(B, 'first', 'free', z)]
        return [A, B], [e], A, 'first'
    w = size(N.word)
    rows = [(P, F, above) for P, F in (N.kids, N.kids[::-1]) for above in (True, False)]
    random.shuffle(rows)
    for P, F, above in rows:
        t = z - w if above else z - F.n - w
        x = P.n + w - t if above else F.n - t
        if not (0 <= t <= P.n and 0 <= x <= F.n): continue
        p = top(P, t)
        if p is None: continue
        f = free(F, x)
        if f is None: continue
        po, pe, A, an = p
        fo, fe, froot = f
        u, R = Blk(0), Blk(w, N.word, N, 'R')
        i = po.index(A)
        cross = [e for e in pe if (po.index(e[0][0]) <= i) != (po.index(e[1][0]) <= i)]
        order = po[:i + 1] + [u, R] + po[i + 1:]
        edges = pe[:i] + [[End(A, an, 'pin1', A.lam), End(u, 'j', 'pin0', 0)],
                          [End(u, 'j', 'pin0', 0), End(R, 'first', 'pin0', 0)]] + pe[i:]
        link = [End(u, 'j', 'pin0', 0), froot]
        if above: order, edges = order + fo, edges + [link] + fe
        else:     order, edges = fo + order, fe + [link] + edges
        q = pos(order)
        for k, e in enumerate(edges):              # repair the old edges that crossed the boundary above A
            if any(e is c for c in cross):
                j = 0 if e[0][2] == 'free' else 1
                assert e[j][2] == 'free', '(a)'
                bd = q[order[k]] + order[k].lam
                e[j][3] = 2 * bd - (q[e[1 - j][0]] + e[1 - j][3]) - q[e[j][0]]
        return order, edges, R, 'last'
    return None

def free(F, x):
    """F with its root free at the point x of its line -> (order, edges, root end) or None"""
    if not F.kids:
        if not F.m <= x <= F.n - F.m: return None
        A = Blk(F.n, F.word, F, 'all'); return [A], [], End(A, 'first', 'free', x)
    w = size(F.word)
    r = top(F, x + w / 2)
    if r is None: return None
    order, edges, R, _ = r
    return order, edges, End(R, 'last', 'free', x - pos(order)[R])

def join_top(N1, N2, N3, tries=4000, spoil=False):
    br = sorted([N1, N2, N3], key=lambda b: b.n)
    P = br[0]; F2, F3 = random.sample(br[1:], 2)
    for _ in range(tries):
        t = random.randrange(1, P.n)
        x2 = P.n - t; x3 = F3.n - t
        p = top(P, t)
        if p is None: continue
        f2 = free(F2, x2); f3 = free(F3, x3)
        if f2 is None or f3 is None: continue
        po, pe, A, an = p
        i = po.index(A); u = Blk(0)
        o2, e2, r2 = f2; o3, e3, r3 = f3
        order = o3 + po[:i + 1] + [u] + po[i + 1:] + o2
        edges = e3 + [[End(u, 'j', 'pin0', 0), r3]] + pe[:i] + [[End(A, an, 'pin1', A.lam), End(u, 'j', 'pin0', 0)]] + pe[i:] \
                + [[End(u, 'j', 'pin0', 0), r2]] + e2
        return order, edges, u
    return None

def check_rough(order, edges, mu, total):
    """own test of the rough labelling from its definition, (b)-(d) included"""
    q = pos(order); idx = {b: i for i, b in enumerate(order)}
    assert len(edges) == len(order) - 1 and abs(sum(b.lam for b in order) - total) < 1e-6
    used = {}
    for k, e in enumerate(edges):
        i, j = idx[e[0][0]], idx[e[1][0]]
        assert (i <= k) != (j <= k), 'edge does not cross its boundary'
        pts = []
        for b, name, kind, off in e:
            if kind == 'free': assert b.word is not None and mu - 1e-6 <= off <= b.lam - mu + 1e-6, '(d)'
            elif b.word is None: assert off == 0
            else: assert off == (0 if kind == 'pin0' else b.lam), 'rim'
            pts.append(q[b] + off)
            if b.word is not None:
                assert name not in used.setdefault(b, {}); used[b][name] = kind
        assert abs(pts[0] + pts[1] - 2 * (q[order[k]] + order[k].lam)) < 1e-6, 'not halfway'
        if e[0][2] != 'free' and e[1][2] != 'free':
            assert abs(i - j) == 1 and (e[0][0].word is None or e[1][0].word is None), '(b)'
    for b in order:
        if b.word is not None:
            assert b.lam >= mu - 1e-6
            t = sorted(used.get(b, {}).values())
            assert t.count('free') <= 1 and t not in (['pin0', 'pin0'], ['pin1', 'pin1']), '(c)'
    return used

# ---- words (conditions 5) and the graph of a piece, in the node order of the labeller
def word(n, e, rng):
    OWN, OTH = (1, 1, 2, 3), (0, 1, 1, 1)
    w, diff, total = [], 0, 0
    while total < n:
        cand = []
        for c in range(4):
            d = diff + (1 if len(w) % 2 == 0 else -1) * (OWN[c] - OTH[c])
            t = w[-14:] + [c]
            if abs(d) > e or t[-3:] == [0, 0, 0]: continue
            if len(t) == 15 and (set(t) <= {1, 3} or (set(t) == {0, 2} and all(a != b for a, b in zip(t, t[1:])))): continue
            cand.append((c, d))
        if not cand:
            for _ in range(min(3, len(w))):
                c = w.pop(); diff -= (1 if len(w) % 2 == 0 else -1) * (OWN[c] - OTH[c]); total -= c + 1
            continue
        c, diff = rng.choice(cand); w.append(c); total += c + 1
    return w

def piece(w):
    n, edges, spine = 0, [], []
    for c in w:
        v = n; n += 1
        if spine: edges.append((spine[-1], v))
        spine.append(v)
        if c:
            m = n; n += 1; edges.append((v, m))
            for _ in range(c - 1): edges.append((m, n)); n += 1
    return n, edges, spine[0], spine[-1]

PROC = None
def oracle(w, p, q):
    global PROC
    if PROC is None: PROC = subprocess.Popen([os.environ['ORACLE']], stdin=subprocess.PIPE, stdout=subprocess.PIPE, text=True)
    PROC.stdin.write(f"{''.join(map(str, w))} {p} {q}\n"); PROC.stdin.flush()
    r = PROC.stdout.readline().split()
    return None if r[0] == 'FAIL' else [int(x) for x in r]

# ---- section 3: rough -> real, whole tree, tests from the definition
def realise(order, edges, used, control):
    # words of the pieces
    cutk, words = {}, {}
    for b in order:
        if b.word is None: continue
        if b.part in ('A', 'B'):
            if b.src not in cutk:
                pref = [0]
                for c in b.word: pref.append(pref[-1] + c + 1)
                A = next(x for x in order if x.src is b.src and x.part == 'A')
                cutk[b.src] = min(range(len(pref)), key=lambda i: abs(pref[i] - A.lam))
            words[b] = b.word[:cutk[b.src]] if b.part == 'A' else b.word[cutk[b.src]:]
        else: words[b] = b.word
    # the tree
    N, tedges, nodes, ends = 0, [], {}, {}
    for b in order:
        if b.word is None:
            nodes[b] = range(N, N + 1); ends[b, 'j'] = N; N += 1; continue
        n, es, f, l = piece(words[b])
        nodes[b] = range(N, N + n); tedges += [(N + x, N + y) for x, y in es]
        ends[b, 'first'] = N + f; ends[b, 'last'] = N + l; N += n
    tedges += [(ends[e[0][0], e[0][1]], ends[e[1][0], e[1][1]]) for e in edges]
    adj = [[] for _ in range(N)]
    for x, y in tedges: adj[x].append(y); adj[y].append(x)
    col = [None] * N; col[0] = 0; st = [0]; seen = 1
    while st:
        v = st.pop()
        for y in adj[v]:
            if col[y] is None: col[y] = 1 - col[v]; st.append(y); seen += 1
    assert seen == N and len(tedges) == N - 1 and max(map(len, adj)) <= 3, 'not a tree of degree <= 3'
    count, below, c0, c1 = {}, [], 0, 0
    for b in order:
        below.append((c0, c1))
        k1 = sum(col[v] for v in nodes[b]); count[b] = (len(nodes[b]) - k1, k1)
        c0 += count[b][0]; c1 += count[b][1]
    idx = {b: i for i, b in enumerate(order)}
    have = lambda b, name: count[b][col[ends[b, name]]]
    place = {}
    M = 0
    for k, e in enumerate(edges):
        M += len(nodes[order[k]])
        if e[0][2] != 'free' and e[1][2] != 'free':
            j, z = (e[0], e[1]) if e[0][0].word is None else (e[1], e[0])
            place[j[0], 'j'] = 0
            place[z[0], z[1]] = 0 if z[2] == 'pin0' else have(z[0], z[1]) - 1
        else:
            x, y = (e[1], e[0]) if e[0][2] == 'free' else (e[0], e[1])
            if x[0].word is None: px = 0
            else: px = 1 if x[2] == 'pin0' else have(x[0], x[1]) - 2
            place[x[0], x[1]] = px
            fx = below[idx[x[0]]][col[ends[x[0], x[1]]]] + px
            by = below[idx[y[0]]][col[ends[y[0], y[1]]]]
            if control == 'nocolour':
                fx = sum(below[idx[x[0]]]) // 2 + px; by = sum(below[idx[y[0]]]) // 2
            place[y[0], y[1]] = M - 1 - fx - by
    if control == 'offbyone':
        e = next(e for e in edges if 'free' in (e[0][2], e[1][2]))
        y = e[0] if e[0][2] == 'free' else e[1]
        place[y[0], y[1]] += 1
    for b in order:
        if b.word is None: continue
        for name, other in (('first', 'last'), ('last', 'first')):
            if name not in used.get(b, {}) and (b, name) not in place:
                k = used[b][other] if other in used.get(b, {}) else 'pin1'     # the top root block's root
                place[b, name] = have(b, name) - 2 if k == 'pin0' else 1
    lab = [None] * N
    for b in order:
        if b.word is None: loc = [0]
        else:
            p, q = place[b, 'first'], place[b, 'last']
            if not (0 <= p < have(b, 'first') and 0 <= q < have(b, 'last')): return N, False, 'place out of range'
            loc = oracle(words[b], p, q)
            if loc is None: return N, None, f'no piece labelling ({len(nodes[b])} nodes, {p}, {q})'
        for v, l in zip(nodes[b], loc): lab[v] = below[idx[b]][col[v]] + l
    n0 = col.count(0)
    for c in (0, 1):
        if sorted(lab[v] for v in range(N) if col[v] == c) != list(range(col.count(c))): return N, False, 'places'
    if sorted(lab[x] + lab[y] for x, y in tedges) != list(range(N - 1)): return N, False, 'edge sums'
    g = [lab[v] if col[v] == 0 else N - 1 - lab[v] for v in range(N)]
    assert sorted(g) == list(range(N)) and sorted(abs(g[x] - g[y]) for x, y in tedges) == list(range(1, N)), 'graceful'
    return N, True, ''

# ---- shapes: letters give the branches; 'E' end stretch, 'J' junction over two ends, 'K' junction over a junction and an end
def make(kind, scale, W, e, rng):
    end = lambda s: Br(word(int(s), e, rng))
    if kind == 'E': return end(scale)
    if kind == 'J':
        kids = (end(scale * rng.uniform(.9, 1.1) / 2), end(scale * rng.uniform(.9, 1.1) / 2))
        return Br(word(W + rng.randrange(60), e, rng), kids)
    j = make('J', scale * .66, 8 * W + 600, e, rng)                 # condition 2: the lower parent is 8 times longer
    return Br(word(W + rng.randrange(30), e, rng), (j, end(j.n * rng.uniform(.6, .9))))

SHAPES = {   # branch kinds and their sizes on stretches
    'JJJ-equal':   [('J', 40000)] * 3,
    'JEE-equal':   [('J', 40000), ('E', 40000), ('E', 40000)],
    'JEE-small-E': [('J', 160000), ('E', 8000), ('E', 120000)],
    'JJE-small-E': [('J', 140000), ('J', 100000), ('E', 6000)],
    'JEE-small-J': [('J', 24000), ('E', 110000), ('E', 130000)],
    'JJJ-ratio':   [('J', 24000), ('J', 90000), ('J', 200000)],
    'KEE':         [('K', 150000), ('E', 25000), ('E', 100000)],
    'JEE-equal-20':   [('J', 90000), ('E', 90000), ('E', 90000)],
    'JEE-small-E-20': [('J', 220000), ('E', 30000), ('E', 130000)],
}

def run(shape, seed, control=None):
    rng = random.Random(seed); random.seed(seed)
    e = 1
    mu = 210                                  # >= 8K + 2E + 20 (asserted below)
    W = 20 * mu if shape.endswith('-20') else 1000     # '-20': the theorem's own relation mu = w_min / 20
    shape = shape[:-3] if shape.endswith('-20') else shape
    br = []
    for kind, s in SHAPES[shape + ('-20' if W == 20 * mu else '')]: br.append(make(kind, s, W, e, rng))
    for b in br: setm(b, mu)
    r = join_top(*br)
    head = f"{shape} seed={seed} control={control} W={W}: branches {[b.n for b in br]} ratio {max(b.n for b in br)/min(b.n for b in br):.1f}"
    if r is None: print(head, '-- no rough labelling found'); return
    order, edges, u = r
    if control == 'nohalf':           # control for the rough test: move one free end
        x = next(x for ed in edges for x in ed if x[2] == 'free'); x[3] += 1
        try: check_rough(order, edges, mu, sum(b.n for b in br)); print(head, '-- ACCEPTED (bad)')
        except AssertionError as a: print(head, '-- rejected:', a)
        return
    used = check_rough(order, edges, mu, sum(b.n for b in br))
    pieces = [b for b in order if b.word is not None]
    K, J = len(order), len(order) - len(pieces)
    E = 2 * e * len(pieces) + J
    H = max(b.height() for b in br)
    assert K <= 10.5 * 2 ** H - 5 and J <= 3 * 2 ** H - 2 and len(pieces) <= 7.5 * 2 ** H - 3, 'block count'
    assert mu >= 8 * K + 2 * E + 20, 'margin'
    n, ok, why = realise(order, edges, used, control)
    print(head, f"-- {K} blocks (bound {int(10.5*2**H-5)}), tree {n} nodes:", 'right' if ok else ('WRONG ' + why if ok is False else 'SKIPPED ' + why))

if __name__ == '__main__':
    sys.setrecursionlimit(10000)
    run(sys.argv[1], int(sys.argv[2]), sys.argv[3] if len(sys.argv) > 3 else None)
