"""figures/zero_anywhere_scan.png.  python3 src/figs/zero_anywhere_scan.py
A caterpillar with a pile at p and v next to p: v = 0, p on the top number N, and one leaf near N/2.
The two labellings (N odd, N even) are re-checked before drawing."""
import os
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Arc
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..")
PILE, SMALL, V, INK = "#2166ac", "#d9730d", "#222222", "#222222"
par = [0, 1, 2, 3, 3]            # parents of nodes 1..5;  0 = p, 1 = v, then a, b, two leaves of b
def labelling(N):
    if N % 2: return [N, 0, N - 1, 1, 2, (N + 1) // 2]
    return [N, 0, N - 2, 2, 4, (N + 2) // 2]
def check(N):
    f = labelling(N); pile = [z for z in range(N + 1) if z not in f]
    lengths = [abs(f[i] - f[par[i - 1]]) for i in range(1, 6)] + [abs(z - f[0]) for z in pile]
    assert len(set(f)) == 6 and len(pile) == N - 5 and sorted(lengths) == list(range(1, N + 1))
    return f, pile
xy = [(1.6, 0), (2.8, 0), (4.0, 0), (5.2, 0), (6.1, .75), (6.1, -.75)]
fig, ax = plt.subplots(2, 2, figsize=(13, 6.4), gridspec_kw=dict(width_ratios=[1, 2]))
for row, N in enumerate((13, 14)):
    f, pile = check(N); t, d = ax[row]
    k = len(pile)
    for j, z in enumerate(pile):
        q = (0.15 + (j % 2) * .45, -1.5 + 3.0 * j / (k - 1))
        t.plot(*zip(q, xy[0]), color=PILE, lw=1.4, zorder=1)
        t.scatter(*q, s=250, color=PILE, zorder=2); t.text(*q, z, color="w", ha="center", va="center", fontsize=9, weight="bold", zorder=3)
    for i in range(1, 6): t.plot(*zip(xy[i], xy[par[i - 1]]), color=SMALL, lw=2.6, zorder=1)
    for i, x in enumerate(f):
        t.scatter(*xy[i], s=360, color=V if i == 1 else SMALL, zorder=2); t.text(*xy[i], x, color="w", ha="center", va="center", fontsize=11, weight="bold", zorder=3)
    for i, s in ((0, "p"), (1, "v")): t.text(xy[i][0], xy[i][1] + .38, s, ha="center", fontsize=13, style="italic")
    t.set_xlim(-.2, 6.5); t.set_ylim(-1.9, 1.9); t.axis("off")
    t.set_title("N = %d: %d leaves at p, v on 0, p on %d" % (N, k, N), fontsize=11)
    for a, b, c in [(f[i], f[par[i - 1]], SMALL) for i in range(1, 6)] + [(z, f[0], PILE) for z in pile]:
        a, b = sorted((a, b)); d.add_patch(Arc(((a + b) / 2, 0), b - a, (b - a) * .62, theta1=0, theta2=180, color=c, lw=2.2 if c == SMALL else 1.1))
    for z in range(N + 1):
        c = PILE if z in pile else V if z == 0 else SMALL
        d.scatter(z, 0, s=250, color=c, zorder=3); d.text(z, 0, z, color="w", ha="center", va="center", fontsize=9, weight="bold", zorder=4)
    d.set_xlim(-.6, 14.6); d.set_ylim(-.5, N * .32 + .3); d.axis("off")
    d.set_title("one leaf of the small part sits in the middle, on %d" % f[5], fontsize=11)
fig.suptitle("Orange and black: the small part (black is v).  Blue: the pile, which takes whatever is left.", fontsize=12)
fig.tight_layout()
fig.savefig(os.path.join(R, "figures/zero_anywhere_scan.png"), dpi=110)
