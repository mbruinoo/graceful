# Picture for notes/proofs/cubic_three_steps_eleven_B.md: the eleven things that may hang on a spine node.
import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

LET = "eabcdfghijk"
KIDS = ["-", "", "0", "00", "1", "2", "01", "02", "11", "12", "22"]

fig, axes = plt.subplots(2, 6, figsize=(14, 6.4))
axes = axes.ravel()
for ax, l, kids in zip(axes, LET, KIDS):
    pos, edges = [(0, 0)], []
    if kids != "-":
        pos.append((0, -1)); edges.append((0, 1))
        xs = [0] if len(kids) == 1 else [-0.55, 0.55]
        for x, k in zip(xs, kids):
            c = len(pos); pos.append((x, -2)); edges.append((1, c))
            for lx in ([x] if k == "1" else [x - 0.28, x + 0.28] if k == "2" else []):
                edges.append((c, len(pos))); pos.append((lx, -3))
    ax.plot([-1, 1], [0, 0], color="0.6", lw=6, solid_capstyle="butt", zorder=1)
    for a, b in edges:
        ax.plot(*zip(pos[a], pos[b]), color="black", lw=1.6, zorder=2)
    ax.scatter(*zip(*pos), s=90, color=["#d95f02"] + ["black"] * (len(pos) - 1), zorder=3)
    ax.set_title(f"{l}: {len(pos)} node{'s' if len(pos) > 1 else ''}", fontsize=14)
    ax.set_xlim(-1.15, 1.15); ax.set_ylim(-3.3, 0.35); ax.axis("off")
axes[-1].axis("off")
axes[-1].text(0.5, 0.6, "grey: the spine\norange: the spine node\nat most 3 edges per node,\nnothing more than 3 steps down",
              ha="center", va="center", fontsize=12, transform=axes[-1].transAxes)
fig.suptitle("What can hang on one spine node: all eleven, the full fork k included", fontsize=15)
fig.tight_layout()
out = os.path.join(os.path.dirname(__file__), "..", "..", "figures", "cubic3_eleven_letters.png")
fig.savefig(out, dpi=150)

# second picture: the five small trees without an alpha-labelling (spine = the top row; node 0 is the cap)
fig, axes = plt.subplots(1, 5, figsize=(15, 2.9))
for ax, word in zip(axes, ["abee", "acee", "acae", "aceee", "acbee"]):
    pos, edges, prev, x = [(0, 0)], [], 0, 0.0
    for l in word:
        x += 1.3
        u = len(pos); pos.append((x, 0)); edges.append((prev, u)); prev = u
        kids = KIDS[LET.index(l)]
        if kids == "-":
            continue
        v = len(pos); pos.append((x, -1)); edges.append((u, v))
        for i, _ in enumerate(kids):
            edges.append((v, len(pos))); pos.append((x + (i - (len(kids) - 1) / 2) * 0.8, -2))
    for a, b in edges:
        ax.plot(*zip(pos[a], pos[b]), color="black", lw=1.6, zorder=1)
    ax.scatter(*zip(*pos), s=60, color="black", zorder=2)
    ax.set_title(f"{word}: {len(pos)} nodes", fontsize=13)
    ax.set_xlim(-0.4, 7); ax.set_ylim(-2.3, 0.35); ax.axis("off")
fig.suptitle("The five small trees of the class with no α-labelling (besides the parity trees)", fontsize=14)
fig.tight_layout()
fig.savefig(out.replace("eleven_letters", "eleven_exceptions"), dpi=150)
