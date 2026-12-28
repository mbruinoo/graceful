"""src/lobster/ALPHA4_2.md: one lobster whose two-branch spine nodes have a single leaf as one branch, with an alpha-labelling,
as a tree and as a linear diagram.  usage: python3 src/figs/lobster_deg4_twoarm.py   Output: figures/lobster_deg4_twoarm.png"""
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Arc
B, Y, GY = "#2a6fb0", "#e0a11b", "#9a9a9a"
W, NUM = "b3a3e", "10 9 9 4 3 8 8 7 7 2 1 2 5 6 0 5 0 6 4 3 1"      # ../lobster/deg4/auto/whole.cpp: "T S b3a3e 8 1 ...", first leaf first
C = {"a": [1], "b": [2], "3": [0, 3], "e": []}
word = "e" + W; pts = []; E = []; col = []; last = None
for i, ch in enumerate(word):
    s = len(pts); pts.append((i * 2.4, 0)); col.append(i % 2)
    if last is not None: E.append((last, s))
    last = s
    for side, k in zip((-1, 1) if len(C[ch]) == 1 else (1, -1), C[ch]):
        side = -1 if len(C[ch]) == 1 else side
        b = len(pts); pts.append((i * 2.4, 1.2 * side)); col.append(1 - i % 2); E.append((s, b))
        for t in range(k):
            pts.append((i * 2.4 + (t - (k - 1) / 2) * .65, 2.4 * side)); col.append(i % 2); E.append((b, len(pts) - 1))
own = list(map(int, NUM.split())); assert len(own) == len(pts); n = len(pts)
low = col[0]; lab = [x if c == low else n - 1 - x for x, c in zip(own, col)]
if sorted(abs(lab[a] - lab[b]) for a, b in E) != list(range(1, n)) or sorted(lab) != list(range(n)):
    low = 1 - low; lab = [x if c == low else n - 1 - x for x, c in zip(own, col)]
assert sorted(lab) == list(range(n)) and sorted(abs(lab[a] - lab[b]) for a, b in E) == list(range(1, n))
split = max(lab[v] for v in range(n) if col[v] == low) + .5
assert all(min(lab[a], lab[b]) < split < max(lab[a], lab[b]) for a, b in E)
fig, (top, bot) = plt.subplots(2, 1, figsize=(12, 11), gridspec_kw={"height_ratios": [1.2, 1.5]})
for a, b in E:
    top.plot(*zip(pts[a], pts[b]), color=GY, lw=1.6, zorder=1)
    x, y = sorted((lab[a], lab[b])); bot.add_patch(Arc(((x + y) / 2, 0), y - x, y - x, theta1=0, theta2=180, color=GY, lw=1.2))
for v, (x, y) in enumerate(pts):
    c = B if col[v] == low else Y
    top.plot(x, y, "o", ms=20, color=c, zorder=2); top.text(x, y, lab[v], ha="center", va="center", color="white", fontsize=10, weight="bold", zorder=3)
    bot.plot(lab[v], 0, "o", ms=14, color=c, zorder=2); bot.text(lab[v], -.9, lab[v], ha="center", va="top", fontsize=10)
bot.plot([split, split], [0, n * .55], "--", color="#b03030", lw=1.2); bot.text(split + .15, n * .53, "a gap with every arc above it", color="#b03030", fontsize=11)
top.set_title("Two branches at a spine node, one of them a single leaf: every edge length 1 to %d once (an α-labelling)" % (n - 1), fontsize=13)
for ax in (top, bot): ax.set_aspect("equal"); ax.axis("off")
bot.set_xlim(-1, n); bot.set_ylim(-2.5, n / 2 + 1); top.set_xlim(-1, 2.4 * len(word) - 1.4); top.set_ylim(-3, 3)
fig.tight_layout(); fig.savefig("figures/lobster_deg4_twoarm.png", dpi=130, facecolor="white")
