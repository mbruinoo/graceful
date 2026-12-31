"""figures/method_floor.png: the family of EXPONENT_DOWN.md section 8 for b = 3.   python3 src/figs/method_floor.py"""
import os, matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
b = 3; fig, a = plt.subplots(figsize=(12, 4.6)); cnt = 0
def dot(x, y, w, s): global cnt; cnt += 1; a.plot(x, y, "o", ms=s, mfc="white", mec=w, mew=2, zorder=3)
a.plot([0, (b-1)*10], [0, 0], color="#c0392b", lw=3)
for i in range(b):
    dot(i*10, 0, "#c0392b", 17)
    for j in range(b):
        x = i*10+(j-1)*3; a.plot([i*10, x], [0, -2], color="#2471a3", lw=2); dot(x, -2, "#2471a3", 13)
        for k in range(b): a.plot([x, x+(k-1)*.8], [-2, -4], color="#8a8a8a", lw=1.5); dot(x+(k-1)*.8, -4, "#8a8a8a", 9)
assert cnt == b+b*b+b**3
a.text(10, .9, f"b = 3: a path of 3 nodes, 3 children at each, 3 leaves at each child: {cnt} nodes", ha="center", fontsize=13); a.set_ylim(-4.6, 1.5); a.axis("off")
fig.savefig(os.path.join(os.path.dirname(__file__), "../../figures/method_floor.png"), dpi=100, bbox_inches="tight")
