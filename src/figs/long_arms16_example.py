"""figures/long_arms16_example.png: the scheme of a stack (LONG_ARMS_16.md) beside one real tree of the same shape and its
linear diagram, same colours.  The stretches are only a few nodes (the theorem asks millions): the picture shows how the
parts correspond, not that the sizes are allowed.  The labelling is searched here (each block takes consecutive numbers
on both sides, as in the stacking) and re-checked from the definition before it is drawn."""
import itertools, random, os
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Arc
H = os.path.dirname(os.path.abspath(__file__))
# blocks: stretches as lists of nodes (first node hangs at its lower junction end), with inner edges; junctions single nodes
def stretch(n, leaf=()):
    """a path of n - len(leaf) spine nodes, with one leaf at each listed spine position"""
    m = n - len(leaf); E = [(i, i + 1) for i in range(m - 1)] + [(p, m + k) for k, p in enumerate(leaf)]; return n, E, m - 1
SPEC = {'X': stretch(7, (2,)), 'Y': stretch(6, (1,)), 'S1': stretch(3), 'S2': stretch(2),
        'R0': stretch(4), 'R1': stretch(3), 'R2': stretch(3)}      # each R begins with its junction node
nodes, inner, n = {}, {}, 0
for k, (m, E, last) in SPEC.items():
    nodes[k] = list(range(n, n + m)); inner[k] = [(n + a, n + b) for a, b in E]; n += m
first = lambda k: nodes[k][0]; last = lambda k: nodes[k][SPEC[k][2]]
cross = [(first('X'), first('R0')), (first('Y'), first('R0')), (last('R0'), first('R1')),
         (first('S1'), first('R1')), (last('R1'), first('R2')), (first('S2'), first('R2'))]
E = cross + [e for k in SPEC for e in inner[k]]; root = last('R2')
adj = {v: [] for v in range(n)}
for a, b in E: adj[a].append(b); adj[b].append(a)
col = {0: 0}; order = [0]
for v in order:
    for u in adj[v]:
        if u not in col: col[u] = 1 - col[v]; order.append(u)
assert len(order) == n and len(E) == n - 1
block = {v: k for k in SPEC for v in nodes[k]}
junction = {first('R0'), first('R1'), first('R2')}

def label(line, budget=300000):
    lo, c, cum = {}, [0, 0], 0
    for k in line:
        size = [sum(col[v] == i for v in nodes[k]) for i in (0, 1)]
        lo[k] = (tuple(c), tuple(size), cum); c = [c[0] + size[0], c[1] + size[1]]; cum += len(nodes[k])
    place, used, sums, steps = {}, [set(), set()], set(), [0]
    par = {v: next((u for u in adj[v] if u in order[:i]), None) for i, v in enumerate(order)}
    def rec(i):
        if i == n: return True
        steps[0] += 1
        if steps[0] > budget: return False
        v = order[i]; k = block[v]; start, size, below = lo[k]; c = col[v]
        for p in range(start[c], start[c] + size[c]):
            if p in used[c]: continue
            u = par[v]
            if u is not None:
                s = p + place[u]
                if s in sums or not 0 <= s <= n - 2: continue
                if block[u] == k and not below <= s <= below + len(nodes[k]) - 2: continue
                sums.add(s)
            used[c].add(p); place[v] = p
            if rec(i + 1): return True
            used[c].discard(p); del place[v]
            if u is not None: sums.discard(s)
        return False
    return place if rec(0) else None

def find():
    orders = list(itertools.permutations(SPEC)); random.Random(1).shuffle(orders)
    for cap in (3000, 30000, 300000):
        for t, line in enumerate(orders):
            place = label(list(line), cap)
            if place: return list(line), place
    raise SystemExit('none found')
line, place = find()
f = {v: place[v] if col[v] == 0 else n - 1 - place[v] for v in range(n)}
assert sorted(f.values()) == list(range(n))
assert sorted(abs(f[a] - f[b]) for a, b in E) == list(range(1, n))          # graceful
assert len({(f[a] < f[b]) == (col[a] == 0) for a, b in E}) == 1             # alpha: one side below the other
print('checked: alpha-labelling of', n, 'nodes; blocks bottom to top', line)

C = {'S': '#d9822b', 'E': '#1f6fb2', 'R': '#9a9a9a', 'u': '#222222'}; Lt = {'S': '#fbe3c6', 'E': '#cfe3f6', 'R': '#e6e6e6', 'u': '#cccccc'}
kind = lambda k: {'S': 'S', 'X': 'E', 'Y': 'E', 'R': 'R', 'u': 'u'}[k[0]]
name = {'X': 'X', 'Y': 'Y', 'S1': 'S', 'S2': 'S′', 'R0': 'parent', 'R1': 'parent', 'R2': 'parent'}
fig = plt.figure(figsize=(14, 10.5)); gs = fig.add_gridspec(2, 2, height_ratios=[1.15, 1], width_ratios=[.75, 1.25], hspace=.05)

# the scheme: the three junctions down a diagonal
a = fig.add_subplot(gs[0, 0]); J = {'u2': (0, 0), 'u1': (1.3, -1.1), 'u0': (2.4, -2.3)}
def seg(p, q, c, lw, t, dx, ha):
    a.plot([p[0], q[0]], [p[1], q[1]], color=c, lw=lw, solid_capstyle='round')
    a.text((p[0] + q[0])/2 + dx, (p[1] + q[1])/2, t, ha=ha, va='center', fontsize=13)
seg((-.5, .8), J['u2'], C['R'], 4, 'parent', .15, 'left'); seg(J['u2'], J['u1'], C['R'], 4, 'parent', .15, 'left')
seg(J['u1'], J['u0'], C['R'], 4, 'parent', .15, 'left'); seg(J['u2'], (-1.0, -.8), C['S'], 5, 'S′', -.15, 'right')
seg(J['u1'], (.0, -2.3), C['S'], 6, 'S', -.15, 'right')
seg(J['u0'], (1.4, -4.0), C['E'], 5, 'X', -.15, 'right'); seg(J['u0'], (3.3, -3.9), C['E'], 5, 'Y', .15, 'left')
for p in J.values(): a.plot(*p, 'o', color=C['u'], ms=9, zorder=3)
a.set_xlim(-1.7, 4.1); a.set_ylim(-4.4, 1.2); a.axis('off'); a.set_title('the scheme: a stack', fontsize=15)

# the real tree, laid out the same way
pos = {first('R2'): (4, 0), first('R1'): (7, -2), first('R0'): (10.6, -3.9)}
def along(k, start, step):
    m, Ei, lv = SPEC[k]; x, y = start
    for i in range(lv + 1): pos[nodes[k][i]] = (x + step[0]*i, y + step[1]*i)
    for p, q in inner[k]:
        if q not in pos: px, py = pos[p]; pos[q] = (px + (.95 if k != 'Y' else .15), py - (.35 if k != 'Y' else 1.0))
along('R2', (4, 0), (-.8, .65)); along('R1', (7, -2), (-1.0, .65)); along('R0', (10.6, -3.9), (-.9, .5))
along('S2', (2.9, -.9), (-.9, -.8)); along('S1', (6.2, -3.1), (-.8, -.95))
along('X', (9.8, -4.8), (-.95, -.55)); along('Y', (11.6, -4.7), (.95, -.55))
a = fig.add_subplot(gs[0, 1])
for p, q in E:
    same = block[p] == block[q]
    a.plot(*zip(pos[p], pos[q]), color=C[kind(block[p])] if same else 'black', lw=4 if same else 2.5, ls='-' if same else (0, (2, 1.2)), zorder=1)
def dot(a, x, y, v, s):
    if v == root: a.scatter(x, y, s=s*1.9, color='none', edgecolor='#c0392b', lw=3, zorder=2)
    k = 'u' if v in junction else kind(block[v]); a.scatter(x, y, s=s, color=C[k], edgecolor='black', lw=1, zorder=3)
    a.text(x, y, f[v], ha='center', va='center', fontsize=11, fontweight='bold', color='white' if k in 'uE' else 'black', zorder=4)
for v in range(n): dot(a, *pos[v], v, 420)
for k, (dx, dy) in {'S2': (-.9, .1), 'S1': (-.9, .1), 'X': (-.2, .8), 'Y': (.3, .8), 'R2': (1.2, .45), 'R1': (.8, .75), 'R0': (.8, .75)}.items():
    xs = [pos[v] for v in nodes[k]]; a.text(sum(p[0] for p in xs)/len(xs) + dx, sum(p[1] for p in xs)/len(xs) + dy, name[k], fontsize=14, ha='center', bbox=dict(fc=Lt[kind(k)], ec='none', pad=3))
a.text(pos[root][0] - .7, pos[root][1], 'root', color='#c0392b', ha='right', va='center', fontsize=13)
a.autoscale_view(); a.margins(.08); a.set_aspect('equal'); a.axis('off'); a.set_title('a real tree of that shape, %d nodes' % n, fontsize=15)

a = fig.add_subplot(gs[1, :]); at = {x: v for v, x in f.items()}
s = 0
while s < n:
    e = s
    while e + 1 < n and block[at[e+1]] == block[at[s]] and col[at[e+1]] == col[at[s]]: e += 1
    k = block[at[s]]; a.add_patch(Rectangle((s - .48, -1.6), e - s + .96, 2.2, fc=Lt[kind(k)], ec='white', zorder=0))
    if k in name: a.text((s + e)/2, -1.2, name[k], ha='center', va='center', fontsize=12 if k[0] != 'R' else 9)
    s = e + 1
for p, q in E:
    l, r = sorted((f[p], f[q])); same = block[p] == block[q]
    a.add_patch(Arc(((l + r)/2, 0), r - l, (r - l)*.55, theta1=0, theta2=180, color=C[kind(block[p])] if same else 'black', lw=2.6 if same else 1.8, ls='-' if same else (0, (3, 1.6))))
for x in range(n): dot(a, x, 0, at[x], 360)
a.set_xlim(-.8, n - .2); a.set_ylim(-1.7, n*.29); a.axis('off'); a.set_title('the same labelling as a linear diagram', fontsize=15)
fig.text(.5, .04, 'Same colour, same part: orange the small stretches (S′ shorter than S), blue the two end stretches, grey parent stretches, black junctions.\n'
         'Dotted edges join two parts. Each part fills one block of numbers at each end of the line. Sizes are for showing only: the theorem asks far longer stretches.',
         ha='center', fontsize=12.5)
fig.savefig(H + '/../../figures/long_arms16_example.png', dpi=110, bbox_inches='tight', facecolor='white')
