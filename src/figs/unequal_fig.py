"""Picture for UNEQUAL.md: a small tree with one short stretch between two branch nodes and four long legs, built in rows from both ends; re-checked before drawing."""
import random, math, collections
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Arc
W = 5
def beginning(r):
    """random rows that end in balance with 5 numbers, each with one edge up; nodes of degree 1, 2, 3; no cycle"""
    rows = [1]; F = 0; free = [1, 0]; side = 0; st = [0]; ups = [0]; E = []; par = {}
    def find(x):
        while par.setdefault(x, x) != x: x = par[x]
        return x
    for t in range(16):
        n = rows[-1]; A = free[side]-n; D = F-A-free[1-side]; m = r.choice((n, n, n, n+1, n+1, n-1)); m = min(max(m, 1), 6)
        dn = [0]*n; up = [0]*m; z = D; e = []
        want = [2-u if r.random() > .1 else r.choice((1-u, 3-u)) for u in ups]; want = [max(0, x) for x in want]
        while z-D < sum(want):
            c = [(x, z-x) for x in range(n) if 0 <= z-x < m and dn[x] < want[x] and up[z-x] < 2]
            c = [q for q in c if find((side, A+q[0])) != find((1-side, free[1-side]+q[1]))]
            if not c: return None
            q = min(c, key=lambda q: up[q[1]]*2+r.random()*2.6); dn[q[0]] += 1; up[q[1]] += 1; e.append(q); z += 1
            par[find((side, A+q[0]))] = find((1-side, free[1-side]+q[1]))
        if dn != want : return None
        E += [((side, A+x), (1-side, free[1-side]+y)) for x, y in e]; F += len(e); free[1-side] += m; rows.append(m); side = 1-side; ups = up
        if m == W and t > 4 and up == [1]*W and F == free[side]-W+free[1-side]+2 and r.random() < .5: return rows, E, side, free, F
    return None
def join(a, b):
    rows, E, s, f, F = a; rows2, E2, s2, g, F2 = b; A, B = f[s]-W, f[1-s]; C, D = g[s2]-W, g[1-s2]; N = F+F2
    m = lambda v: (s, A+C+W-1-v[1]) if v[0] == s2 else (1-s, B+D-1-v[1])
    G = [tuple(sorted((v[1] if v[0] == 0 else N-v[1]) for v in e)) for e in E+[(m(x), m(y)) for x, y in E2]]
    return N, G, rows+rows2[-2::-1]
def shape(N, G):
    if sorted(y-x for x, y in G) != list(range(1, N+1)): return None
    ad = collections.defaultdict(list)
    for x, y in G: ad[x].append(y); ad[y].append(x)
    if sorted(ad) != list(range(N+1)) or max(map(len, ad.values())) > 3: return None
    c = [x for x in ad if len(ad[x]) == 3]
    if len(c) != 2: return None
    legs = []; short = None
    for v in c:
        for x in ad[v]:
            p, l = v, [x]
            while len(ad[x]) == 2: p, x = x, next(y for y in ad[x] if y != p); l.append(x)
            if x in c:
                if x == v: return None
                short = [v]+l
            else: legs.append([v]+l)
    if short is None or len(legs) != 4 or 1+len(short)+sum(len(l)-1 for l in legs) != N+2: return None
    return ad, c, short, legs
r = random.Random(4); pool = []; best = None
for i in range(40000000):
    b = beginning(r)
    if b: pool.append(b)
    if b and len(pool) > 1:
        for o in r.sample(pool, min(400, len(pool))):
            for q in ((b, o), (o, b)):
                N, G, rows = join(*q); s = shape(N, G)
                if s and 3 <= len(s[2]) <= 6 and min(map(len, s[3])) >= 8 and N <= 90: best = (N, G, rows, s); break
            if best: break
    if best: break
print(i, len(pool)); N, G, rows, (ad, c, short, legs) = best
print('N', N, 'short stretch', short, 'legs', [len(l)-1 for l in legs], 'rows', rows)
col = {}; C = ['#2a6fbb', '#2f8f6b', '#8e5bb5', '#c98a1b']
ecol = {}
for i, l in enumerate(legs):
    for x, y in zip(l, l[1:]): ecol[frozenset((x, y))] = C[i]; col[y] = C[i]
for x, y in zip(short, short[1:]): ecol[frozenset((x, y))] = '#c0392b'; col[y] = '#c0392b'
for v in c: col[v] = '#222'
pos = {}; lo = 0; hi = N; low = 0 in range(0, 1)
for i, n in enumerate(rows):
    for j in range(n):
        x = lo+j if i % 2 == 0 else hi-j
        pos[x] = (j-(n-1)/2, -i)
    if i % 2 == 0: lo += n
    else: hi -= n
if any(abs(pos[x][1]-pos[y][1]) != 1 for x, y in G): raise SystemExit('rows')
fig = plt.figure(figsize=(14, 14)); g = fig.add_gridspec(2, 2, height_ratios=[2.4, 1], width_ratios=[1, 1.2]); a = fig.add_subplot(g[0, 0]); t = fig.add_subplot(g[0, 1]); d = fig.add_subplot(g[1, :])
for x, y in G: a.plot(*zip(pos[x], pos[y]), color=ecol[frozenset((x, y))], lw=3 if ecol[frozenset((x, y))] == '#c0392b' else 1.5)
for x in pos: a.plot(*pos[x], 'o', ms=15, color=col[x], zorder=3); a.text(*pos[x], str(x), color='w', ha='center', va='center', fontsize=7, zorder=4)
a.set_title('1. In rows: the short red stretch lies in five rows,\nthe four long legs wind above, beside and below it', fontsize=12)
T = {}; 
for i, x in enumerate(short): T[x] = (i*1.0, 0)
for l in legs:
    left = l[0] == short[0]; k = [m for m in legs if m[0] == l[0]].index(l); s = 1 if k == 0 else -1; X0, _ = T[l[0]]; sg = -1 if left else 1
    for j, x in enumerate(l[1:]): T[x] = (X0+sg*(.6+.5*(j % 6 if (j//6) % 2 == 0 else 5-j % 6)), s*(.9+(j//6)*.7))
for x, y in G: t.plot(*zip(T[x], T[y]), color=ecol[frozenset((x, y))], lw=3 if ecol[frozenset((x, y))] == '#c0392b' else 1.5)
for x in T: t.plot(*T[x], 'o', ms=14, color=col[x], zorder=3); t.text(*T[x], str(x), color='w', ha='center', va='center', fontsize=7, zorder=4)
t.set_title('2. The same tree: a stretch of %d edges, legs of %s edges' % (len(short)-1, ', '.join(str(len(l)-1) for l in legs)), fontsize=12)
for x, y in G: q = ecol[frozenset((x, y))]; d.add_patch(Arc(((x+y)/2, 0), y-x, (y-x)*.62, theta1=0, theta2=180, color=q, lw=2.2 if q == '#c0392b' else 1))
for x in ad: d.plot(x, 0, 'o', ms=8 if x in c else 4, color=col[x], zorder=3)
for x in range(0, N+1, 10): d.text(x, -2.2, str(x), ha='center', fontsize=9)
d.set_xlim(-1, N+1); d.set_ylim(-4, N*.32); d.set_title('3. Its linear diagram: edges of length 1 to %d, once each' % N, fontsize=12)
for z in (a, t, d): z.axis('off')
fig.tight_layout(); fig.savefig('figures/unequal.png', dpi=100)
