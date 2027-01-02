#!/usr/bin/env python3
"""D(4,5), where the middle node can not carry 0 (11 is prime), and the same tree with one leaf more at the middle, where it can.
Both facts are re-checked here. For notes/zero_many_piles.md."""
import os
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Arc
from ortools.sat.python import cp_model
def solve(E, fixed):
    n = len(E)+1; N = n-1; m = cp_model.CpModel(); f = [m.NewIntVar(0, N, '') for _ in range(n)]; L = []
    m.AddAllDifferent(f)
    for a, b in E: l = m.NewIntVar(1, N, ''); m.AddAbsEquality(l, f[a]-f[b]); L.append(l)
    m.AddAllDifferent(L)
    for k, x in fixed.items(): m.Add(f[k] == x)
    s = cp_model.CpSolver(); s.parameters.num_workers = 1; r = s.Solve(m); assert r in (cp_model.INFEASIBLE, cp_model.OPTIMAL, cp_model.FEASIBLE)
    return None if r == cp_model.INFEASIBLE else [s.Value(x) for x in f]
# 0 = v, 1 = p, 2 = q, 3..6 leaves at p, 7..11 leaves at q, (12 = the new leaf c at v)
E1 = [(0, 1), (0, 2)]+[(1, i) for i in range(3, 7)]+[(2, i) for i in range(7, 12)]; E2 = E1+[(0, 12)]
assert solve(E1, {0: 0}) is None and solve(E1, {}) is not None
num = [0, 2, 12, 5, 9, 6, 8, 1, 4, 3, 11, 7, 10]
assert sorted(num) == list(range(13)) and sorted(abs(num[a]-num[b]) for a, b in E2) == list(range(1, 13))
BL, OR, GR, RD = '#2a6fbb', '#d9731a', '#3a8f4d', '#c0392b'
pos = {0: (0, 0), 1: (-1.3, 0), 2: (1.3, 0), 12: (0, 1)}
for i in range(4): pos[3+i] = (-2.5, 1.2-.8*i)
for i in range(5): pos[7+i] = (2.5, 1.4-.7*i)
col = lambda a, b: GR if b == 12 else RD if a == 0 else OR if a == 1 else BL
fig = plt.figure(figsize=(13, 8.4)); ax = [fig.add_axes(r) for r in ((.01, .5, .47, .41), (.5, .5, .47, .41), (.03, .03, .94, .42))]
for A, E, lab, t in ((ax[0], E1, None, 'D(4,5): v can NOT carry 0 (4 + 5 + 2 = 11 is prime)'), (ax[1], E2, num, 'one leaf c more at v: now v carries 0')):
    for a, b in E: A.plot(*zip(pos[a], pos[b]), color=col(a, b), lw=2.4, zorder=1)
    for x in {y for e in E for y in e}:
        A.scatter(*pos[x], s=520, color='white', edgecolor='black', zorder=2)
        A.text(*pos[x], str(lab[x]) if lab else {0: 'v', 1: 'p', 2: 'q'}.get(x, ''), ha='center', va='center', fontsize=12, zorder=3)
    if lab:
        for x, s, dx, dy in ((0, 'v', 0, -.42), (1, 'p', 0, -.42), (2, 'q', 0, -.42), (12, 'c', .38, 0)): A.text(pos[x][0]+dx, pos[x][1]+dy, s, ha='center', va='center', fontsize=13, style='italic')
    A.set_title(t, fontsize=13); A.set_xlim(-3, 3); A.set_ylim(-1.75, 1.85); A.axis('off')
A = ax[2]; A.plot([0, 12], [0, 0], color='#bbbbbb', lw=1, zorder=0)
for a, b in E2:
    x, y = sorted((num[a], num[b])); A.add_patch(Arc(((x+y)/2, 0), y-x, (y-x)*.62, theta1=0, theta2=180, color=col(a, b), lw=2.2))
for i, x in enumerate(num):
    A.scatter(x, 0, s=330, color='white', edgecolor='black', zorder=2); A.text(x, 0, str(x), ha='center', va='center', fontsize=11, zorder=3)
    if i in (0, 1, 2, 12): A.text(x, -.52, 'vpq'[i] if i < 3 else 'c', ha='center', fontsize=13, style='italic')
A.set_xlim(-.5, 12.5); A.set_ylim(-.8, 4); A.axis('off')
A.set_title('its linear diagram: lengths 1 to 12, each once.  Red: v to p (length 2) and v to q (length 12).  Green: v to c (length 10).', fontsize=12)
fig.savefig(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'figures', 'zero_many_piles.png'), dpi=110)
