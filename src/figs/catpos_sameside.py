"""Example and non-example for the theorem of src/catpos/THEOREM.md. Output: figures/catpos_sameside.png"""
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
fig, ax = plt.subplots(2, 1, figsize=(11, 5.2))
def draw(a, w, title):
    L = len(w); a.plot([0, L - 1], [0, 0], color="#555", lw=2, zorder=1)
    for i, ch in enumerate(w):
        s = i % 2; inner = 0 < i < L - 1; two = (i > 0) + (i < L - 1) + int(ch) == 2; col = "#2b6cb0" if s else "#dd8833"
        if ch == "1": a.plot([i, i], [0, -.8], color="#555", lw=2, zorder=1); a.scatter([i], [-.8], s=130, color="#dd8833" if s else "#2b6cb0", edgecolor="k", zorder=2)
        a.scatter([i], [0], s=170, color=col, edgecolor="k", zorder=2)
        if two and inner: a.scatter([i], [0], s=520, facecolor="none", edgecolor="#c0392b", lw=2.2, zorder=3)
    a.set_title(title, fontsize=12); a.set_xlim(-.7, L - .3); a.set_ylim(-1.2, .7); a.axis("off")
draw(ax[0], "1101111101010111", "In the class: all circled nodes (two neighbours) are on the same side (same colour)")
draw(ax[1], "1101110111011011", "Not in the class: circled nodes on both sides")
plt.tight_layout(); plt.savefig("figures/catpos_sameside.png", dpi=150, facecolor="white")
