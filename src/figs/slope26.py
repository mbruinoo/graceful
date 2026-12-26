"""Statement A' with slope 0.26 (src/catpos/SLOPE.md): which places are promised, and one tree with the last spine node on a newly promised place.
The labelling was found by src/catpos/slope/settle.cpp (SHOW=1) and is tested here from the definition. Output: figures/slope26.png"""
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Arc
w, p, q = "110111001011110110111001011", 0, 8
ST = [0, 1, 1, 3, 10, 6, 13, 12, 12, 9, 17, 17, 15, 18, 20, 21, 22, 15, 14, 14, 9, 5, 5, 2, 4, 4, 8]
LF = [0, 2, -1, 6, 8, 11, -1, -1, 10, -1, 19, 18, 16, 21, -1, 19, 20, -1, 13, 16, 11, -1, -1, 3, -1, 7, 7]
n = len(w) + w.count("1"); lab = lambda side, x: x if side == 0 else n - 1 - x
num = [lab(i % 2, x) for i, x in enumerate(ST)]; leaf = [lab(1 - i % 2, x) if w[i] == "1" else None for i, x in enumerate(LF)]
E = [(num[i], num[i + 1], 1) for i in range(len(w) - 1)] + [(num[i], leaf[i], 0) for i in range(len(w)) if w[i] == "1"]
assert sorted(num + [x for x in leaf if x is not None]) == list(range(n)) and sorted(abs(a - b) for a, b, _ in E) == list(range(1, n)) and num[0] == p and num[-1] == q
B, R, GY = "#2a6fb0", "#d1495b", "#9a9a9a"
fig, (C, T, D) = plt.subplots(3, 1, figsize=(14, 13.5), gridspec_kw=dict(height_ratios=[1.25, .45, 1.9]))
xs = list(range(28, 121)); C.step(xs, [8 * m // 25 - 3 for m in xs], where="mid", color=GY, lw=2.2); C.step(xs, [26 * m // 100 - 3 for m in xs], where="mid", color=B, lw=2.6)
C.fill_between(xs, [26 * m // 100 - 3 for m in xs], [8 * m // 25 - 3 for m in xs], step="mid", color=B, alpha=.15); C.plot([n], [q], "o", color=R, ms=10)
C.text(101, 31.5, "before (slope 8/25)", color="#666666", fontsize=12, ha="right"); C.text(103, 20, "now (slope 0.26)", color=B, fontsize=12); C.text(n + 1.2, q - 2.2, "the tree below", color=R, fontsize=12)
C.set_xlabel("number of nodes of the tree", fontsize=12); C.set_ylabel("first promised place of the last spine node", fontsize=11); C.spines[["top", "right"]].set_visible(False); C.set_title("The last spine node can stand on every place from the line up. The shaded places are new.", fontsize=13)
for i in range(len(w)):
    if i: T.plot([i - 1, i], [0, 0], color=B, lw=2, zorder=1)
    if w[i] == "1": T.plot([i, i], [0, -1], color=GY, lw=1.6, zorder=1); T.plot(i, -1, "o", ms=17, color=GY, zorder=2); T.text(i, -1, leaf[i], color="white", ha="center", va="center", fontsize=8.5, weight="bold")
    e = i in (0, len(w) - 1); T.plot(i, 0, "o", ms=17, color=R if e else B, zorder=2); T.text(i, 0, num[i], color="white", ha="center", va="center", fontsize=8.5, weight="bold")
T.set_xlim(-.7, len(w) - .3); T.set_ylim(-1.6, .7); T.set_aspect("equal"); T.axis("off"); T.set_title(f"A caterpillar with {n} nodes: first spine node on 0, last spine node on {q} (red)", fontsize=13)
for a, b, s in E: D.add_patch(Arc(((a + b) / 2, 0), abs(a - b), abs(a - b) * .8, theta1=0, theta2=180, color=B if s else GY, lw=1.6 if s else 1.1))
for i, x in enumerate(num): D.plot(x, 0, "o", ms=13, color=R if i in (0, len(w) - 1) else B, zorder=3); D.text(x, 0, x, color="white", ha="center", va="center", fontsize=7, weight="bold", zorder=4)
for x in leaf:
    if x is not None: D.plot(x, 0, "o", ms=13, color=GY, zorder=3); D.text(x, 0, x, color="white", ha="center", va="center", fontsize=7, weight="bold", zorder=4)
D.set_xlim(-1, n); D.set_ylim(-1.2, n * .42); D.set_aspect("equal"); D.axis("off"); D.set_title("The same labelling as a linear diagram: every length from 1 to 44 occurs once", fontsize=13)
fig.tight_layout(); fig.savefig("figures/slope26.png", dpi=110)
