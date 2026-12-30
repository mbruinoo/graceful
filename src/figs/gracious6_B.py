"""A piece cut from a tree and put back, mod 6 (notes/proofs/gracious6_B_30dec.md).
python3 src/figs/gracious6_B.py   (checks the numbering, draws figures/gracious6_B.png)"""
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Arc
# rest: path z-u-w with a leaf at u and two leaves at z.  Piece: a 2-edge branch at u (up); a 3-edge branch and a leaf at w (down).
E = [('u', 'c'), ('u', 'z'), ('z', 'a'), ('z', 'b'), ('u', 'w')]
Q = [('u', 'p'), ('p', 'q'), ('w', 'r'), ('w', 's'), ('s', '1'), ('s', '2')]
P = dict(u=(0, 0), z=(-1.7, 0), w=(1.9, 0), c=(0, 1.15), a=(-2.6, .95), b=(-2.6, -.95), p=(0, -1.15), q=(0, -2.3), r=(1.9, 1.15), s=(1.9, -1.15))
P.update({'1': (1.3, -2.3), '2': (2.5, -2.3)})
f = dict(c=1, u=11, z=0, w=4, a=2, b=9, p=3, r=5, s=10, q=8); f.update({'1': 6, '2': 7})        # found by a small search
col = {v: int(v in 'uabqrs') for v in f}                                                          # 1 = up
new = [b for _, b in Q]
assert sorted(f.values()) == list(range(12)) and sorted(f[b] - f[a] if col[b] else f[a] - f[b] for a, b in E + Q) == list(range(1, 12))
assert sorted(f[v] % 6 for v in new) == list(range(6)) == sorted(abs(f[a] - f[b]) % 6 for a, b in Q)
assert sorted(f[v] % 6 for v in f if v not in new) == list(range(6)) and sorted(abs(f[a] - f[b]) % 6 for a, b in E) == [1, 2, 3, 4, 5]
B, O = '#5B9BD5', '#F0A93B'
fig, ax = plt.subplots(1, 3, figsize=(15, 4.9), dpi=130, gridspec_kw=dict(width_ratios=[1, 1, 1.9]))


def tree(a, edges, title):
    for u, v in edges:
        c = O if (u, v) in Q else B
        (x, y), (p, q) = P[u], P[v]
        a.plot([x, p], [y, q], color=c, lw=4, zorder=1)
        a.text((x + p) / 2, (y + q) / 2, str(abs(f[u] - f[v]) % 6), ha='center', va='center', fontsize=10, zorder=2,
               bbox=dict(boxstyle='round,pad=.15', fc='white', ec=c, lw=1.2))
    for v in {x for e in edges for x in e}:
        a.scatter(*P[v], s=430, color='white' if not col[v] else '#DDDDDD', edgecolors=O if v in new else B, linewidths=2.5, zorder=3)
        a.text(*P[v], str(f[v] % 6), ha='center', va='center', fontsize=12, zorder=4)
    a.set_title(title, fontsize=10); a.set_xlim(-3.1, 3.1); a.set_ylim(-2.8, 1.7); a.set_aspect('equal'); a.axis('off')


tree(ax[0], E, 'The rest after the cut: 5 edges.\nRemainders 0-5 on the nodes, 1-5 on the edges.')
tree(ax[1], E + Q, 'The piece put back (orange): 6 new nodes, 6 new edges,\neach remainder 0-5 once on both.')
a = ax[2]
for u, v in E + Q:
    s, t = sorted((f[u], f[v])); c = O if (u, v) in Q else B
    a.add_patch(Arc(((s + t) / 2, 0), t - s, (t - s) * .85, theta1=0, theta2=180, color=c, lw=2.6))
    a.text((s + t) / 2, (t - s) * .425, str(t - s), ha='center', va='center', fontsize=9.5, bbox=dict(boxstyle='round,pad=.13', fc='white', ec=c, lw=1.1))
for v, x in f.items():
    a.scatter(x, 0, s=330, color='white' if not col[v] else '#DDDDDD', edgecolors=O if v in new else B, linewidths=2.5, zorder=3)
    a.text(x, 0, str(x), ha='center', va='center', fontsize=11, zorder=4); a.text(x, -.62, str(x % 6), ha='center', color='#777777', fontsize=10)
a.text(-.7, -.62, 'mod 6:', ha='right', color='#777777', fontsize=10)
a.set_title('The same tree as a linear diagram: here the remainders come from a graceful labelling.\nWhite nodes are down, grey nodes are up; every arc joins a white node to a higher grey one.', fontsize=11)
a.set_xlim(-2, 11.6); a.set_ylim(-1, 5.3); a.set_aspect('equal'); a.axis('off')
fig.tight_layout(); fig.savefig('figures/gracious6_B.png')
