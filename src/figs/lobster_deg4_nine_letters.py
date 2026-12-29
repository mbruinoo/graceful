"""notes/proofs/lobster_deg4_nine_letters_B.md: what may hang on a spine node (top) and the 30 trees of the class that have
no alpha-labelling and no parity property (below; the six that need the new letter 3 in orange).
usage: python3 src/figs/lobster_deg4_nine_letters.py   Output: figures/lobster_deg4_nine_letters.png"""
import os, matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..")
BL, OR, GY, K = "#2a6fb0", "#d9730d", "#9a9a9a", "#222222"
H = {"e": (), "d": (0,), "a": (1,), "b": (2,), "c": (3,), "0": (0, 0), "1": (0, 1), "2": (0, 2), "3": (0, 3)}

def hang(ax, x, ch, col, ms):
    for j, leaves in enumerate(sorted(H[ch], reverse=True)):
        side = -1 if j == 0 else 1
        ax.plot([x, x], [0, side * .8], color=GY, lw=1.3, zorder=1); ax.plot(x, side * .8, "o", color=col, ms=ms, zorder=3)
        for t in range(leaves):
            w = x + (t - (leaves - 1) / 2) * .36
            ax.plot([x, w], [side * .8, side * 1.6], color=GY, lw=1.3, zorder=1); ax.plot(w, side * 1.6, "o", color=col, ms=ms, zorder=3)

rows = [l.split() for l in open(os.path.join(ROOT, "tools/meet/referee/work_alpha4_2_B/exceptions.txt"))]
assert len(rows) == 30
rows.sort(key=lambda r: (all("3" in w for w in r[1:]), int(r[0])))
fig = plt.figure(figsize=(16, 14))
gs = fig.add_gridspec(8, 5, height_ratios=[1.8, .45, 1, 1, 1, 1, 1, 1], hspace=.55, wspace=.1)
top = fig.add_subplot(gs[0, :])
names = ["bare", "one leaf", "branch with\n1 leaf", "branch with\n2 leaves", "branch with\n3 leaves", "two leaves",
         "leaf + branch\nwith 1 leaf", "leaf + branch\nwith 2 leaves", "leaf + branch\nwith 3 leaves"]
for i, (ch, name) in enumerate(zip("edabc0123", names)):
    x = i * 1.6; col = OR if ch == "3" else BL
    top.plot([x - .6, x + .6], [0, 0], color=K, lw=2); top.plot(x, 0, "o", color=K, ms=7, zorder=3)
    hang(top, x, ch, col, 7)
    top.text(x, -2.3, "%s\n%s" % (ch, name), ha="center", va="top", fontsize=11)
top.set_ylim(-3.9, 2.2); top.set_xlim(-.9, 13.8); top.axis("off")
top.set_title("The class: at each inner spine node (black), one of these nine hangs (blue; the new one orange)", fontsize=14)
head = fig.add_subplot(gs[1, :]); head.axis("off")
head.text(.5, .2, "The 30 trees of the class with no α-labelling and no parity property (8 to 15 nodes); spine drawn across."
          " The last six (orange) need the new branch pair.", ha="center", fontsize=14, transform=head.transAxes)
for k, row in enumerate(rows):
    ax = fig.add_subplot(gs[2 + k // 5, k % 5])
    new = all("3" in w for w in row[1:])
    word = row[1] if new else next(w for w in row[1:] if "3" not in w)    # a spine that avoids `3` when there is one
    full = "e" + word
    for i, ch in enumerate(full):
        if i: ax.plot([i - 1, i], [0, 0], color=K, lw=1.3, zorder=1)
        ax.plot(i, 0, "o", color=K, ms=5.5, zorder=3); hang(ax, i, ch, OR if new else BL, 5.5)
    n = len(full) + sum(1 + x for c in word for x in H[c]); assert n == int(row[0])
    ax.set_xlim(-.6, 6.4); ax.set_ylim(-1.9, 1.9); ax.set_aspect("equal"); ax.axis("off")
    ax.set_title("%s   (%d nodes)" % (word, n), fontsize=11)
fig.savefig(os.path.join(ROOT, "figures/lobster_deg4_nine_letters.png"), dpi=130, bbox_inches="tight")
