"""Left: which places for the two spine ends are settled for a lobster with 100 nodes on each side.  Right: the stack of three used near the end of the word. -> figures/lobster_middle_low_B.png"""
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle as R
f, (ax, bx) = plt.subplots(1, 2, figsize=(14, 6.4), gridspec_kw=dict(width_ratios=[1, 1.25])); W, t = 100, 5
ax.add_patch(R((0, 0), W, W, fc="#f3c98b", ec="none")); ax.add_patch(R((23, 23), 54, 54, fc="#c9e2d3", ec="none")); ax.add_patch(R((32, 32), 36, 36, fc="#8fc1a9", ec="none"))
for x in ((0, 0, W, t), (0, 0, t, W), (0, W - t, W, t), (W - t, 0, t, W)): ax.add_patch(R(x[:2], *x[2:], fc="#8fb3d9", ec="none"))
for x in (0, W - t): ax.add_patch(R((x, x), t, t, fc="#c0504d", ec="none"))
ax.add_patch(R((0, 0), W, W, fc="none", ec="#333", lw=1.2)); ax.set_xlim(-1, 101); ax.set_ylim(-1, 101); ax.set_aspect("equal"); k = [0, 5, 23, 32, 68, 77, 95]; ax.set_xticks(k); ax.set_yticks(k)
ax.set_xlabel("place of the first spine end"); ax.set_ylabel("place of the last spine end"); ax.set_title("100 nodes on each side, spine ends on opposite sides", fontsize=11, loc="left")
key = [("#8fc1a9", "32 or more places from every extreme"), ("#c9e2d3", "23 to 31 places: the same proof, statement not refereed"), ("#8fb3d9", "Statement T (Proved)"), ("#f3c98b", "not settled"), ("#c0504d", "corners: 0 with 0 to 4 is not covered")]
ax.legend(handles=[R((0, 0), 1, 1, fc=a, ec="#333", label=l) for a, l in key], loc="upper center", bbox_to_anchor=(.5, -.12), frameon=False, fontsize=10)
col = dict(X="#e0a458", N="#8fb3d9", M="#8fc1a9", Y="#e0a458"); bx.set_xlim(-.5, 22); bx.set_ylim(-3.2, 8.2); bx.axis("off"); bx.set_title("Near the end of the word: one stack for every case", fontsize=11, loc="left")
for x, w, n, l in ((0, 1.6, "X", "X"), (2, 8, "N", "N"), (10.4, 9, "M", "M"), (19.8, 1.9, "Y", "Y")): bx.add_patch(R((x, 6.6), w, .9, fc=col[n], ec="#333")); bx.text(x + w / 2, 7.05, l, ha="center", va="center", fontsize=13)
bx.text(0, 7.75, "the word, cut in four", fontsize=11)
for y, n, l in ((0, "M", "M: lowest places on both sides"), (1.5, "X", "X and Y together: one sum left out"), (3, "N", "N: highest places")): bx.add_patch(R((3, y), 15.5, 1.1, fc=col[n], ec="#333")); bx.text(10.75, y + .55, l, ha="center", va="center", fontsize=11.5)
bx.annotate("", (1.5, 4.1), (1.5, 0), arrowprops=dict(arrowstyle="->")); bx.text(1.1, 2, "places", rotation=90, va="center", ha="center", fontsize=11)
bx.text(0, 5.3, "stacked", fontsize=11); bx.text(0, -2.6, "X and Y have at most 23 nodes together and are written down in a table.\nM and N are long; Statement T labels them. The three edges X–N, N–M and M–Y\ntake the three free sums: top of M, the one left out in the middle layer, top of the middle layer.", fontsize=10.5)
f.savefig("figures/lobster_middle_low_B.png", dpi=170, bbox_inches="tight")
