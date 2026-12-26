"""notes/proofs/subcubic_lobster_alpha_26dec.md, section 3: one ring step, before and after, with two rows of the stored table.
usage: python3 src/figs/subcubic_ring.py   Output: figures/subcubic_ring_step.png"""
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Arc
B, Y, GY, R, OR = "#2a6fb0", "#e0a11b", "#9a9a9a", "#d1495b", "#1b9e77"
D = "notes/proofs/check_subcubic_lobster_alpha/"
rows = {tuple(l.split()[:3]): list(map(int, l.split()[3:])) for l in open(D + "table.txt") if l[0] != "#"}
OLD, NEW = ("P", "S", "1"), ("L0", "1", "F")
def edges(w, left, right):
    E = [(i, i + 1) for i in range(len(w) - 1)]; n = len(w)
    for i, c in enumerate(w):
        for j, u in enumerate({"0": (), "L": (i,), "P": (i, n), "C": (i, n, n)}[c]): E.append((u, n + j))
        n += "0LPC".index(c)
    if left: E.append((0, n)); n += 1
    if right: E.append((len(w) - 1, n)); n += 1
    return n, E
def side(n, E):
    s = {0: 0}
    while len(s) < n:
        for a, b in E:
            if a in s: s[b] = 1 - s[a]
    return [s[v] for v in range(n)]
f = rows[OLD]; I, E1 = edges(OLD[0], 1, 0); s = side(I, E1); d = s.count(1); lab = [d - 1 - f[v] if s[v] else d + f[v] for v in range(I)]; low = d
if lab[len(OLD[0]) - 1] >= low: lab = [I - 1 - x for x in lab]; low = I - low
x = len(OLD[0]) - 1; assert lab[x] == int(NEW[1])
g = rows[NEW]; n, E2 = edges(NEW[0], 0, 1); s = side(n, E2); k = s.count(1)
L2 = [k + y for y in lab] + [k - 1 - g[v] if s[v] else k + I + g[v] for v in range(n)]
E = [(a, b, GY) for a, b in E1] + [(x, I, R)] + [(a + I, b + I, OR) for a, b in E2]
assert sorted(L2) == list(range(I + n)) and sorted(abs(L2[a] - L2[b]) for a, b, _ in E) == list(range(1, I + n))
N = I + n
fig, ax = plt.subplots(2, 1, figsize=(10, 8.4), gridspec_kw=dict(height_ratios=[I / 2 + 1.6, N / 2 + 1.6]))
def draw(A, lab, E, low, shift, title, new):
    for a, b, c in E:
        p, q = sorted((lab[a] + shift, lab[b] + shift)); A.add_patch(Arc(((p + q) / 2, 0), q - p, q - p, theta1=0, theta2=180, color=c, lw=2.2))
        A.text((p + q) / 2, (q - p) / 2, q - p, ha="center", va="center", fontsize=10, bbox=dict(fc="white", ec="none", pad=.8))
    for v, l in enumerate(lab):
        A.plot(l + shift, 0, "o", ms=21, color=B if l < low else Y, mec=OR if v >= new else GY, mew=2.5, zorder=3); A.text(l + shift, 0, l, color="white", ha="center", va="center", weight="bold", zorder=4)
    A.plot([low - .5 + shift] * 2, [-.3, len(lab) / 2 + .1], color=R, ls="--", lw=1.3)
    A.set_title(title, fontsize=12); A.set_aspect("equal"); A.axis("off"); A.set_xlim(-.7, N - .3); A.set_ylim(-1.1, len(lab) / 2 + .3)
draw(ax[0], lab, E[:I - 1], low, k, f"Before: {I} nodes, arcs of length 1 to {I-1}. The exit has number {lab[x]}.", I)
ax[0].text(lab[x] + k, -.75, "exit", ha="center", fontsize=11, color=R)
draw(ax[1], L2, E, low + k, 0, f"After: {n} new nodes (green rim), {k} on the left and {n-k} on the right.\nThe red arc has length {I}; the new green arcs have the lengths {I+1} to {N-1}.", I)
ax[1].text(L2[x], -.75, "exit", ha="center", fontsize=11, color=R)
fig.savefig("figures/subcubic_ring_step.png", dpi=130, bbox_inches="tight", facecolor="white")
