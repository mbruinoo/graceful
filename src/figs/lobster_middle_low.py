"""Which places for the two spine ends are settled, to scale, for a lobster with 100 nodes on each side. -> figures/lobster_middle_low.png"""
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle as R
f, ax = plt.subplots(figsize=(8.8, 5.6)); W, t, c = 100, 5, 32
ax.add_patch(R((0, 0), W, W, fc="#f3c98b", ec="none")); ax.add_patch(R((c, c), W - 2 * c, W - 2 * c, fc="#8fc1a9", ec="none"))
for x in ((0, 0, W, t), (0, 0, t, W), (0, W - t, W, t), (W - t, 0, t, W)): ax.add_patch(R(x[:2], *x[2:], fc="#8fb3d9", ec="none"))
for x in (0, W - t): ax.add_patch(R((x, x), t, t, fc="#c0504d", ec="none"))
ax.add_patch(R((0, 0), W, W, fc="none", ec="#333", lw=1.2)); ax.text(50, 50, "both ends at least\n32 places from\nthe extremes", ha="center", va="center", fontsize=12)
ax.set_xlim(-1, 101); ax.set_ylim(-1, 101); ax.set_aspect("equal"); k = [0, 5, 32, 68, 95, 100]; ax.set_xticks(k); ax.set_yticks(k)
ax.set_xlabel("place of the first spine end"); ax.set_ylabel("place of the last spine end")
key = [("#8fc1a9", "Statement M32 (Conjecture: argued,\nnot refereed). The Proved theorem\nneeds 1,000 places, so it says nothing\nabout a lobster of this size"), ("#8fb3d9", "Statement T (Proved): one end among\nthe 5 outermost places"), ("#f3c98b", "not settled: 5 to 31 places from an edge"), ("#c0504d", "corners: not covered when one end has\nplace 0 and the other 0 to 4")]
ax.legend(handles=[R((0, 0), 1, 1, fc=a, ec="#333", label=l) for a, l in key], loc="center left", bbox_to_anchor=(1.03, .5), frameon=False, fontsize=10.5, labelspacing=1.4)
ax.set_title("A lobster with 100 nodes on each side, spine ends on opposite sides", fontsize=12, loc="left"); f.savefig("figures/lobster_middle_low.png", dpi=170, bbox_inches="tight")
