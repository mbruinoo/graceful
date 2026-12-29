# Picture for src/lobster/GUESTS.md: guests on a stretch, and the order in which the pieces are stacked.
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt, os
from matplotlib.patches import Ellipse, Rectangle
root = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..")
fig, (a, b) = plt.subplots(2, 1, figsize=(11, 6.2), gridspec_kw={"height_ratios": [1, 1.1]})
a.set_title("A stretch with two guests: the spine node u belongs to any tree X that has an α-labelling", fontsize=12)
x = 0; runs = []
for k in range(3):
    start = x
    for i in range(7):
        a.plot(x, 0, "o", color="#333", ms=7)
        for j in range([1, 0, 2, 1, 2, 1, 0][i]): a.plot([x, x], [-0.45 * j, -0.45 * (j + 1)], color="#555"); a.plot(x, -0.45 * (j + 1), "o", color="#333", ms=5)
        x += 0.5
    a.text((start + x - 0.5) / 2, 0.35, "run A%d  (ordinary letters, 67 nodes or more)" % k, ha="center", fontsize=9.5)
    if k < 2:
        a.add_patch(Ellipse((x + 0.25, -0.75), 1.1, 1.9, color="#f4c27a", zorder=0)); a.plot(x + 0.25, 0, "o", color="#c0504d", ms=10)
        for dx, dy in ((-0.3, -0.7), (0.0, -0.9), (0.3, -0.6)): a.plot([x + 0.25, x + 0.25 + dx], [0, dy], color="#555"); a.plot(x + 0.25 + dx, dy, "o", color="#555", ms=5)
        a.plot([x + 0.25, x + 0.15], [-0.9, -1.4], color="#555"); a.plot(x + 0.15, -1.4, "o", color="#555", ms=5)
        a.text(x + 0.25, -2.0, "guest X%d" % (k + 1), ha="center", fontsize=10); a.text(x + 0.25, 0.35, "u", ha="center", color="#c0504d", fontsize=11)
        x += 1.0
a.plot([0, x - 0.5], [0, 0], color="#000", lw=2, zorder=0); a.set_xlim(-0.4, x); a.set_ylim(-2.3, 0.8); a.axis("off")
b.set_title("Label each piece alone, stack them on the two sides in this order, low places first", fontsize=12)
names = ["A0", "X1", "A1", "X2", "A2"]; widths = [3, 1.2, 3, 1.2, 3]; x = 0
for i, (n, w) in enumerate(zip(names, widths)):
    y = i * 0.6
    b.add_patch(Rectangle((x, y), w, 0.6, color="#f4c27a" if n[0] == "X" else "#9db8d9"))
    b.text(x + w / 2, y + 0.3, n + ("  (Statement D)" if n[0] == "A" else ""), ha="center", va="center", fontsize=10)
    if i < 4:
        b.annotate("", (x + w + 0.02, y + 0.62), (x + w - 0.02, y + 0.3), arrowprops={"arrowstyle": "-", "color": "#000"})
        t = "last node of %s at depth π = place of u" % n if n[0] == "A" else "first node of %s on place δ = depth of u" % names[i + 1]
        b.text(x + w + 0.15, y + 0.42, t, fontsize=9.5, va="center")
    x += w
b.text(0, 3.2, "π = place of u in X, δ = its depth (number of places above it on its side)", fontsize=10)
b.set_xlim(-0.2, 13.6); b.set_ylim(-0.1, 3.45); b.axis("off")
plt.tight_layout(); plt.savefig(os.path.join(root, "figures/guests.png"), dpi=130)
