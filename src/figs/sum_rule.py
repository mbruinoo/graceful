"""Two pieces of 5 edges, mod 5, cut at two nodes: all new nodes of one weight, and one different.
python3 src/figs/sum_rule.py   (searches every difference, checks, draws figures/sum_rule.png)"""
import os, sys
sys.path.insert(0, 'notes/proofs/check_gracious6_B'); sys.dont_write_bytecode = True
from two6 import solve1
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt

L, S, Y = (), ((), (), ()), ((), ((),))          # a leaf; a node with three leaves; a node with a leaf and a 2-edge path
k = 5
def lab(f, t):                                   # u (number 0) carries a leaf, w (number t, other colour) carries f
    return solve1([(0, 0, (L,)), (1, t, (f,))], k)
assert [t for t in range(k) if lab(S, t) is None] == [1, 2, 3, 4]
assert all(lab(Y, t) is not None for t in range(k))
POS = {'S': [(0, 0), (2.2, 0), (2.2, -1.2), (1.3, -2.4), (2.2, -2.4), (3.1, -2.4)],
       'Y': [(0, 0), (2.2, 0), (2.2, -1.2), (1.5, -2.4), (2.9, -2.4), (2.9, -3.6)]}
PAR = {'S': [(0, 2), (2, 3), (2, 4), (2, 5)], 'Y': [(0, 2), (2, 3), (2, 4), (4, 5)]}
fig, ax = plt.subplots(1, 2, figsize=(11, 5.8), dpi=170)
for a, key, f, t, title in ((ax[0], 'S', S, 0, 'all five new nodes have the same weight mod 5:\nonly equal numbers at the cuts work (0 and 0)'),
                            (ax[1], 'Y', Y, 2, 'one kind of new node differs:\nevery difference works (here 0 and 2)')):
    x = lab(f, t)                                # x[0]: the leaf at u; x[1:]: the branch at w
    num = [0, t] + [None] * 4
    new = [0, 0] + x[1:]
    leaf = 6
    P = POS[key] + [(0, -1.2)]
    num = [0, t] + x[1:] + [x[0]]
    edges = PAR[key][:]; edges[0] = (1, 2); edges.append((0, 6))
    nbr = {i: [] for i in range(7)}
    for p, q in edges + [(0, 1)]:
        nbr[p].append(q); nbr[q].append(p)
    col = {0: 0}; todo = [0]
    for v in todo:
        for w in nbr[v]:
            if w not in col: col[w] = 1 - col[v]; todo.append(w)
    lengths = [(num[p] - num[q]) % k if col[p] else (num[q] - num[p]) % k for p, q in edges]
    assert sorted(lengths) == sorted(num[2:]) == list(range(k))
    a.plot([P[0][0], P[1][0]], [0, 0], color='#888888', lw=2, ls=':')
    for (p, q), d in zip(edges, lengths):
        a.plot([P[p][0], P[q][0]], [P[p][1], P[q][1]], color='#F0A93B', lw=3.5, zorder=1)
        a.text((P[p][0] + P[q][0]) / 2, (P[p][1] + P[q][1]) / 2, str(d), ha='center', va='center', fontsize=10, zorder=2,
               bbox=dict(boxstyle='round,pad=.15', fc='white', ec='#F0A93B'))
    for i in range(7):
        a.scatter(*P[i], s=520, color='#DDDDDD' if col[i] else 'white', edgecolors='#5B9BD5' if i < 2 else '#F0A93B', linewidths=2.5, zorder=3)
        a.text(*P[i], str(num[i]), ha='center', va='center', fontsize=12, zorder=4)
        if i > 1:
            w = len(nbr[i]) * (1 if col[i] else -1)
            a.text(P[i][0] + .2, P[i][1] + .25, 'weight %+d' % w, fontsize=8, color='#555555')
    a.text(0, .35, 'cut u', ha='center', fontsize=9); a.text(2.2, .35, 'cut w', ha='center', fontsize=9)
    a.set_title(title, fontsize=11); a.axis('off'); a.set_xlim(-.7, 4); a.set_ylim(-4.2, .9)
fig.text(.5, .02, 'orange: the new piece (numbers mod 5 in nodes, lengths on edges; grey = up node).  Weight = degree, plus if up, minus if down; +1 and -4 are equal mod 5.', ha='center', fontsize=9)
plt.tight_layout(rect=(0, .04, 1, 1)); plt.savefig('figures/sum_rule.png')
