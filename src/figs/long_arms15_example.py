"""The scheme of long_arms15.png beside one real small tree of the same shape, with its linear diagram.
The tree (28 nodes) is far below the theorem's sizes: it shows which part is which, not the theorem's inequalities.
The two cut stretches and the other parts are stacked as blocks as in section 2.3, first row, of
notes/proofs/long_arms_15_B_29dec.md; a SAT solver (pip install python-sat matplotlib) finds the numbers, and the labelling
is re-checked from the definition. It takes the first size in the list that works."""
import os
from pysat.solvers import Solver
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Arc
H = os.path.dirname(os.path.abspath(__file__))
grey, orange, blue, green, black = '#8a8a8a', '#d9822b', '#2270b0', '#3c8f5c', '#222222'
def tree(SL, XL, YL, KL):
    global pos, part, E, col, n, adj, parts, nodes, S, X, Y, RK, uK, K1, K2, RN, uN, RB, uB, top, uT
    pos, part, E, col = [], [], [], {}
    def node(name, x, y, parent=None):
        pos.append((x, y)); part.append(name); v = len(pos) - 1
        if parent is not None: E.append((parent, v))
        return v
    def chain(name, start, pts):
        out = []; p = start
        for x, y in pts: p = node(name, x, y, p); out.append(p)
        return out
    top = chain('top', None, [(13, 11.6), (13, 10.8)])
    uT = node('uT', 13, 10, top[-1])
    RK = chain('RK', uT, [(9, 9)]); uK = node('uK', 6, 8, RK[-1])
    K1 = chain('K1', uK, [(5.3 - .7*i, 7 - i) for i in range(KL)]); K2 = chain('K2', uK, [(6.7 + .7*i, 7 - i) for i in range(KL)])
    for name_, ch_, dx_ in (('K1', K1, .9), ('K2', K2, -.9)):
        for i in range(1, KL, 3): node(name_, pos[ch_[i]][0] + dx_, pos[ch_[i]][1] - .1, ch_[i])
    RN = chain('RN', uT, [(16, 9)]); uN = node('uN', 18, 8, RN[-1])
    S = chain('S', uN, [(17 - i, 7.2 - .8*i) for i in range(SL)])
    RB = chain('RB', uN, [(19, 7.2), (20, 6.4)]); uB = node('uB', 21, 5.6, RB[-1])
    def stretch_(name, length, x0, y0, dx, dy):
        """a lobster stretch: a spine of `length` nodes with a leaf on every third one"""
        out = chain(name, uB, [(x0 + dx*i, y0 + dy*i) for i in range(length)])
        for i in range(1, length, 3): node(name, x0 + dx*i + (.9 if dx < 0 else -.9), y0 + dy*i - .1, out[i])
        return out
    X = stretch_('X', XL, 20, 4.8, -.95, -.62)
    Y = stretch_('Y', YL, 22, 4.8, .95, -.62)
    n = len(pos)
    adj = [[] for _ in range(n)]
    for a, b in E: adj[a].append(b); adj[b].append(a)
    col = {0: 0}; st = [0]
    while st:
        v = st.pop()
        for u in adj[v]:
            if u not in col: col[u] = 1 - col[v]; st.append(u)
    parts = list(dict.fromkeys(part))
    nodes = {p: [v for v in range(n) if part[v] == p] for p in parts}


def descendants_cut(stretch, k):
    """a stretch cut in two: the root piece is its first k spine nodes (nearest the junction), with what they carry"""
    spine = {'S': S, 'X': X, 'Y': Y}[stretch]; top_ = set(spine[:k])
    low = [v for v in nodes[stretch] if v in top_ or (v not in spine and any(u in top_ for u in adj[v]))]
    return low, [v for v in nodes[stretch] if v not in low]

def build(P, kp, ks, above, kup):
    """blocks bottom to top as in section 2.3 (first row) and [B8] 2.4: the k-th edge sits on the k-th boundary"""
    F = 'X' if P == 'Y' else 'Y'; PA, PC = descendants_cut(P, kp); SA, SC = descendants_cut('S', ks)
    if not (PA and PC and SA and SC): return None
    K = nodes['RK'] + nodes['uK'] + nodes['K1'] + nodes['K2']
    line = [PA, nodes['uB'], nodes['RB'], SA, nodes['uN'], nodes['RN'], nodes['uT'], nodes['top'], SC, PC]
    inner = line + [nodes[F]] if above else [nodes[F]] + line
    blocks = inner + [K] if kup else [K] + inner
    blk = {v: i for i, bl in enumerate(blocks) for v in bl}
    cross = {}
    for i, j in E:
        if blk[i] != blk[j]: cross[(i, j)] = None
    def one(x, y):
        hit = [e for e in cross if {blk[e[0]], blk[e[1]]} == {x, y}]
        assert len(hit) == 1; return hit[0]
    d = 0 if above else 1                  # the F-edge: at the top of P's line, or between F and P's line
    on = [(0, 1), (1, 2), (2, 4), (3, 4), (4, 5), (5, 6), (6, 7), (3, 8), (0, 9)]
    on = [(x + d, y + d) for x, y in on] + ([(1, 10)] if above else [(2, 0)]) + [(6 + d, 11)]
    below = []; c = [0, 0]
    for bl in blocks:
        below.append(tuple(c))
        for v in bl: c[col[v]] += 1
    need = {}
    # boundary of each edge, in the order listed in `on`
    seats = [d + i for i in range(9)] + ([9 + d] if above else [0]) + [10]
    if not kup:                             # K below: everything shifts by one, K's edge takes the lowest boundary
        on = [(x + 1, y + 1) for x, y in on[:-1]] + [(d + 7, 0)]; seats = [k + 1 for k in seats[:-1]] + [0]
    for (x, y), k in zip(on, seats): need[one(x, y)] = sum(below[k + 1]) - 1
    assert len(need) == len(cross) == len(blocks) - 1
    rng_ = {v: range(below[blk[v]][col[v]], below[blk[v]][col[v]] + sum(col[u] == col[v] for u in blocks[blk[v]])) for v in range(n)}
    want = {frozenset(e): q for e, q in need.items()}
    var = {}; cl = []; top_ = [0]
    def new():
        top_[0] += 1; return top_[0]
    def at_most_one(ls):
        cl.extend([-a_, -b_] for i_, a_ in enumerate(ls) for b_ in ls[i_+1:])
    for v in range(n):
        for x in rng_[v]: var[v, x] = new()
        cl.append([var[v, x] for x in rng_[v]]); at_most_one([var[v, x] for x in rng_[v]])
    for c_ in (0, 1):
        for x in range(sum(col[v] == c_ for v in range(n))):
            at_most_one([var[v, x] for v in range(n) if col[v] == c_ and (v, x) in var])
    uses = {}
    for u, v in E:
        w = want.get(frozenset((u, v))); here = {}
        for x in rng_[u]:
            for y in rng_[v]:
                if w is not None:
                    if x + y != w: cl.append([-var[u, x], -var[v, y]])
                else:
                    if x + y not in here: here[x + y] = new(); uses.setdefault(x + y, []).append(here[x + y])
                    cl.append([-var[u, x], -var[v, y], here[x + y]])
        if w is not None: uses.setdefault(w, []).append(new()); cl.append([uses[w][-1]])
    for ls in uses.values(): at_most_one(ls)
    with Solver(name='cadical153', bootstrap_with=cl) as sv:
        if not sv.solve(): return None
        sol = sv.get_model()
    return {v: x for (v, x), i_ in var.items() if sol[i_ - 1] > 0}

def first():
    for SL, XL, YL, KL in ((5, 12, 9, 6), (5, 13, 9, 7), (6, 15, 10, 7), (5, 15, 10, 8), (6, 17, 11, 9), (7, 18, 12, 10)):
        tree(SL, XL, YL, KL)
        for above, kup in ((False, True), (True, True), (False, False), (True, False)):
            for P in ('Y', 'X'):
                for kp in range(1, (XL if P == 'X' else YL)):
                    for ks in (1, 2):
                        pl = build(P, kp, ks, above, kup)
                        if pl: return (P, kp, ks, above, kup, SL, XL, YL, KL), pl
        print('none at', SL, XL, YL, KL, flush=True)
    raise SystemExit('no labelling')
found, pl = first()
a0 = sum(1 for v in range(n) if col[v] == 0)
f = [pl[v] if col[v] == 0 else n - 1 - pl[v] for v in range(n)]
assert sorted(f) == list(range(n))
assert sorted(abs(f[a] - f[b]) for a, b in E) == list(range(1, n))
assert len(E) == n - 1 and all(min(f[a], f[b]) < a0 <= max(f[a], f[b]) for a, b in E)   # an alpha-labelling

C = {'top': grey, 'uT': black, 'RK': grey, 'uK': black, 'K1': green, 'K2': green, 'RN': grey, 'uN': black,
     'S': orange, 'RB': grey, 'uB': black, 'X': blue, 'Y': blue}
def ecol(a, b):
    pa, pb = part[a], part[b]
    for p in (pa, pb):
        if p in ('K1', 'K2', 'S', 'X', 'Y'): return C[p]
    return grey
W = 22.0
xs_, ys_ = [q[0] for q in pos], [q[1] for q in pos]
x0, x1, y0, y1 = min(xs_) - 1.2, max(xs_) + 1.2, min(ys_) - .9, max(ys_) + .7
h_tree = W*(y1 - y0)/(x1 - x0); H_arc = .36; h_lin = W*(n*H_arc/2 + 2.2)/(n + 1); h_top = W*.5*760/1400
fig = plt.figure(figsize=(W, h_top + h_tree + h_lin + 3))
total = h_top + h_tree + h_lin + 3
def axes(bottom, height, width=1.0): return fig.add_axes([(1 - width)/2, bottom/total, width, height/total])
a0x = axes(h_tree + h_lin + 3, h_top, .5); a0x.imshow(plt.imread(H + '/../../figures/long_arms15.png')); a0x.axis('off')
a = axes(h_lin + 2, h_tree); a.set_title('One real tree of this shape (%d nodes), with an α-labelling' % n, fontsize=24)
def dot(a, x, y, v, s, fs):
    a.scatter(x, y, s=s, color=C[part[v]], edgecolor='black', lw=1, zorder=3)
    a.text(x, y, f[v], ha='center', va='center', fontsize=fs, fontweight='bold', color='white', zorder=4)
for u, v in E: a.plot(*zip(pos[u], pos[v]), color=ecol(u, v), lw=5, zorder=1)
for v in range(n): dot(a, *pos[v], v, 800, 14)
def at(v, dx, dy, t, c): a.text(pos[v][0] + dx, pos[v][1] + dy, t, fontsize=22, color=c, ha='center')
at(top[0], -2.0, -.1, 'top: the root', grey); at(uT, 0, -.8, 'T', black); at(RN[0], .6, .25, 'w', grey)
at(uN, 1.8, 0, 'N: lopsided', black); at(S[len(S)//2], -1.6, .1, 'S: short', orange); at(RB[0], .6, .1, 'v', grey)
at(uB, .8, 0, 'B', black); at(X[len(X)//2], -1.3, .3, 'X', blue); at(Y[len(Y)//2], 1.3, .3, 'Y', blue)
at(uK, 0, -2.2, 'K', green)
a.set_xlim(x0, x1); a.set_ylim(y0, y1); a.axis('off')
a = axes(1.4, h_lin)
a.set_title('The same labelling as a linear diagram: same colours. The two pieces of S sit between the two pieces of %s' % found[0], fontsize=22)
where = {f[v]: v for v in range(n)}
for u, v in E:
    p, q = sorted((f[u], f[v]))
    a.add_patch(Arc(((p + q)/2, 0), q - p, (q - p)*H_arc*2/2, theta1=0, theta2=180, color=ecol(u, v), lw=2, zorder=1))
for x in range(n): dot(a, x, 0, where[x], 250, 9)
a.set_xlim(-1, n); a.set_ylim(-1.2, n*H_arc/2 + 1); a.axis('off')
fig.text(.5, .4/total, 'This tree only shows the shape and the stacking. The theorem needs stretches of millions of nodes.\n'
         'The blocks are stacked as in section 2.3, first row; the numbers in each block are found by search and checked.',
         ha='center', fontsize=21)
fig.savefig(H + '/../../figures/long_arms15_example.png', dpi=90, bbox_inches='tight', facecolor='white')
print('ok: %d nodes, alpha-labelling checked; P, root-piece sizes: %s' % (n, found))
