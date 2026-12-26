# Picture: tucking a graceful tree B into the gap of an alpha-labelled tree A.
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Arc

def draw(ax, n, edges, cols, title, gap=None, shade=None):
    if shade: ax.axvspan(shade[0]-.4, shade[1]+.4, color="#fde9c8", zorder=0)
    for (a, b, c) in edges:
        d = abs(a-b); ax.add_patch(Arc(((a+b)/2, 0), d, d*0.9, theta1=0, theta2=180, color=c, lw=2.2))
        ax.text((a+b)/2, d*0.45+0.12, str(d), ha="center", fontsize=9, color=c)
    for i in range(n):
        ax.plot(i, 0, "o", ms=17, color=cols[i], zorder=3); ax.text(i, 0, str(i), ha="center", va="center", color="white", fontsize=10, zorder=4)
    if gap is not None:
        ax.plot([gap, gap], [-0.5, 3.1], ls="--", color="gray", lw=1); ax.text(gap, -0.75, "gap with every arc above it", ha="center", fontsize=8, color="gray")
    ax.set_xlim(-0.8, n-0.2); ax.set_ylim(-1, 3.3); ax.set_aspect("equal"); ax.axis("off"); ax.set_title(title, fontsize=11)

A, B, L = "#1f5fa8", "#c0392b", "#2e8b57"
fig, ax = plt.subplots(1, 3, figsize=(15, 4.2), gridspec_kw={"width_ratios": [4, 3, 7]})
draw(ax[0], 4, [(0,3,A),(3,1,A),(1,2,A)], [A]*4, "A: a path of 4 nodes, α-labelled", gap=1.5)
draw(ax[1], 3, [(0,1,B),(0,2,B)], [B]*3, "B: a star, gracefully labelled")
draw(ax[2], 7, [(0,6,A),(6,1,A),(1,5,A),(2,3,B),(2,4,B),(1,4,L)], [A,A,B,B,B,A,A],
     "B tucked into the gap of A; one new edge (green, length 3) joins them", shade=(2,4))
fig.suptitle("A's arcs each grow by 3 (lengths 4, 5, 6); B keeps lengths 1, 2; the new edge has length 3: every length 1 to 6 once", fontsize=10, y=0.04)
plt.tight_layout(); plt.savefig("figures/tuck_alpha.png", dpi=150)
