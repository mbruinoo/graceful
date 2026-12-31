"""Figure for src/blurred/BELOW_HALF.md.   python3 src/figs/below_half.py   (needs matplotlib)"""
import re, os, matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt, numpy as np
from matplotlib.patches import Arc
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..")
fig, ax = plt.subplots(1, 3, figsize=(17, 4.9), gridspec_kw=dict(width_ratios=[1.25, 1.25, 1])); LO, HI, G = "#1f6fb4", "#c8501e", "#777777"
c = 5; a = ax[0]; low = [(0, i) for i in range(2*c+1, c+1, -1)]; high = [(c+1, i) for i in range(1, c+1)]; E = low+high+[(0, c+1)]
assert sorted(abs(u-v) for u, v in E) == list(range(1, 2*c+2))                    # the picture is a graceful labelling
for (u, v), col in [(e, LO) for e in low]+[(e, HI) for e in high]+[((0, c+1), G)]:
    a.add_patch(Arc(((u+v)/2, 0), abs(u-v), abs(u-v)*.95, theta1=0, theta2=180, color=col, lw=1.7))
for i in range(2*c+2):
    col = LO if i == 0 or i > c+1 else HI; big = i in (0, c+1); a.plot(i, 0, "o", ms=13 if big else 7, color=col, zorder=3); a.text(i, -.75, str(i), ha="center", fontsize=10)
a.text(0, -1.55, "hub A\n(low)", ha="center", va="top", color=LO); a.text(c+1, -1.55, "hub B\n(high)", ha="center", va="top", color=HI)
a.set_xlim(-1, 12); a.set_ylim(-3, 6); a.axis("off"); a.set_title("A low hub and a high hub share one stretch of time:\nA first, then their leaves by turns, then B.\nA's arcs have lengths 7–11, B's 1–5: every length once.", fontsize=11)
a = ax[1]; N = 14
for i in range(N):
    a.add_patch(plt.Rectangle((i/N, 0), .94/N, .5, color="#d9d9d9")); a.plot((i+.4)/N, .25, "o", color=LO if i % 2 else HI, ms=7)
pr = [(1, 4), (2, 5), (6, 9), (8, 11), (9, 12)]
for k, (i, j) in enumerate(pr): x, y = (i+.4)/N, (j+.4)/N; a.plot([x, y], [1+.42*k]*2, color="#444", lw=5, solid_capstyle="butt"); a.plot([x, x], [.3, 1+.42*k], ":", color=G, lw=1); a.plot([y, y], [.3, 1+.42*k], ":", color=G, lw=1)
for k, i in enumerate((0, 1)): x, y = (i+.4)/N, 1-(i+.4)/N if i else (13+.4)/N; j = N-1-i; y = (j+.4)/N; a.plot([x, y], [3.4+.42*k]*2, color="#9a7bb8", lw=5, solid_capstyle="butt")
a.text(.5, 4.15, "pairs from the two ends: long boxes", ha="center", color="#7a5b98"); a.text(.02, 2.55, "pairs one window apart", ha="left", color="#444"); a.text(.5, -.45, "time →   pieces in even order, each with its hub", ha="center")
a.set_xlim(-.02, 1.02); a.set_ylim(-1, 4.8); a.axis("off"); a.set_title("The row of pieces: each low hub is paired with high hubs,\nand the leaves of a pair fill the box between them evenly", fontsize=11)
a = ax[2]; T = [(int(m[1]), int(m[2]), min(eval(m[3])), int(m[4])) for m in re.finditer(r"n=\s*(\d+).*?row plan\s+(\d+).*?(\[.*?\]).*?construction (\d+)", open(R+"/src/blurred/below_half_compare.out").read())]
T = np.array(T, float); a.loglog(T[:, 0], T[:, 3], "s-", color=G); a.loglog(T[:, 0], T[:, 2], "^-", color=HI); a.loglog(T[:, 0], T[:, 1], "o-", color=LO)
a.text(T[-1, 0], T[-1, 3]*1.25, "4√n construction", ha="right", color=G); a.text(T[-1, 0], T[-1, 2]*.36, "steady filling, best of 3", ha="right", color=HI); a.text(T[-1, 0], T[-1, 1]*.5, "row plan", ha="right", color=LO)
a.set_ylim(8, 2500); a.set_xlabel("nodes n"); a.set_ylabel("largest error"); a.set_title("One root with N pieces, each a path of N nodes\nwith N leaves at one node", fontsize=11); a.spines[["top", "right"]].set_visible(False)
plt.tight_layout(); plt.savefig(R+"/figures/below_half.png", dpi=130)
