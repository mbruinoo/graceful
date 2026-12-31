"""figures/depth_log_B.png: setting the clock again, with whole numbers (section 4 of notes/proofs/depth_log_B_31dec.md)."""
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
own, below, new = [4, 4], [8, 8], [[5, 3], [3, 5]]; n = 24
assert all(sum(q) == b for q, b in zip(new, below))
len1 = [n*(o+b)/sum(own+below) for o, b in zip(own, below)]
len2 = [[l*x/sum(q) for x in q] for l, q in zip(len1, new)]
fig, ax = plt.subplots(figsize=(11, 4)); O, G = "#c05621", "#2f855a"
def row(y, cuts, title):
    x = 0; ax.text(-.4, y+.35, title, ha="right", va="center", fontsize=11)
    for i, q in enumerate(cuts):
        for w, m in q:
            o = own[i]*w/len1[i]; h = 1.2; ax.add_patch(plt.Rectangle((x, y), w, h*o/w, color=O, alpha=.85, lw=0)); ax.add_patch(plt.Rectangle((x, y+h*o/w), w, h*m/w, color=G, alpha=.75, lw=0))
            assert abs(o+m-w) < 1e-9 or y > 2                               # amount = length of time
            ax.text(x+w/2, y+h*o/w/2, f"{o:g}", ha="center", va="center", color="w", fontsize=11); ax.text(x+w/2, y+h*o/w+h*m/w/2, f"{m:g}", ha="center", va="center", color="w", fontsize=11)
            ax.plot([x, x], [y-.12, y+1.3], color=G if x not in (0, len1[0]) else O, lw=2.5); ax.text(x, y-.38, f"{x:g}", ha="center", fontsize=10); x += w
    ax.plot([x, x], [y-.12, y+1.3], color="k", lw=2.5); ax.text(x, y-.38, f"{x:g}", ha="center", fontsize=10)
row(2.4, [[(6, new[i][k]) for k in (0, 1)] for i in (0, 1)], "equal cuts:\n7 nodes in 6 units\nof time")
row(0, [[(len2[i][k], new[i][k]) for k in (0, 1)] for i in (0, 1)], "clock set again:\n7.5 nodes in 7.5\nunits of time")
ax.text(12, 4.15, "orange: children of the first family (even in each of its two stretches).   green: nodes below the second family", ha="center", fontsize=11)
ax.set_xlim(-5.5, 24.6); ax.set_ylim(-.6, 4.4); ax.axis("off"); plt.tight_layout(); plt.savefig("figures/depth_log_B.png", dpi=150, facecolor="w")
