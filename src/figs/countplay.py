"""Pictures for src/countplay/WRITEUP.md. python3 src/figs/countplay.py
figures/countplay.png: share of games finished against size, and one lost game with F (exact) and the model's estimate beside each row.
figures/countplay_bigbranch.png: the smallest tree lost by "hang a largest branch next"."""
import os, sys, json, math, random
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Arc

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..")
sys.path.insert(0, os.path.join(ROOT, "src", "countplay"))
from common import *
from play_count import PLAYERS, play

R = {}
for line in open(os.path.join(ROOT, "src", "countplay", "results.jsonl")):
    d = json.loads(line)
    R[d["player"], d["n"], d["kind"]] = d
sizes = [14, 18, 25, 40]
share = lambda p, key: [100 * (R[p, n, "random"][key] + R[p, n, "awkward"][key]) / 80 for n in sizes]

fig = plt.figure(figsize=(8, 15))
gs = fig.add_gridspec(2, 1, height_ratios=[1, 2.5], hspace=.3)
ax = fig.add_subplot(gs[0])
for p, label, c, m in [("model_log_ahead", "model of log F, one step ahead", "#2a78d6", "o"), ("model_log", "model of log F", "#1baf7a", "s"),
                       ("short2", "two-number formula", "#eda100", "^"), ("crude", "crude count", "#e34948", "v"), ("blind", "random (never dead)", "#777777", "x")]:
    ax.plot(range(4), share(p, "finished"), marker=m, color=c, label=label, lw=2, ms=8)
ax.plot(range(4), [100 * x / 80 for x in (36, 17, 5, 0)], "k--", lw=1.5, label="yesterday's learned player")
ax.set_xticks(range(4), sizes)
ax.set_xlabel("nodes in the tree", fontsize=13)
ax.set_ylabel("% of 80 games finished, no take-backs", fontsize=12)
ax.set_title("No player finishes a tree of 40 nodes", fontsize=15)
ax.legend(fontsize=11, frameon=False)
ax.grid(alpha=.3)

# one lost game on 14 nodes, the model of log F
n, G = 14, PLAYERS["model_log"]
trees = test_trees(n)[0][1]
rng = random.Random(1)
for t in trees:
    won, trail, v = play(G, t, n, None, rng)
    F = exact(n, [text(t, p) for p, _ in trail])
    zero = next((i for i, f in enumerate(F) if f == 0), None)
    if not won and zero and 6 <= zero <= 8 and len(trail) >= zero + 2:
        break
ax = fig.add_subplot(gs[1])
rows = trail[: zero + 3]
F = F[: len(rows)]
step = 8.0
used_prev, arcs = 1, []
for i, (pos, g) in enumerate(rows):
    y = -i * step
    if i:
        new = (pos[0] ^ used_prev).bit_length() - 1
        length = n - i
        other = next(z for z in (new - length, new + length) if 0 <= z < n and used_prev >> z & 1 and (z in waits))
        arcs.append((min(new, other), max(new, other)))
    for x in range(n):
        ax.plot(x, y, "o", ms=6, color="black" if pos[0] >> x & 1 else "white", mec="black", zorder=3)
    for k, (a, b) in enumerate(arcs):
        ax.add_patch(Arc(((a + b) / 2, y), b - a, min(b - a, 13) * .9, theta1=0, theta2=180, color="#e34948" if k == len(arcs) - 1 and i == zero else "#333333", lw=2 if k == len(arcs) - 1 else 1))
    waits = {x for x, _ in pos[1]}
    for x in waits:
        ax.plot(x, y, "o", ms=12, mfc="none", mec="#2a78d6", mew=2, zorder=4)
    est = "" if g is None else f"{math.exp(g) - .5:,.0f}" if g < 1e8 else "1"
    ax.text(n - .2, y, f"F = {F[i]:,.0f}" + (f"    model: {max(math.exp(g) - .5, 0):,.0f}" if g is not None and g < 1e8 else ""),
            va="center", fontsize=12, color="#e34948" if F[i] == 0 else "black")
    used_prev = pos[0]
for x in range(n):
    ax.text(x, -(len(rows) - 1) * step - 3, str(x), ha="center", va="top", fontsize=10)
ax.set_xlim(-.6, n + 8)
ax.set_ylim(-(len(rows) - 1) * step - 7, 11)
ax.axis("off")
ax.set_title(f"A lost game on 14 nodes. F = true number of ways to finish;\n\"model\" = its estimate. The red arc loses (F = 0) and it does not notice.\nBlue rings: nodes with branches still to hang.", fontsize=12)
fig.savefig(os.path.join(ROOT, "figures", "countplay.png"), dpi=130, bbox_inches="tight")

fig, ax = plt.subplots(figsize=(6, 3.6))
P = {0: (0, 0), 1: (-1, -.6), 2: (-2, -1.2), 3: (1, -.6), 4: (2, -1.2), 5: (0, -1)}
for a, b in [(0, 1), (0, 3), (0, 5), (1, 2), (3, 4)]:
    ax.plot(*zip(P[a], P[b]), color="#333333", lw=2)
for v, (x, y) in P.items():
    ax.plot(x, y, "o", ms=14, color="black")
ax.set_title("Legs of 2, 2 and 1 nodes: the smallest tree lost by\n\"always hang a largest waiting branch next\"", fontsize=12)
ax.axis("off")
ax.margins(.15)
fig.savefig(os.path.join(ROOT, "figures", "countplay_bigbranch.png"), dpi=130, bbox_inches="tight")
print("zero at move", zero)
