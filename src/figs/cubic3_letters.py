"""src/cubic3/THREE_STEPS.md: the eleven things a spine node may carry, and one tree with an alpha-labelling.
usage: python3 src/figs/cubic3_letters.py   Output: figures/cubic3_three_steps.png"""
import os, sys, matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..")
sys.path.insert(0, os.path.join(ROOT, "src", "cubic3"))
BL, OR, GY, K = "#2a6fb0", "#d9731a", "#9a9a9a", "#222222"
KIDS = {"e": None, "a": [], "b": [0], "c": [0, 0], "d": [1], "f": [2], "g": [0, 1], "h": [0, 2], "i": [1, 1], "j": [1, 2], "k": [2, 2]}

def branch(ch, x, width=.9):
    """positions and edges of one letter hung below a spine node at (x, 0), in the order of THREE_STEPS.md"""
    P, E = [(x, 0)], []
    if KIDS[ch] is None: return P, E
    P.append((x, -1)); E.append((0, 1)); n = len(KIDS[ch])
    for i, leaves in enumerate(KIDS[ch]):
        cx = x + (i - (n - 1) / 2) * width
        c = len(P); P.append((cx, -2)); E.append((1, c))
        for t in range(leaves):
            E.append((c, len(P))); P.append((cx + (t - (leaves - 1) / 2) * .42, -3))
    return P, E

def draw(ax, P, E, new, spine, labels=None):
    for a, b in E: ax.plot(*zip(P[a], P[b]), color=K if a in spine and b in spine else GY, lw=2 if a in spine and b in spine else 1.4, zorder=1)
    for i, (x, y) in enumerate(P):
        c = K if i in spine else (OR if new else BL)
        if labels is None: ax.plot(x, y, "o", color=c, ms=7, zorder=3)
        else:
            ax.plot(x, y, "o", color=c, ms=17, zorder=3); ax.text(x, y, labels[i], color="white", ha="center", va="center", fontsize=8.5, zorder=4)

fig = plt.figure(figsize=(12, 7.2))
gs = fig.add_gridspec(2, 1, height_ratios=[1, 1.15], hspace=.25)
top = fig.add_subplot(gs[0])
x = 0.0
for ch in "eabcdfghijk":
    P, E = branch(ch, 0, .8)
    lo, hi = min(p[0] for p in P), max(p[0] for p in P)
    half = max(.45, (hi - lo) / 2 + .15)
    x += half; P = [(px + x, py) for px, py in P]
    top.plot([x - half + .05, x + half - .05], [0, 0], color=K, lw=2)
    draw(top, P, E, ch not in "eabc", {0})
    top.text(x, .45, ch, ha="center", fontsize=13)
    x += half + .15
top.set_title("what one spine node may carry: blue = the lobster four, orange = reaches 3 steps from the spine", fontsize=11)
top.axis("off"); top.set_ylim(-3.4, .9)

def example(word, own):
    P, E, spine = [(0, 0)], [], {0}
    x, prev = 0.0, 0
    for ch in word:
        Q, F = branch(ch, 0, .8)
        half = max(.55, (max(p[0] for p in Q) - min(p[0] for p in Q)) / 2 + .25)
        x += half + .25; base = len(P)
        P += [(px + x, py) for px, py in Q]; E += [(a + base, b + base) for a, b in F] + [(prev, base)]
        spine.add(base); prev = base; x += half
    col = {0: 0}
    while len(col) < len(P):
        for a, b in E:
            if a in col: col[b] = 1 - col[a]
            elif b in col: col[a] = 1 - col[b]
    k = sum(1 for v in col if col[v] == 0) - 1
    lab = [k - own[i] if col[i] == 0 else own[i] + k + 1 for i in range(len(P))]
    d = sorted(abs(lab[a] - lab[b]) for a, b in E)
    assert d == list(range(1, len(P))) and sorted(lab) == list(range(len(P)))
    assert all(min(lab[a], lab[b]) <= k < max(lab[a], lab[b]) for a, b in E)
    return P, E, spine, lab, k

ROW = "T dkfe 3 3 3 0 0 1 5 2 6 7 5 2 1 4 3 8 9 7 8 4 6"      # a row from src/cubic3/whole.cpp
own = [int(t) for t in ROW.split()[4:]]
bot = fig.add_subplot(gs[1])
P, E, spine, lab, k = example("dkfe", own)
draw(bot, P, E, True, spine, lab)
bot.set_title("the word dkfe (%d nodes) with an alpha-labelling: the edge differences are 1 to %d, and every edge joins a number <= %d to one above" % (len(P), len(P) - 1, k), fontsize=11)
bot.axis("off")
fig.savefig(os.path.join(ROOT, "figures", "cubic3_three_steps.png"), dpi=130, bbox_inches="tight")
