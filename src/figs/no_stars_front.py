"""figures/no_stars_front.png (the block of 25 edges, its tripling, a real tree of 61 nodes) and
figures/no_stars_balance.png (the 7-node tree for Theorem 2).  For notes/proofs/no_stars_front_B_31dec.md.
Every labelling drawn is re-checked here."""
import math, os, random, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from matplotlib.patches import Arc, Rectangle
OUT = os.path.join(os.path.dirname(__file__), '..', '..', 'figures')

# small graph helpers (no graph library needed)
class Graph:
    def __init__(s, n, E=()):
        s.adj = [[] for _ in range(n)]
        for a, b, *_ in E: s.add(a, b)
    def add(s, a, b): s.adj[a].append(b); s.adj[b].append(a)
    def deg(s, x): return len(s.adj[x])
    def reach(s, a):
        seen, todo = {a}, [a]
        while todo:
            for y in s.adj[todo.pop()]:
                if y not in seen: seen.add(y); todo.append(y)
        return seen
def is_tree(n, E): return len(E) == n - 1 and len(Graph(n, E).reach(0)) == n
def layout(G):
    """radial layout from a centre of the tree: each branch gets an angle proportional to its number of leaves"""
    def far(a):
        par, order = {a: None}, [a]
        for x in order:
            for y in G.adj[x]:
                if y != par[x]: par[y] = x; order.append(y)
        return order[-1], par
    a, _ = far(0); b, par = far(a); path = [b]
    while par[path[-1]] is not None: path.append(par[path[-1]])
    root = path[len(path)//2]
    kids = lambda x, p: [y for y in G.adj[x] if y != p]
    size = lambda x, p: sum(size(y, x) for y in kids(x, p)) or 1
    pos = {}
    def place(x, p, lo, hi, depth):
        th = (lo + hi)/2; pos[x] = (depth*math.cos(th), depth*math.sin(th))
        total = sum(size(y, x) for y in kids(x, p)); leaf = 0
        for y in kids(x, p):
            w = (hi - lo)*size(y, x)/total; step = 1
            if not kids(y, x): step = 1 + .55*(leaf % 3); leaf += 1     # stagger sibling leaves
            place(y, x, lo, lo + w, depth + step); lo += w
    place(root, None, 0, 2*math.pi, 0)
    return pos

N = 60
COL = {'uv': '#666666', 'a': '#c0392b', 'b': '#1f6fb2', 'c': '#e08e0b', 'rest': '#b5b5b5'}
# an edge of the front as (low i, high j, part, level): it joins the numbers i and N-j, its place is i+j
def front(K):
    E = [(0, 0, 'uv', 0)] + [(0, j, 'uv', 0) for j in range(1, 6)] + [(i, 0, 'uv', 0) for i in range(6, 12)]
    for k in range(K):
        q = 3**k
        for r in range(q):
            E += [(4*q + r, t*q + r, 'a', k) for t in range(8, 20)]
            E += [(t*q + r, 7*q + r, 'b', k) for t in [*range(17, 28), 30]]
            E += [(15*q + r, 20*q + r, 'c', k)]
    return E

F = front(1)
E = [(i, N - j, p) for i, j, p, _ in F]
used = {x for a, b, _ in E for x in (a, b)}
freeY = [x for x in range(N + 1) if x not in used]
freeD = sorted(set(range(1, N + 1)) - {b - a for a, b, _ in E}, reverse=True)
def complete(seed):
    rng = random.Random(seed)
    G = Graph(N + 1, E); R = []
    for d in freeD:
        c = [(a, a + d) for a in range(N + 1 - d) if (a in freeY or a + d in freeY)
             and a + d not in G.reach(a) and all(x not in freeY or G.deg(x) < 4 for x in (a, a + d))]
        if not c: return None
        c.sort(key=lambda e: (G.deg(e[0]) > 0) and (G.deg(e[1]) > 0))
        e = rng.choice(c[:max(1, sum(1 for a, b in c if not (G.deg(a) and G.deg(b))))])
        G.add(*e); R.append((*e, 'rest'))
    return G, R
for seed in range(10000):
    got = complete(seed)
    if got: break
G, R = got; E += R
assert is_tree(N + 1, E) and sorted(b - a for a, b, _ in E) == list(range(1, N + 1))
assert all(a in freeY or b in freeY for a, b, _ in R)        # no extra edge among the parts
print('61-node tree graceful, seed', seed, '; grey nodes', len(freeY), 'grey edges', len(R))

fig, ax = plt.subplots(4, 1, figsize=(15, 19), gridspec_kw=dict(height_ratios=[4.2, 1.5, 5.2, 3.6]))
def arc(A, x, y, col, lw=1.5, h=.75):
    A.add_patch(Arc(((x + y)/2, 0), abs(y - x), abs(y - x)*h, theta1=0, theta2=180, color=col, lw=lw))
# 1. the block: low numbers on the left, high numbers on the right, the line broken in the middle
A = ax[0]; X = lambda j: 56 - j
for i, j, p, _ in F: arc(A, i, X(j), COL[p])
own = {}
for i, j, p, _ in F:
    for key in (('l', i), ('h', j)):
        if key not in own or p != 'uv': own[key] = p
for side, i in own:
    x = i if side == 'l' else X(i)
    A.scatter(x, 0, s=34, color=COL[own[side, i]], zorder=3)
    lab = str(i) if side == 'l' else ('N' if i == 0 else f'N−{i}')
    A.text(x, -1.1, lab, ha='center', va='top', fontsize=8, rotation=90)
A.plot([-1, 57], [0, 0], color='#dddddd', lw=.8, zorder=0); A.text(33, -1.1, '· · ·', ha='center', va='top', fontsize=14)
A.set_xlim(-1, 57); A.set_ylim(-4.5, 22.5); A.axis('off')
A.set_title('The block of 25 edges (red, blue, orange) on top of the start (grey). Low numbers left, high numbers right; the middle of the line is cut out.\n'
            'Red: the star at 4 with 12 leaves. Blue: the star at N−7 with 12 leaves. Orange: the one edge 15 to N−20.', fontsize=11)
# 2. which part takes which place, for K = 1, 2, 3
A = ax[1]
for row, K in enumerate((1, 2, 3)):
    for i, j, p, k in front(K):
        A.add_patch(Rectangle((i + j, -row), .9, .75, color=COL[p], alpha=[1, .6, .35][k] if p != 'uv' else 1))
    A.text(-2, -row + .35, f'K = {K}', ha='right', va='center', fontsize=10)
    A.plot([12*3**K]*2, [-row - .05, -row + .85], color='black', lw=1.2)
A.set_xlim(-9, 345); A.set_ylim(-2.2, 1); A.set_yticks([]); A.set_xticks([0, 12, 36, 108, 324])
for s in ('left', 'right', 'top'): A.spines[s].set_visible(False)
A.set_title('Places (N minus the length) taken by the front. Full colour: the first block; paler: its 3 copies, then its 9 copies. Black tick: 12·3^K, up to which nothing is missing.', fontsize=11)
# 3. the real tree
own = {}
for a, b, p in E:
    for x in (a, b):
        if p != 'rest': own[x] = p if own.get(x, 'uv') == 'uv' else own[x]
pos = layout(G); A = ax[2]
for a, b, p in E: A.plot(*zip(pos[a], pos[b]), color=COL[p], lw=2.4 if p != 'rest' else 1.2, zorder=1)
for x in range(N + 1):
    A.scatter(*pos[x], s=240, color='white', edgecolor=COL[own.get(x, 'rest')], lw=2, zorder=2)
    A.text(*pos[x], str(x), ha='center', va='center', fontsize=8, zorder=3)
A.axis('off'); A.set_title('A real tree of 61 nodes, gracefully labelled, containing all the parts for K = 1 (N = 60). Colours as above; light grey is the rest of the tree.', fontsize=11)
A = ax[3]
for a, b, p in E: arc(A, a, b, COL[p], 1.6 if p != 'rest' else .7, .9)
for x in range(N + 1): A.scatter(x, 0, s=18, color=COL[own.get(x, 'rest')], zorder=3); A.text(x, -1.7, str(x), ha='center', fontsize=7)
A.set_xlim(-1, 61); A.set_ylim(-3, 28); A.axis('off')
A.set_title('Its linear diagram. The coloured arcs have the lengths 60, 59, ..., 25 (the 36 longest) and 23.', fontsize=11)
plt.tight_layout(); plt.savefig(os.path.join(OUT, 'no_stars_front.png'), dpi=110)

# Theorem 2: the 7-node tree
T = [(0, 6), (0, 5), (1, 5), (1, 4), (2, 4), (3, 4)]
H = Graph(7, T); assert is_tree(7, T) and sorted(b - a for a, b in T) == list(range(1, 7))
w = {x: H.deg(x) - 2 for x in range(7)}; t = {x: min(x, 6 - x) for x in range(7)}
assert sum(w[x]*t[x] for x in range(7)) <= -3
colour = lambda x: {1: '#c0392b', 0: '#999999', -1: '#2e8b57'}[w[x]]
fig, ax = plt.subplots(1, 2, figsize=(13, 3.8))
pos = {6: (0, 0), 0: (1, 0), 5: (2, 0), 1: (3, 0), 4: (4, 0), 2: (5, .6), 3: (5, -.6)}
A = ax[0]
for a, b in T: A.plot(*zip(pos[a], pos[b]), color='#444444', lw=1.5, zorder=1)
for x in range(7):
    A.scatter(*pos[x], s=520, color='white', edgecolor=colour(x), lw=3, zorder=2); A.text(*pos[x], str(x), ha='center', va='center', zorder=3)
    A.text(pos[x][0], pos[x][1] - .38, f't={t[x]}', ha='center', fontsize=9, color=colour(x))
A.set_xlim(-.4, 5.4); A.set_ylim(-1.3, 1.1); A.axis('off'); A.set_title('the tree: red counts +1, grey 0, green −1 (leaves)', fontsize=11)
A = ax[1]
for a, b in T: arc(A, a, b, '#444444', 1.5, .8)
for x in range(7):
    A.scatter(x, 0, s=420, color='white', edgecolor=colour(x), lw=3, zorder=3); A.text(x, 0, str(x), ha='center', va='center', zorder=4)
    A.text(x, -.65, f't={t[x]}', ha='center', fontsize=9, color=colour(x))
A.set_xlim(-.5, 6.5); A.set_ylim(-1.3, 2.7); A.axis('off'); A.set_title('its linear diagram: t = distance from the nearer end', fontsize=11)
fig.suptitle('Weighted sum of t: 2 (red) − 0 − 2 − 3 (leaves) = −3 ≤ −3.  Yet the one red node sits farther out than the leaves do on average (2 against 5/3).', fontsize=11)
plt.tight_layout(); plt.savefig(os.path.join(OUT, 'no_stars_balance.png'), dpi=130)
