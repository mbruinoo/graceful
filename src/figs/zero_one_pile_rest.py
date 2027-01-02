#!/usr/bin/env python3
"""figures/zero_one_pile_rest.png: one pile p, v five edges away, no helper branch.  The small number q1 and the node y that pays.  Labelling re-checked here."""
import os, matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Arc
num = {'p': 0, 'q1': 2, 'q2': 12, 'q3': -1, 'q4': 13, 'v': -2, 'y': 10, 'z': 5}
par = {'q1': 'p', 'q2': 'q1', 'q3': 'q2', 'q4': 'q3', 'v': 'q4', 'y': 'v', 'z': 'y'}
pile = [x for x in range(1, 14) if x not in num.values()]
E = [(a, b, abs(num[a]-num[b])) for a, b in par.items()]
assert sorted([l for *_, l in E]+pile) == list(range(1, 16)) and len(set(num.values())) == 8 and min(num.values()) == num['v']
S = 2   # every number two up: v on 0
G, B, O, K, R = '#9aa0a6', '#1f77b4', '#e07b00', '#333333', '#2a9d3a'
col = {'q1': O, 'y': O, 'v': R, 'z': B}
ec = {'q1': O, 'q2': O, 'y': O, 'z': B}
fig, (a, b) = plt.subplots(2, 1, figsize=(12, 9.6), gridspec_kw={'height_ratios': [1, 2.1]})
pos = {'p': (0, 0), 'q1': (1.6, 0), 'q2': (3.2, 0), 'q3': (4.8, 0), 'q4': (6.4, 0), 'v': (8, 0), 'y': (9.6, 0), 'z': (11.2, 0)}
for u, w in par.items(): a.plot(*zip(pos[u], pos[w]), color=ec.get(u, K), lw=2.6, zorder=1); m = [(s+t)/2 for s, t in zip(pos[u], pos[w])]; a.text(m[0], .1, str(abs(num[u]-num[w])), ha='center', color=ec.get(u, K), fontsize=12)
for i, x in enumerate(pile):
    X = -1.75+.5*i; a.plot([0, X], [0, -1.15], color=G, lw=1.2, zorder=0); a.scatter([X], [-1.15], s=330, color='white', edgecolor=G, zorder=2); a.text(X, -1.15, str(x+S), ha='center', va='center', fontsize=10, color='#555')
for u, (x, y) in pos.items():
    a.scatter([x], [y], s=620, color='white', edgecolor=col.get(u, K), lw=2.4, zorder=3); a.text(x, y, str(num[u]+S), ha='center', va='center', fontsize=12, zorder=4); a.text(x, .36, {'q1': 'q₁', 'q2': 'q₂', 'q3': 'q₃', 'q4': 'q₄'}.get(u, u), ha='center', fontsize=12, color=col.get(u, K))
a.set_xlim(-2.2, 12); a.set_ylim(-1.5, .7); a.axis('off')
a.set_title('p has the pile (grey, its leaves); v is five edges away and gets 0. Small figures: lengths of the edges', fontsize=12)
def arc(x, y, c, lw, z): b.add_patch(Arc(((x+y)/2, 0), abs(x-y), abs(x-y)*.95, theta1=0, theta2=180, color=c, lw=lw, zorder=z))
for x in pile: arc(S, x+S, G, .9, 0)
for u, w in par.items():
    x, y = num[u]+S, num[w]+S; arc(x, y, ec.get(u, K), 2.3, 2); b.text((x+y)/2, abs(x-y)*.475+.09, str(abs(x-y)), ha='center', fontsize=11, color=ec.get(u, K), bbox=dict(fc='white', ec='none', pad=.6), zorder=3)
inv = {num[u]+S: u for u in num}
for x in range(16):
    u = inv.get(x); c = col.get(u, K) if u else G
    b.scatter([x], [0], s=300, color='white', edgecolor=c, lw=2.2, zorder=4); b.text(x, 0, str(x), ha='center', va='center', fontsize=10, zorder=5)
    if u: b.text(x, -.62, {'q1': 'q₁', 'q2': 'q₂', 'q3': 'q₃', 'q4': 'q₄'}.get(u, u), ha='center', fontsize=12, color=c)
b.set_xlim(-.7, 15.7); b.set_ylim(-1.0, 7.9); b.axis('off')
b.set_title('The same tree as a linear diagram. Orange: q₁ gets the small number, y pays for it; blue: the leaf at half of y (seen from p)', fontsize=12)
plt.tight_layout(); out = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'figures', 'zero_one_pile_rest.png'); plt.savefig(out, dpi=110); print('ok', os.path.normpath(out))
