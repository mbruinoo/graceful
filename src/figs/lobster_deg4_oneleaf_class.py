"""notes/proofs/lobster_deg4_one_file_B.md: what may hang on a spine node (top) and the 24 trees of the class that have
no alpha-labelling and no parity property (below).
usage: python3 src/figs/lobster_deg4_oneleaf_class.py   Output: figures/lobster_deg4_oneleaf_class.png"""
import os, matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..")
BL, GY, K = "#2a6fb0", "#9a9a9a", "#222222"
H = {"e": (), "d": (0,), "a": (1,), "b": (2,), "c": (3,), "0": (0, 0), "1": (0, 1), "2": (0, 2)}

def draw(ax, word, ends=True, step=1.0):
    """spine nodes black, branches blue; a second branch goes above the spine"""
    full = ("e" if ends else "") + word
    def dot(x, y, c): ax.plot(x, y, "o", color=c, ms=5.5, zorder=3)
    def line(p, q): ax.plot(*zip(p, q), color=GY, lw=1.3, zorder=1)
    for i, ch in enumerate(full):
        s = (i * step, 0)
        if i: line(((i - 1) * step, 0), s)
        dot(*s, K)
        br = sorted(H[ch], reverse=True)
        for j, leaves in enumerate(br):
            side = -1 if j == 0 else 1
            v = (s[0], side * .8); line(s, v); dot(*v, BL)
            for t in range(leaves):
                w = (s[0] + (t - (leaves - 1) / 2) * .36, side * 1.6); line(v, w); dot(*w, BL)

fig = plt.figure(figsize=(13, 14))
gs = fig.add_gridspec(8, 4, height_ratios=[1.7, .45, 1, 1, 1, 1, 1, 1], hspace=.55, wspace=.1)
top = fig.add_subplot(gs[0, :])
letters = "edabc012"
names = ["bare", "one leaf", "branch with\n1 leaf", "branch with\n2 leaves", "branch with\n3 leaves", "two leaves", "leaf + branch\nwith 1 leaf",
         "leaf + branch\nwith 2 leaves"]
for i, (ch, name) in enumerate(zip(letters, names)):
    x = i * 1.55
    top.plot([x - .55, x + .55], [0, 0], color=K, lw=2)
    top.plot(x, 0, "o", color=K, ms=7, zorder=3)
    for j, leaves in enumerate(sorted(H[ch], reverse=True)):
        side = -1 if j == 0 else 1
        top.plot([x, x], [0, side * .8], color=GY, lw=1.4); top.plot(x, side * .8, "o", color=BL, ms=7, zorder=3)
        for t in range(leaves):
            w = x + (t - (leaves - 1) / 2) * .36
            top.plot([x, w], [side * .8, side * 1.6], color=GY, lw=1.4); top.plot(w, side * 1.6, "o", color=BL, ms=7, zorder=3)
    top.text(x, -2.35, "%s\n%s" % (ch, name), ha="center", va="top", fontsize=10.5)
top.set_ylim(-3.8, 2.3); top.set_xlim(-.9, 11.8); top.axis("off")
top.set_title("The class: at each inner spine node (black), one of these eight hangs (blue)", fontsize=14)
head = fig.add_subplot(gs[1, :]); head.axis("off")
head.text(.5, .2, "The 24 trees of the class with no α-labelling and no parity property (8 to 14 nodes); spine drawn across",
          ha="center", fontsize=14, transform=head.transAxes)
rows = [l.split() for l in open(os.path.join(ROOT, "tools/meet/referee/work_alpha4_B/exceptions_B.txt"))]
assert len(rows) == 24
for k, row in enumerate(rows):
    ax = fig.add_subplot(gs[2 + k // 4, k % 4])
    word = row[1]; draw(ax, word)
    n = len(word) + 1 + sum(1 + x for c in word for x in H[c]); assert n == int(row[0])
    ax.set_xlim(-.6, 6.4); ax.set_ylim(-1.9, 1.9); ax.set_aspect("equal"); ax.axis("off")
    ax.set_title("%s   (%d nodes)" % (word, n), fontsize=10)
fig.savefig(os.path.join(ROOT, "figures/lobster_deg4_oneleaf_class.png"), dpi=130, bbox_inches="tight")
