# Linear diagram of the labelling of d g i j used in figures/ends11.png (data: src/cubic3/ends11/example.txt).
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Arc
rows = [list(map(int, l.split())) for l in open('src/cubic3/ends11/example.txt')]
n = len(rows)
lab = {v: (x if c == 0 else n - 1 - x) for v, par, c, x in rows}
edges = [(lab[v], lab[par]) for v, par, c, x in rows if par >= 0]
assert sorted(lab.values()) == list(range(n))
assert sorted(abs(a - b) for a, b in edges) == list(range(1, n))
colour = {lab[v]: ('#1f4e79' if c == 0 else '#c0504d') for v, par, c, x in rows}
spine = [0, 4, 9, 15]                       # the four spine nodes of d g i j
on = [lab[v] for v in spine]
assert [rows[v][1] for v in spine] == [-1] + spine[:-1]
fig, ax = plt.subplots(figsize=(11, 6))
for a, b in edges:
    thick = a in on and b in on
    ax.add_patch(Arc(((a + b) / 2, 0), abs(a - b), abs(a - b), theta1=0, theta2=180,
                     color='black' if thick else '#777777', lw=2.6 if thick else 1.1))
for x in range(n):
    ax.scatter([x], [0], s=330, color=colour[x], zorder=3)
    ax.text(x, 0, str(x), color='white', ha='center', va='center', fontsize=8, zorder=4)
ax.set_title('The same labelling of d g i j on the number line (thick arcs: the spine)\n22 nodes, edge lengths 1 to 21 once each; '
             'blue nodes take 0 to 10, red nodes 11 to 21', fontsize=11)
ax.set_xlim(-1, n); ax.set_ylim(-1.2, 11); ax.set_aspect('equal'); ax.axis('off')
plt.tight_layout(); plt.savefig('figures/ends11_B.png', dpi=160)
print(on)
