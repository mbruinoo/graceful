#!/usr/bin/env python3
"""A tree with three piles, v on 0: the start of notes/zero_piles_linear.md (blue), and the first leaves of the site y (orange).
The labelling is found here by an exact search with the start prescribed, and re-checked from the edges."""
import os
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Arc
from ortools.sat.python import cp_model
v, w, t1, t2, y, A, B = range(7)
E = [(v, w), (v, t1), (w, t2), (t1, y), (t2, A), (w, B)]; n = 7; leaves = {}
for p, k in ((y, 6), (A, 5), (B, 4)):
    leaves[p] = list(range(n, n+k)); E += [(p, n+i) for i in range(k)]; n += k
N = n-1; m = cp_model.CpModel(); f = [m.NewIntVar(0, N, '') for _ in range(n)]; L = []
m.AddAllDifferent(f)
for a, b in E: l = m.NewIntVar(1, N, ''); m.AddAbsEquality(l, f[a]-f[b]); L.append(l)
m.AddAllDifferent(L)
for x, k in ((v, 0), (w, N), (t2, 1), (t1, N-2), (y, N-1), (leaves[y][0], 2), (leaves[y][1], 3)): m.Add(f[x] == k)
for p in leaves: [m.Add(f[a] < f[b]) for a, b in zip(leaves[p], leaves[p][1:])]
s = cp_model.CpSolver(); s.parameters.num_workers = 1; s.parameters.random_seed = 1
assert s.Solve(m) in (cp_model.OPTIMAL, cp_model.FEASIBLE)
num = [s.Value(x) for x in f]
assert sorted(num) == list(range(N+1)) and sorted(abs(num[a]-num[b]) for a, b in E) == list(range(1, N+1)) and num[v] == 0
BL, OR, GY = '#2a6fbb', '#d9731a', '#9a9a9a'
pos = {v: (0, 0), w: (-1.5, .3), t1: (1.5, .3), t2: (-2.9, .9), y: (3, 0), A: (-4.3, .3), B: (-1.9, -1.1)}
for p, (x0, y0), c in ((y, (4.4, 1.25), (0, -.5)), (A, (-5.7, 1.3), (0, -.5)), (B, (-3.1, -2.1), (.8, 0))):
    for i, l in enumerate(leaves[p]): pos[l] = (x0+c[0]*i, y0+c[1]*i)
first = set(leaves[y][:2]); start = {v, w, t1, t2}
def col(a, b): return BL if a in start and b in start else OR if b in first else GY
fig = plt.figure(figsize=(13, 9.6)); X = fig.add_axes((.02, .55, .96, .40)); Z = fig.add_axes((.02, .03, .96, .47))
names = {v: 'v', w: 'w', t1: 't₁', t2: 't₂', y: 'y'}
fill = lambda x: '#dbe8f6' if x in start else '#fbe3cf' if x == y or x in first else 'white'
for a, b in E: X.plot(*zip(pos[a], pos[b]), color=col(a, b), lw=2.6, zorder=1)
for x in range(n):
    X.scatter(*pos[x], s=430, color=fill(x), edgecolor='black', zorder=2); X.text(*pos[x], str(num[x]), ha='center', va='center', fontsize=11, zorder=3)
    if x in names: X.text(pos[x][0]+(.05 if x != y else .0), pos[x][1]-.43, names[x], ha='center', fontsize=14, style='italic')
X.set_xlim(-6.2, 5); X.set_ylim(-2.5, 1.7); X.axis('off')
X.set_title(f'a tree with three piles and {N} edges, v on 0', fontsize=13)
Z.plot([0, N], [0, 0], color='#bbbbbb', lw=1, zorder=0)
for a, b in sorted(E, key=lambda e: col(*e) != GY):
    p, q = sorted((num[a], num[b])); Z.add_patch(Arc(((p+q)/2, 0), q-p, (q-p)*.62, theta1=0, theta2=180, color=col(a, b), lw=2.4 if col(a, b) != GY else 1.3))
for x in range(n):
    Z.scatter(num[x], 0, s=290, color=fill(x), edgecolor='black', zorder=2); Z.text(num[x], 0, str(num[x]), ha='center', va='center', fontsize=10, zorder=3)
    if x in names: Z.text(num[x], -.95, names[x], ha='center', fontsize=14, style='italic')
Z.set_xlim(-.7, N+.7); Z.set_ylim(-1.4, N*.31+.4); Z.axis('off')
Z.set_title(f'its linear diagram. Blue: lengths {N}, {N-1}, {N-2}. Orange: y pays {N-3}, {N-4} with leaves on 2, 3; with a large pile it could go on', fontsize=12)
fig.savefig(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'figures', 'zero_piles_linear.png'), dpi=105)
