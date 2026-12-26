"""Which places for the two spine ends are settled (schematic, not to scale). -> figures/lobster_middle_map.png"""
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle as R
f, ax = plt.subplots(figsize=(8.6, 5.6)); W, t, c = 100, 5, 24
ax.add_patch(R((0, 0), W, W, fc="#f3c98b", ec="none"))
ax.add_patch(R((c, c), W - 2 * c, W - 2 * c, fc="#8fc1a9", ec="none"))
for x in ((0, 0, W, t), (0, 0, t, W), (0, W - t, W, t), (W - t, 0, t, W)): ax.add_patch(R(x[:2], *x[2:], fc="#8fb3d9", ec="none"))
for x in (0, W - t): ax.add_patch(R((x, x), t, t, fc="#c0504d", ec="none"))
ax.add_patch(R((0, 0), W, W, fc="none", ec="#333", lw=1.2))
ax.text(50, 50, "the middle:\nboth ends at least\n1,000 places from\nthe extremes", ha="center", va="center", fontsize=12)
ax.set_xlim(-1, 101); ax.set_ylim(-1, 101); ax.set_aspect("equal"); ax.set_xticks([]); ax.set_yticks([])
ax.set_xlabel("place of the first spine end, from lowest to highest"); ax.set_ylabel("place of the second spine end")
key = [("#8fc1a9", "this note (Conjecture:\nargued, not refereed)"), ("#8fb3d9", "Statement T (Proved): one end\namong the 5 outermost places,\nunless the count mod 2 forbids it"), ("#f3c98b", "not settled: in between"), ("#c0504d", "corners: not covered; one end\nhas place 0, the other 0 to 4")]
ax.legend(handles=[R((0, 0), 1, 1, fc=k, ec="#333", label=l) for k, l in key], loc="center left", bbox_to_anchor=(1.03, .5), frameon=False, fontsize=10.5, labelspacing=1.4)
ax.set_title("Pairs of places for the two ends of the spine (not to scale)", fontsize=12, loc="left")
f.savefig("figures/lobster_middle_map.png", dpi=170, bbox_inches="tight")
