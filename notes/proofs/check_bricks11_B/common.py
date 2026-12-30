# Reader B (bricks11): words, trees, blocks, stacking and the test from the definition.
import os, random, subprocess
HERE = os.path.dirname(os.path.abspath(__file__))
LAB = os.environ.get('LAB', os.path.join(HERE, 'lab'))
# branch below each spine node, as parent lists (node 0 is the spine node); same order as lab.cpp
PAR = {'0': [-1], '1': [-1, 0], '2': [-1, 0, 1], '3': [-1, 0, 1, 1], 'd': [-1, 0, 1, 2],
       'g': [-1, 0, 1, 1, 3], 'i': [-1, 0, 1, 2, 1, 4], 'j': [-1, 0, 1, 2, 1, 4, 4]}
def _oo(c):
    d = []
    for p in PAR[c]: d.append(0 if p < 0 else d[p] + 1)
    return sum(1 for x in d if x % 2 == 0), sum(1 for x in d if x % 2)
OO = {c: _oo(c) for c in PAR}
NN = {c: len(PAR[c]) for c in PAR}
DEEP = 'dgij'
def nodes(w): return sum(NN[c] for c in w)
def sides(w):
    s = [0, 0]
    for i, c in enumerate(w):
        a, b = OO[c]; s[i & 1] += a; s[1 - (i & 1)] += b
    return s

# ---------- random words
def rich(w):                      # lobster: no 000, no 8 in a row all 1/3 or 0,2 in turn
    s = ''.join(w)
    if '000' in s: return False
    for i in range(len(s) - 7):
        t = s[i:i + 8]
        if set(t) <= set('13') or t in ('02020202', '20202020'): return False
    return True

def word(rng, n, kind, first=None, last=None, e=None):
    """random stretch with at least n nodes (less than n + 7); e bounds the colour difference of initial parts"""
    alpha = DEEP if kind == 'deep' else '01231121'
    while True:
        w = []; diffs = [0]; tot = 0; stuck = 0
        while tot < n and stuck < 2000:
            for t in range(40):
                c = rng.choice(alpha) if not (first and not w) else first
                a, b = OO[c]
                nd = diffs[-1] + (a - b if len(w) % 2 == 0 else b - a)
                if kind != 'deep' and not rich(w[-7:] + [c]): continue
                if e is None or abs(nd) <= e or (first and not w): break
            else:                                    # dead end: take a few letters back
                stuck += 1
                for _ in range(rng.randrange(1, 10)):
                    if w: tot -= NN[w.pop()]; diffs.pop()
                continue
            w.append(c); diffs.append(nd); tot += NN[c]
        if tot < n: continue
        if last: w.append(last)
        if kind == 'deep' or rich(w): return ''.join(w)

# ---------- the labeller (only proposes)
_proc = None
def lab(w, p, q):
    global _proc
    if len(w) == 1 and w == '0': return [0]
    if _proc is None or _proc.poll() is not None:
        _proc = subprocess.Popen([LAB], stdin=subprocess.PIPE, stdout=subprocess.PIPE, text=True)
    _proc.stdin.write(f'{w} {p} {q}\n'); _proc.stdin.flush()
    out = _proc.stdout.readline().split()
    if not out or out[0] != 'OK': return None
    return list(map(int, out[1:]))

# ---------- trees
class Tree:
    def __init__(s): s.n = 0; s.ed = []
    def stretch(s, w):
        """add the stretch w; returns its nodes letter by letter"""
        out = []; prev = None
        for c in w:
            base = s.n; s.n += NN[c]
            for k, p in enumerate(PAR[c]):
                if p >= 0: s.ed.append((base + p, base + k))
            if prev is not None: s.ed.append((prev, base))
            prev = base; out.append((c, list(range(base, base + NN[c]))))
        return out
    def node(s): s.n += 1; return s.n - 1
    def edge(s, a, b): s.ed.append((a, b))
    def colour(s):
        adj = [[] for _ in range(s.n)]
        for a, b in s.ed: adj[a].append(b); adj[b].append(a)
        col = [-1] * s.n; col[0] = 0; st = [0]
        while st:
            a = st.pop()
            for b in adj[a]:
                if col[b] < 0: col[b] = 1 - col[a]; st.append(b)
                else: assert col[b] != col[a]
        assert min(col) >= 0 and len(s.ed) == s.n - 1
        assert max(map(len, adj)) <= 3
        s.col = col
        return col

class Block:
    """a piece: letters read from its first spine node to its last; a lone junction is the word '0'"""
    def __init__(s, letters):
        s.letters = list(letters)
        s.w = ''.join(c for c, _ in s.letters)
        s.nodes = [v for _, vs in s.letters for v in vs]
    @property
    def first(s): return s.letters[0][1][0]
    @property
    def last(s): return s.letters[-1][1][0]
    def counts(s, col):
        a = sum(col[v] for v in s.nodes); return [len(s.nodes) - a, a]

def side_of(blk, col, v):     # number of nodes of v's colour in the block
    return blk.counts(col)[col[v]]

def place_of(blk, col, v, req):          # req = ('P', place) or ('D', depth)
    k, x = req
    return x if k == 'P' else side_of(blk, col, v) - 1 - x

def label_block(blk, col, pf, pl):
    """places (within the block, per colour) with the first spine node on pf and the last on pl"""
    res = lab(blk.w, pf, pl)
    if res is None: return None
    return dict(zip(blk.nodes, res))

def stack(tree, line, lab_of):
    """line: blocks bottom to top; lab_of[i]: node -> place. returns global places"""
    col = tree.col; below = [0, 0]; pl = [None] * tree.n
    for i, b in enumerate(line):
        for v in b.nodes: pl[v] = below[col[v]] + lab_of[i][v]
        c = b.counts(col); below[0] += c[0]; below[1] += c[1]
    return pl

def is_alpha(tree, pl):
    n = tree.n; col = tree.col
    if any(p is None for p in pl): return False
    size = [col.count(0), col.count(1)]
    for c in (0, 1):
        if sorted(pl[v] for v in range(n) if col[v] == c) != list(range(size[c])): return False
    if sorted(pl[a] + pl[b] for a, b in tree.ed) != list(range(n - 1)): return False
    # and from the definition of an alpha-labelling: labels, lengths, threshold
    f = [size[0] - 1 - pl[v] if col[v] == 0 else size[0] + pl[v] for v in range(n)]
    if sorted(f) != list(range(n)): return False
    if sorted(abs(f[a] - f[b]) for a, b in tree.ed) != list(range(1, n)): return False
    k = size[0] - 1
    return all(min(f[a], f[b]) <= k < max(f[a], f[b]) for a, b in tree.ed)

# ---------- generic "list of requests" (used for 43.8 and 43.9)
class Req:
    def __init__(s, blk, first=None, last=None): s.blk, s.first, s.last = blk, first, last
    def flip(s):
        f = lambda r: None if r is None else (('D' if r[0] == 'P' else 'P'), r[1])
        return Req(s.blk, f(s.first), f(s.last))
def flip(reqs): return [r.flip() for r in reversed(reqs)]

def _dpair(blk, col, p, q):
    f, l = blk.first, blk.last
    sf, sl = side_of(blk, col, f), side_of(blk, col, l)
    if not (0 <= p < sf and 0 <= q < sl): return False
    for P, Q in ((p, q), (sf - 1 - p, sl - 1 - q)):
        mn, mx = min(P, Q), max(P, Q)
        if col[f] == col[l] and p == q: return False
        if mn <= 4 and (mn > 0 or mx >= 5): return True
    return False

def places_of(tree, r):
    """first and last places of the request; a missing end is chosen so that the pair is one the theorems give"""
    col = tree.col; b = r.blk
    pf = None if r.first is None else place_of(b, col, b.first, r.first)
    pl = None if r.last is None else place_of(b, col, b.last, r.last)
    if len(b.nodes) == 1: return 0, 0
    if pf is None or pl is None:
        for cand in (('D', 5), ('P', 5), ('P', 1), ('D', 1), ('P', 2), ('D', 2), ('D', 6), ('P', 6)):
            a = pf if pf is not None else place_of(b, col, b.first, cand)
            z = pl if pl is not None else place_of(b, col, b.last, cand)
            if _dpair(b, col, a, z): return a, z
        return None
    return pf, pl

def run_reqs(tree, reqs, spoil=None):
    """label every block, stack, test. returns (ok, places, why)"""
    col = tree.col; labs = []
    for r in reqs:
        b = r.blk
        if len(b.nodes) == 1: labs.append({b.nodes[0]: 0}); continue
        pp = places_of(tree, r)
        if pp is None: return False, None, ('no pair', b.w[:12], r.first, r.last)
        lb = label_block(b, col, *pp)
        if lb is None: return False, None, ('unlabelled', len(b.w), b.w[:12], pp)
        labs.append(lb)
    pl = stack(tree, [r.blk for r in reqs], labs)
    if spoil: pl = spoil(tree, pl)
    return is_alpha(tree, pl), pl, None

def swap_two(tree, pl):
    col = tree.col
    a = 0; pl = pl[:]
    for b in range(1, tree.n):
        if col[b] == col[a] and b != 1:
            s = lambda p: sorted(p[x] + p[y] for x, y in tree.ed)
            q = pl[:]; q[a], q[b] = q[b], q[a]
            if s(q) != s(pl): return q
    return pl
