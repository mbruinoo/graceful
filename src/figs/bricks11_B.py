# Picture for notes/proofs/bricks11_B_30dec.md: the stacking with no small block (m = 0), and the two small facts.
import os, matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Arc, Rectangle, Circle
fig, ax = plt.subplots(2, 1, figsize=(11, 7.2), gridspec_kw={'height_ratios': [1.15, 1]})

def arc(a, x1, x2, color, text='', y=0.0, k=0.62):
    w = x2 - x1
    a.add_patch(Arc(((x1 + x2) / 2, y), w, w * k, theta1=0, theta2=180, color=color, lw=2))
    if text: a.text((x1 + x2) / 2, y + w * k / 2 + 0.12, text, ha='center', va='bottom', fontsize=10, color=color)

a = ax[0]
for x, w, name, col in ((0, 3, "T′\n(other branch)", '#dbe9f6'), (3.3, 0.8, "u", '#ffe2b8'),
                        (4.4, 3, "B\n(outweighed branch)", '#e4e4e4'), (7.7, 5, "S\n(the chosen deep stretch)", '#dcefd8')):
    a.add_patch(Rectangle((x, -0.9), w, 0.75, color=col)); a.text(x + w / 2, -0.52, name, ha='center', va='center', fontsize=10)
u = 3.7
for x in (1.8, u, 5.6, 9.4): a.add_patch(Circle((x, 0), 0.09, color='black', zorder=3))
arc(a, 1.8, u, '#2166ac', 'neighbours')
arc(a, u, 5.6, '#2166ac', '', k=0.5)
a.text(5.0, 0.22, 'neighbours', fontsize=10, color='#2166ac')
arc(a, u, 9.4, '#b2182b', 'skips B: first node of S goes on place = number of nodes of u’s colour in B', k=0.42)
a.text(6.4, -1.3, 'lowest places  ⟶  highest places', ha='center', fontsize=9, color='#555')
a.set_xlim(-0.3, 13); a.set_ylim(-1.5, 1.9); a.set_aspect('equal'); a.axis('off')
a.set_title('43.8 with a deep stretch: u alone is the small block (needs 6 spare nodes of the right colour)', fontsize=11)

b = ax[1]
# u + d is a path of 5 nodes u - s - n1 - n2 - n3 with places (u side) 2,.. found here by search
import itertools
for up, sp in itertools.product(itertools.permutations(range(3)), itertools.permutations(range(2))):
    pl = [up[0], sp[0], up[1], sp[1], up[2]]
    if pl[0] == 2 and pl[1] == 1 and sorted(pl[i] + pl[i + 1] for i in range(4)) == [0, 1, 2, 3]: break
lab = [2 - p if i % 2 == 0 else 3 + p for i, p in enumerate(pl)]
for i in range(4):
    x1, x2 = sorted((lab[i], lab[i + 1])); arc(b, x1, x2, '#2166ac', '', k=0.55); b.text((x1 + x2) / 2 - 0.28, (x2 - x1) * 0.55 / 2 - 0.03, str(x2 - x1), fontsize=10, color='#2166ac', bbox=dict(fc='white', ec='none', pad=0.5))
for i, v in enumerate(lab):
    b.add_patch(Circle((v, 0), 0.1, color='#d6604d' if i == 0 else 'black', zorder=3))
    b.text(v, -0.35, f'{v}\n' + ('u' if i == 0 else 's' if i == 1 else ''), ha='center', va='top', fontsize=10)
b.text(2, 2.0, 'u + d (a path of 5 nodes): u on the top place of its side,\nthe spine node s on the top of the other', ha='center', fontsize=10)
ox = 7.6
c = (ox + 1.4, 0.7)
for k, (dx, dy) in enumerate(((-1, -0.45), (1, -0.45), (0, 0.55))):
    p1 = (c[0] + dx * 0.7, c[1] + dy * 0.9); p2 = (c[0] + dx * 1.4, c[1] + dy * 1.8)
    b.plot([c[0], p1[0], p2[0]], [c[1], p1[1], p2[1]], color='black', lw=1.6, marker='o', ms=7)
b.add_patch(Circle(c, 0.1, color='black'))
b.text(c[0] + 2.0, c[1], 'u + i (u at the end of one leg):\nthree legs of 2 nodes,\nno α-labelling at all', ha='left', va='center', fontsize=10)
b.set_xlim(-0.6, 14); b.set_ylim(-1.2, 2.6); b.set_aspect('equal'); b.axis('off')
plt.tight_layout()
plt.savefig(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'figures', 'bricks11_B.png'), dpi=160)
