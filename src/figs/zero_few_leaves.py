#!/usr/bin/env python3
"""Figure of notes/zero_few_leaves.md. Top: the two low parts of section 3 (f = 2 rounds of squares), places on two rows.
Bottom: a real tree (made by src/glue/few_zero/end_to_end.py, k = 2), its graceful labelling with v on 0, and the linear diagram.
Both are re-checked here."""
import os, sys
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Arc
here = os.path.dirname(os.path.abspath(__file__))
BL, OR, GR, RD = '#2a6fbb', '#d9731a', '#8a8a8a', '#c0262d'
def squares(f, x0, y0):
    E = []
    for r in range(f):
        for i in range(2*r+1):
            y = y0 + r*r + (i+r) % (2*r+1); b = x0 + r*r - r
            E += [(b+i, y), (b+2*r+1+i, y)]
    return sorted(set(E))
fig = plt.figure(figsize=(14, 13))
def rows(ax, zig, sq, far, title, v, labels):
    sums = sorted(a+b for a, b in zig+sq); assert sums == list(range(len(sums)))
    mx = max(max(a, b) for a, b in zig+sq) + 1
    for E, c, lw in ((sq, OR, 1.8), (zig, BL, 2.6)):
        for a, b in E: ax.plot([a, b], [1, 0], color=c, lw=lw, zorder=1)
    for (x, y), t, dx, c in far:
        ax.annotate('', (x+dx, .5), (x, y), arrowprops=dict(arrowstyle='->', color=c, lw=1.8), zorder=1)
        ax.text(x+dx+.1, .5, t, color=c, fontsize=10, va='center')
    for s, y in ((0, 1), (1, 0)):
        for q in {e[s] for e in zig+sq}:
            ax.plot(q, y, 'o', ms=17, mfc='white', mec='k', zorder=2); ax.text(q, y, str(q), ha='center', va='center', fontsize=9, zorder=3)
    for (x, y), t in labels: ax.text(x, y+(.22 if y else -.22), t, ha='center', va='center', fontsize=12, color=RD, weight='bold')
    ax.text(-1.2, 1, 'X', fontsize=13, va='center'); ax.text(-1.2, 0, 'Y', fontsize=13, va='center')
    ax.set_xlim(-1.5, mx+1.6); ax.set_ylim(-.45, 1.45); ax.axis('off'); ax.set_title(title, fontsize=11.5, loc='left')
ax = fig.add_axes([.03, .77, .42, .19])
p = 2; zig = [(0, 0), (1, 0), (1, 1), (2, 1)]
rows(ax, zig, squares(2, p, p), [], 'Start A: a path of 4 edges from v to x, then two arms.\nAll places filled, sums 0 to 11 once each', None, [((0, 1), 'v'), ((2, 1), 'x')])
ax = fig.add_axes([.48, .77, .5, .19])
z = 12; zig = [((i+1)//2, i//2) for i in range(z)] + [(0, z)]; 
rows(ax, zig, squares(2, z//2+1, z//2), [((6, 1), 'jump', 6.2, BL)], 'Start B: a path of 12 edges from v, and the other neighbour u.\nThe edge v\u2013u has the sum 12; sums 0 to 20 once each', None, [((0, 1), 'v'), ((12, 0), 'u')])

E = [(0,34),(0,36),(1,21),(1,36),(2,32),(2,35),(3,31),(3,34),(3,35),(4,31),(4,33),(5,28),(5,30),(6,28),(7,33),(8,32),(9,25),(9,30),(10,27),(10,29),(11,26),(11,29),(12,23),(12,25),(13,22),(13,27),(14,24),(14,26),(19,16),(19,18),(20,15),(20,18),(21,17),(22,16),(23,15),(24,17)]
N = 36; A = {i: [] for i in range(N+1)}
for a, b in E: A[a].append(b); A[b].append(a)
assert len(E) == N and sorted(abs(a-b) for a, b in E) == list(range(1, N+1)) and all(A.values())
st, seen = [0], {0}
while st:
    for b in A[st.pop()]:
        if b not in seen: seen.add(b); st.append(b)
assert len(seen) == N+1
inn = set(range(15, 25))
def col(a, b):
    if {a, b} == {1, 21}: return RD
    k = (a in inn) + (b in inn); return [BL, GR, OR][k]
hub = next(a for a in A if len(A[a]) == 3)
# the three legs from the hub
legs = []
for b in A[hub]:
    w = [b]; pr = hub
    while len(A[w[-1]]) == 2: nx = [c for c in A[w[-1]] if c != pr][0]; pr = w[-1]; w.append(nx)
    legs.append(w)
legs.sort(key=len); P = {hub: (0, 0)}
long_ = next(l for l in legs if 0 in l); rest = [l for l in legs if l is not long_]
row = 17
def snake(l, x0, y0, sgn):
    for i, a in enumerate(l):
        r, c = divmod(i, row); P[a] = (x0 + sgn*((c if r % 2 == 0 else row-1-c) + 1), y0 - 1.0*r)
snake(long_, 0, 0, 1)
for l, y in zip(rest, (1.0, 2.0)): snake(l, 0, y, 1)
ax = fig.add_axes([.03, .43, .95, .29])
for a, b in E: ax.plot([P[a][0], P[b][0]], [P[a][1], P[b][1]], color=col(a, b), lw=3.2 if col(a, b) == RD else 2.4, zorder=1)
for a, (x, y) in P.items():
    ax.plot(x, y, 'o', ms=21, mfc='#fff3b0' if a == 0 else 'white', mec='k', zorder=2); ax.text(x, y, str(a), ha='center', va='center', fontsize=10, zorder=3)
ax.text(P[0][0], P[0][1]-.42, 'v', color=RD, fontsize=13, weight='bold', ha='center')
ax.axis('off'); ax.margins(.03, .12)
ax.set_title('A real tree with 36 edges, three leaves, and v on 0. Blue: outer part, every leaf and branch node. Orange: inner part, bare paths only.\nGrey: joins. Red: the one edge from the outer to the inner part that is set in advance (1\u201321)', fontsize=11.5, loc='left')
ax = fig.add_axes([.03, .02, .95, .38])
for a, b in E:
    c = col(a, b); a, b = sorted((a, b)); ax.add_patch(Arc(((a+b)/2, 0), b-a, (b-a)*.9, theta1=0, theta2=180, color=c, lw=2.6 if c == RD else 1.5))
for i in range(N+1):
    ax.plot(i, 0, 'o', ms=14, mfc='#fff3b0' if i == 0 else 'white', mec=OR if i in inn else 'k', zorder=3); ax.text(i, 0, str(i), ha='center', va='center', fontsize=8, zorder=4)
ax.set_xlim(-1, N+1); ax.set_ylim(-1, N*.45+1); ax.axis('off'); ax.set_title('Its linear diagram, same colours', fontsize=11.5, loc='left')
fig.savefig(os.path.join(here, '..', '..', 'figures', 'zero_few_leaves.png'), dpi=95)
print('checked and drawn; branch node', hub, 'legs', [len(l) for l in legs])
