"""Picture for notes/proofs/even_branches_B_31dec.md: a small tree numbered by reader B's check program."""
import os, sys, random, math
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from matplotlib.patches import Arc
here = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(here, '../../notes/proofs/check_even_B'))
from lib import build
par = [0, 0, 1]; h = 3                                  # spine 0-1-2
def leg(v, k):
    a = len(par); par.append(v)
    if k == 2: par.append(a)
for v, legs in ((0, (2, 1)), (1, (2, 1, 1)), (2, (2, 2))):
    for k in legs: leg(v, k)
R = build(par, h, 'random', random.Random(5)); n = R['n']; num = R['num']
assert sorted(num) == list(range(n))
spine = set(R['spine']); cols = plt.cm.tab10.colors
colour = {v: 'black' for v in spine}
for k, (i, nodes, a) in enumerate(R['branches']):
    for w in nodes: colour[w] = cols[k % 10]
kids = {v: [c for c in range(1, n) if par[c] == v] for v in range(n)}
pos = {}; x = [0]
def lay(v, dep):
    ch = sorted(kids[v], key=lambda c: c in spine)
    xs = []
    for c in ch:
        if c not in spine: lay(c, dep+1); xs.append(pos[c][0])
    if v in spine:
        mine = sum(xs)/len(xs); pos[v] = (mine, -dep)
        for c in ch:
            if c in spine: lay(c, dep+1)
    else:
        if xs: pos[v] = (xs[0], -dep)
        else: pos[v] = (x[0], -dep); x[0] += 1
lay(0, 0)
fig, (A, B) = plt.subplots(2, 1, figsize=(11, 7), gridspec_kw=dict(height_ratios=[1, 1.3]))
for v in range(n):
    if v: A.plot(*zip(pos[v], pos[par[v]]), color='black' if v in spine else colour[v], lw=3 if v in spine else 1.5, zorder=1)
    A.scatter(*pos[v], s=330, color=colour[v], zorder=2); A.text(*pos[v], num[v], color='white', ha='center', va='center', fontsize=9, zorder=3)
A.axis('off'); A.set_title('spine thick and black (h = 3); each light branch one colour; numbers from the recipe', fontsize=11)
for v in range(1, n):
    a, b = sorted((num[v], num[par[v]]))
    B.add_patch(Arc(((a+b)/2, 0), b-a, b-a, theta1=0, theta2=180, color='black' if v in spine else colour[v], lw=2.5 if v in spine else 1.3))
for v in range(n):
    B.scatter(num[v], 0, s=230, color=colour[v], zorder=3); B.text(num[v], 0, num[v], color='white', ha='center', va='center', fontsize=8, zorder=4)
lens = sorted(abs(num[v]-num[par[v]]) for v in range(1, n))
err = max(abs(l-k-1) for k, l in enumerate(lens))
B.set_xlim(-1, n); B.set_ylim(-1, n/2+1); B.set_aspect('equal'); B.axis('off')
B.set_title('linear diagram: the k-th shortest edge has length within %d of k' % err, fontsize=11)
fig.tight_layout(); fig.savefig(os.path.join(here, '../../figures/even_branches_B.png'), dpi=150)
print(n, err, lens)
