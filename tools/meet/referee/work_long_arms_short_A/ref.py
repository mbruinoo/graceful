# Referee A, LONG_ARMS_SHORT.md: own tree builder and own test from the definition. Long pieces come from
# src/lobster/longarms_short/piece.cpp (path in $PIECE), used only as an oracle: every whole tree is tested here.
# usage: PIECE=path python3 ref.py rows|one|two|three|rev
import os, sys, random, itertools, subprocess
D = os.path.dirname(os.path.abspath(__file__)) + '/../../../../src/lobster/'
ROWS = [l.split() for l in open(D+'longarms_short/starts.txt') if l[0] != '#']
TABLE = {r[0]: (int(r[1]), int(r[2]), list(map(int, r[3:]))) for r in ROWS}
FIRST = {r[0]: (int(r[1]), list(map(int, r[4:]))) for r in (l.split() for l in open(D+'longarms/utable.txt')) if r and len(r[0]) == 1}

def nn(w): return sum(int(c)+1 for c in w)
def hang(adj, parent, c):            # a spine node with what it carries; returns it
    def new(p):
        adj.append([]); v = len(adj)-1
        if p is not None: adj[p].append(v); adj[v].append(p)
        return v
    s = new(parent)
    if c != '0':
        m = new(s)
        for _ in range(int(c)-1): new(m)
    return s
def stretch(w):                      # adj, spine
    adj = []; sp = []
    for c in w: sp.append(hang(adj, sp[-1] if sp else None, c))
    return adj, sp
def colours(adj, root=0):
    col = [None]*len(adj); col[root] = 0; st = [root]
    while st:
        v = st.pop()
        for u in adj[v]:
            if col[u] is None: col[u] = 1-col[v]; st.append(u)
    assert None not in col
    return col
def counts(w):
    col = colours(stretch(w)[0]); return col.count(0), col.count(1)
def mixed(w):
    m = w[5:len(w)-4]
    if len(m) < 2 or set(m) <= set('13'): return False
    return not (m == ('02'*len(m))[:len(m)] or m == ('20'*len(m))[:len(m)])
def good(w): return '000' not in w and nn(w) >= 26 and mixed(w)

def check_alpha(adj, lab):
    n = len(adj)
    assert sorted(lab) == list(range(n))
    E = [(a, b) for a in range(n) for b in adj[a] if a < b]
    assert len(E) == n-1
    colours(adj)
    assert sorted(abs(lab[a]-lab[b]) for a, b in E) == list(range(1, n))
    k = max(min(lab[a], lab[b]) for a, b in E)
    assert all(min(lab[a], lab[b]) <= k < max(lab[a], lab[b]) for a, b in E)

srv = None
def piece(w, p, q):                  # places of a stretch (spine node, then what it carries), first on p, last on q
    global srv
    if srv is None: srv = subprocess.Popen([os.environ['PIECE']], stdin=subprocess.PIPE, stdout=subprocess.PIPE, text=True)
    assert nn(w) >= 26 and '000' not in w
    srv.stdin.write(f'{w} {p} {q}\n'); srv.stdin.flush()
    r = srv.stdout.readline().split()
    if r == ['FAIL']: raise LookupError((w, p, q))
    pl = list(map(int, r)); adj, sp = stretch(w)
    assert pl[sp[0]] == p and pl[sp[-1]] == q
    return pl
def first_on(w, x):                  # places with the first spine node on x, far end chosen
    A, B = counts(w); B = B if (len(w)-1) % 2 else A
    for q in (5, 1, B-6, B-2, 2, 3, 6):
        ok = lambda a, b: min(a, b) <= 4 and (min(a, b) > 0 or max(a, b) >= 5)
        e = (len(w)-1) % 2
        if 0 <= q < B and (e or q != x) and (ok(x, q) or ok(A-1-x, B-1-q)): return piece(w, x, q)
    raise LookupError(('nofar', w, x))

# A labelled part: (adj, places, root).  Places are per colour, the colour of the root being 0.
def assemble(blocks, joins):
    """blocks low to high, each (adj, places, root); joins = [(i, vi, j, vj)].  The root of block 1 (u's block) sets
    colour 0; each block's two colour classes take the next places on the colour they land on."""
    adj = []; off = []
    for b in blocks:
        o = len(adj); off.append(o); adj += [[x+o for x in l] for l in b[0]]
    for i, a, j, c in joins: adj[off[i]+a].append(off[j]+c); adj[off[j]+c].append(off[i]+a)
    col = colours(adj, off[1]+blocks[1][2])
    pl = [None]*len(adj); base = [0, 0]
    for b, o in zip(blocks, off):
        own = colours(b[0], b[2]); flip = col[o+b[2]]
        for v in range(len(b[0])): pl[o+v] = b[1][v] + base[own[v]^flip]
        for v in range(len(b[0])): assert col[o+v] == own[v]^flip
        c = [own.count(0), own.count(1)]
        base[0] += c[flip]; base[1] += c[1-flip]
    n = len(adj); lab = [pl[v] if col[v] == 0 else n-1-pl[v] for v in range(n)]
    check_alpha(adj, lab)
    return adj, pl, off

def u_block(word, places):
    adj = [[]]; prev = 0
    for c in word: prev = hang(adj, prev, c)
    return (adj, places, 0), prev

def start_of(X): return next(X[:m] for m in range(1, 9) if X[:m] in TABLE)

def order_two(G, X, rest, rest_counts_o, Y):
    """G(depth)->part; rest(place of b)->part; Y(place)->part"""
    P = start_of(X); c4, xd, places = TABLE[P]
    U, x = u_block(P, places)
    g = G(4); t = rest(xd); y = Y(rest_counts_o - 4)
    return assemble([g, U, t, y], [(0, g[2], 1, 0), (1, x, 2, t[2]), (1, 0, 3, y[2])])
def order_one(G, X, rY, Y):
    d, places = FIRST[X[0]]; U, x = u_block(X[0], places)
    p = colours(U[0]).count(0)-1-places[0]
    g = G(d); y = Y(p); a = (stretch(X[1:])[0], first_on(X[1:], rY), 0)
    return assemble([g, U, y, a], [(0, g[2], 1, 0), (1, 0, 2, y[2]), (1, x, 3, a[2])])
def part(w, pl): return (stretch(w)[0], pl, 0)
def G_stretch(w):                    # chosen node = first spine node, asked at depth d
    return lambda d: part(w, first_on(w, counts(w)[0]-1-d))

def theorem1(G, X, Y):
    assert good(G) and good(Y) and good(X[8:]) and '000' not in X
    o = counts(X)[1]; r = counts(Y)[0]           # arm: colour of X's first node is "r"
    o = counts(X)[1]; r_x = counts(X)[0]
    # r(Z) = nodes with the colour of the node next to u
    rX, oX = counts(X); rY, oY = counts(Y)
    if oX <= rY + 3:
        rest = X[len(start_of(X)):]
        res = order_two(G_stretch(G), X, lambda p: part(rest, first_on(rest, p)), oX, lambda p: part(Y, first_on(Y, p)))
        kind = 'II'
    else:
        res = order_one(G_stretch(G), X, rY, lambda p: part(Y, first_on(Y, p))); kind = 'I'
    assert len(res[0]) == 1+nn(G)+nn(X)+nn(Y)
    return kind, oX - rY

# class M'
def rn(T):
    """(r, o) of an arm T read from u: nodes of the colour of its node next to u, others; from the built tree"""
    col = colours(*arm_adj(T)); return col.count(0), col.count(1)
def arm_adj(T):
    """the arm as a tree, and its node next to u"""
    if isinstance(T, str): return stretch(T)[0], 0
    R, X, Y = T; adj, sp = stretch(R)
    u = len(adj); adj.append([sp[0]]); adj[sp[0]].append(u)
    for Z in (X, Y):
        a, root = arm_adj(Z); o = len(adj); adj += [[v+o for v in l] for l in a]; adj[u].append(o+root); adj[o+root].append(u)
    return adj, sp[-1]
def top(T): return T if isinstance(T, str) else T[0][::-1]       # read from the arm's root
def K(T):
    if isinstance(T, str): return 10**9
    R = T[0]; A, B = counts(R); return (B if (len(R)-1) % 2 else A) - 6
def side_cond(X, Y):
    t = rn(X)[1]-4; d = rn(Y)[0]-1-t
    return t >= 0 and d >= 0 and (t <= K(Y) or d <= K(Y))
def label(T, q):
    """part for arm T with its root on place q"""
    adj, root = arm_adj(T)
    if isinstance(T, str): return (adj, first_on(T, q), root)
    R, X, Y = T
    assert 0 <= q <= K(T)
    A, _ = counts(R)
    def G(depth):
        pl = piece(R, A-1-depth, q); return (stretch(R)[0], pl, 0)
    Xw = top(X); P = start_of(Xw); rest = Xw[len(P):]
    X1 = rest if isinstance(X, str) else (rest[::-1], X[1], X[2])
    oX = rn(X)[1]
    def Yb(p):
        a, ry = arm_adj(Y)
        if isinstance(Y, str) or p <= K(Y): return label(Y, p)
        l = label(Y, rn(Y)[0]-1-p); own = colours(l[0], l[2]); s = (own.count(0), own.count(1))
        return (l[0], [s[c]-1-v for c, v in zip(own, l[1])], l[2])
    def rst(xd):
        assert xd <= K(X1)
        return label(X1, xd)
    # order two with G = R: joins use node 0 (first spine node) of R
    res_adj, res_pl, off = order_two(G, Xw, rst, oX, Yb)
    far = off[0]+stretch(R)[1][-1]
    col = colours(res_adj, far)
    want = colours(adj, root)
    assert len(res_adj) == len(adj) and col.count(0) == want.count(0)
    assert res_pl[far] == q
    # return the part in the block order of res (same tree as arm_adj(T), renumbered)
    return (res_adj, res_pl, far)
