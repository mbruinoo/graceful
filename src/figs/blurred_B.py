"""figures/blurred_B_units.png: a 19-node tree cut and numbered as in notes/proofs/blurred_B_31dec.md."""
import os, random, sys
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Arc
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '../../notes/proofs/check_blurred_B'))
from lib import *

n, D, s = 19, 3, 4
for seed in range(2000):                                  # first seed giving two units and few unpaired nodes
    rng = random.Random(seed)
    adj = tree('random', n, D, rng); col = colours(adj)
    ch, parts, rem, par = chunks(adj, s); U, lone, sp = units(adj, ch, col)
    if len(U) == 2: break
lab = number(n, s, U, [0, 1])
assert sorted(lab) == list(range(n))                      # one-to-one onto 0..n-1
unit = {v: u for u, (lo, hi) in enumerate(U) for v in lo + hi}
chunk = {v: i for i, c in enumerate(ch) for v in c}
kind = {}
for v in range(1, n):
    w = par[v]; L = abs(lab[v] - lab[w])
    if v in unit and w in unit and chunk[v] == chunk[w]:
        a = unit[v]; assert n - 1 - 2 * a * s - 2 * s < L <= n - 1 - 2 * a * s
        kind[v] = a
    elif v in unit and w in unit: assert unit[v] != unit[w]; kind[v] = 'join'
    else: kind[v] = 'other'
blue = ['#1f5fa8', '#5aa6e0']; red = ['#b3452c', '#ee9a5a']
colour, seen = {}, [0, 0]
for u in (0, 1):
    for i in sorted({chunk[v] for v in unit if unit[v] == u}):
        colour[i] = (blue, red)[u][seen[u]]; seen[u] += 1
nc = lambda v: colour.get(chunk.get(v), '#999999') if v in unit else '#999999'
ec = {0: '#1f5fa8', 1: '#b3452c', 'join': '#222222', 'other': '#999999'}
ls = {0: '-', 1: '-', 'join': '--', 'other': ':'}

fig, (a1, a2) = plt.subplots(2, 1, figsize=(10, 8), dpi=200, gridspec_kw={'height_ratios': [1, 1]})
depth = [0] * n; x = [0.0] * n; nxt = [0]
def place(v):
    kids = [w for w in adj[v] if w != par[v]]
    for w in kids: depth[w] = depth[v] + 1; place(w)
    if kids: x[v] = sum(x[w] for w in kids) / len(kids)
    else: x[v] = nxt[0]; nxt[0] += 1
place(0)
for v in range(1, n):
    w = par[v]; k = kind[v]
    a1.plot([x[v], x[w]], [-depth[v], -depth[w]], color=ec[k], ls=ls[k], lw=2.4 if k in (0, 1) else 1.6, zorder=1)
for v in range(n):
    a1.scatter(x[v], -depth[v], s=330, color=nc(v), zorder=2)
    a1.text(x[v], -depth[v], str(lab[v]), ha='center', va='center', color='white', fontsize=10, zorder=3)
a1.axis('off')
a1.set_title('A tree of 19 nodes: chunks of 4 nodes; blue chunks form the unit in slot 0, red in slot 1', fontsize=11)
for v in range(1, n):
    p, q = sorted((lab[v], lab[par[v]])); k = kind[v]
    a2.add_patch(Arc(((p + q) / 2, 0), q - p, q - p, theta1=0, theta2=180, color=ec[k], ls=ls[k],
                     lw=2.0 if k in (0, 1) else 1.3))
for v in range(n):
    a2.scatter(lab[v], 0, s=230, color=nc(v), zorder=3)
    a2.text(lab[v], 0, str(lab[v]), ha='center', va='center', color='white', fontsize=8.5, zorder=4)
a2.set_xlim(-.8, n - .2); a2.set_ylim(-.8, (n - 1) / 2 + .8); a2.set_aspect('equal'); a2.axis('off')
w = [sorted(abs(lab[v] - lab[par[v]]) for v in kind if kind[v] == a) for a in (0, 1)]
a2.set_title(f'Its linear diagram. Lengths inside slot 0: {w[0]} (window 11..18); inside slot 1: {w[1]} (window 3..10).\n'
             'Dashed: edges joining the two units. Grey, dotted: edges at left-over nodes.', fontsize=10)
plt.tight_layout()
plt.savefig(os.path.join(HERE, '../../figures/blurred_B_units.png'))
print(w, seed)
