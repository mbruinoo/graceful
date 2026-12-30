"""Clock of 2 numbers, a 28-node tree: fix most numbers, move 7 separate leaves (notes/proofs/step_B_30dec.md).
python3 src/figs/step_B.py   (counts everything it draws, writes figures/step_B.png)"""
import itertools, random
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from collections import Counter
L = 14; E = [(i, i+1) for i in range(L-1)]+[(i, L+i) for i in range(L)]
I = [L+i for i in range(1, L, 2)]                       # leaves of one colour: the free nodes
goal = (sum(i % 2 for i in range(2*L)), sum(i % 2 for i in range(1, 2*L)))
count = lambda x: (sum(x), sum((x[a]+x[b]) % 2 for a, b in E))     # (nodes numbered 1, odd edges); mod 2 the sign does not matter
def law(x):
    c = Counter(); sol = None
    for y in itertools.product((0, 1), repeat=len(I)):
        z = x[:]
        for u, v in zip(I, y): z[u] = v
        c[count(z)] += 1
        if count(z) == goal: sol = z
    return c, sol
for seed in range(1000):
    r = random.Random(seed); x = [r.randrange(2) for _ in range(2*L)]
    c, sol = law(x)
    if sol and len(c) >= 14: break
assert sol and count(sol) == goal and len({(a+b) % 2 for a, b in c}) == 1       # one of the two colours of the chessboard only
fig, ax = plt.subplots(1, 2, figsize=(14, 5.4), dpi=130, gridspec_kw=dict(width_ratios=[1.75, 1]))
a = ax[0]; P = {i: (i, 0) for i in range(L)} | {L+i: (i, 1.1) for i in range(L)}
for dy, z, ttl in ((2.6, None, '1. Numbers 0 or 1 at random on the grey nodes. The orange nodes stay free.'),
                   (0, sol, f'2. One choice on the orange nodes: {goal[0]} nodes numbered 1, {goal[1]} edges of odd length, as wanted.')):
    for u, v in E:
        odd = z and (z[u]+z[v]) % 2
        a.plot([P[u][0], P[v][0]], [P[u][1]+dy, P[v][1]+dy], color='#1b1b1b' if odd else '#b5b5b5', lw=2.6 if odd else 1.6, zorder=1)
    for v, (p, q) in P.items():
        f = v in I; a.scatter([p], [q+dy], s=330, color='#F0A93B' if f else '#DADADA', edgecolor='#444', zorder=2)
        a.text(p, q+dy-.01, '?' if f and z is None else str((z or x)[v]), ha='center', va='center', fontsize=12, zorder=3)
    a.text(-.4, dy+1.62, ttl, fontsize=11.5)
a.text(-.4, -.62, 'black: edge of odd length    grey: edge of even length', fontsize=10.5, color='#444')
a.set_xlim(-.6, L-.4); a.set_ylim(-.8, 4.6); a.axis('off')
b = ax[1]; X = [p for p, _ in c]; Y = [q for _, q in c]; par = (sum(goal)) % 2
x0, x1, y0, y1 = min(X)-1, max(X)+1, min(Y)-1, max(Y)+1
for p in range(x0, x1+1):
    for q in range(y0, y1+1):
        if (p+q) % 2 != par: b.plot(p, q, 'x', color='#c4c4c4', ms=6)
        elif (p, q) not in c: b.plot(p, q, 'o', mfc='none', mec='#9db7d5', ms=5)
b.scatter(X, Y, s=[26*c[p, q]+20 for p, q in zip(X, Y)], color='#5B9BD5', zorder=2)
b.scatter(*goal, s=420, facecolor='none', edgecolor='#D9480F', lw=2.6, zorder=3)
b.set_xlabel('nodes numbered 1'); b.set_ylabel('edges of odd length')
b.set_title(f'3. All {2**len(I)} choices. Bigger dot: more choices.\nRing: the counts wanted. Cross: never possible.', fontsize=11.5)
b.set_xticks(range(x0, x1+1)); b.set_yticks(range(y0, y1+1)); [b.spines[s].set_visible(False) for s in ('top', 'right')]
fig.tight_layout(); fig.savefig('figures/step_B.png'); print(seed, goal, dict(c))
