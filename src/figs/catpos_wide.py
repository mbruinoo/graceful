"""Example and non-examples for src/catpos/WIDE.md. Output: figures/catpos_wide.png"""
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
fig, ax = plt.subplots(3, 1, figsize=(11, 7.6))
B, A = "#2b6cb0", "#dd8833"
def draw(a, w, title, bar=None):
    L = len(w); a.plot([0, L - 1], [0, 0], color="#555", lw=2, zorder=1)
    for i, ch in enumerate(w):
        col, other = (B, A) if i % 2 else (A, B)
        if ch == "1": a.plot([i, i], [0, -.8], color="#555", lw=2, zorder=1); a.scatter([i], [-.8], s=130, color=other, edgecolor="k", zorder=2)
        a.scatter([i], [0], s=170, color=col, edgecolor="k", zorder=2)
        if ch == "0" and 0 < i < L - 1: a.scatter([i], [0], s=520, facecolor="none", edgecolor="#c0392b", lw=2.2, zorder=3)
    if bar: a.plot([bar[0] - .4, bar[1] + .4], [.62, .62], color="#c0392b", lw=3); a.text((bar[0] + bar[1]) / 2, .72, bar[2], ha="center", fontsize=11, color="#c0392b")
    a.set_title(title, fontsize=12); a.set_xlim(-.7, L - .3); a.set_ylim(-1.2, 1.15); a.axis("off")
draw(ax[0], "1100110110110011011", "In the class: circled nodes on both sides; blue and orange take turns, never 3 in a row")
draw(ax[1], "1101011101011110111", "Also in the class: all circled nodes on one side but one")
draw(ax[2], "11010111101011111", "Not in the class: both colours pile up, each in its own stretch", None)
ax[2].plot([1.5, 4.5], [.62, .62], color=A, lw=3); ax[2].text(3, .74, "2 more orange", ha="center", color=A); ax[2].plot([8.5, 11.5], [.62, .62], color=B, lw=3); ax[2].text(10, .74, "2 more blue", ha="center", color=B)
plt.tight_layout(); plt.savefig("figures/catpos_wide.png", dpi=150, facecolor="white")
