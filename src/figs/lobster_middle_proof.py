"""The four ways a word is taken apart in notes/proofs/lobster_middle_26dec.md (schematic). -> figures/lobster_middle_proof.png   Usage (repo root): python3 src/figs/lobster_middle_proof.py"""
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle as Box
RED, BLUE, GREY, GREEN = "#c0392b", "#5b8fd9", "#9aa5b1", "#2e8b57"
rows = [("1. One cut", "x lowest, y above it", [("x", 45, GREY), ("y", 55, GREEN)], None),
        ("2. Four pieces", "from the lowest places up: M, x, y, N", [("x", 4, RED), ("N", 46, BLUE), ("M: exactly p nodes on side 0", 38, GREY), ("y", 12, GREEN)], None),
        ("3. The last heavy window W, 38 or more nodes after it", "a good window starts at most 7 letters further on: again x, N, M, y", [("x", 4, RED), ("N", 40, BLUE), ("M", 46, GREY), ("y", 10, GREEN)], (40, 45, "W")),
        ("4. The last heavy window W, at most 37 nodes after it", "finitely many readings of the letters at the four marks, by program", [("F", 44, "#dfe4ea"), ("W", 50, "#dfe4ea"), ("R", 6, "#f3c98b")], None)]
f, ax = plt.subplots(figsize=(10.5, 7.4))
for k, (t, s, P, w) in enumerate(rows):
    y, x = -k * 3, 0
    ax.text(0, y + 1.85, t, fontsize=12.5, weight="bold", va="center"); ax.text(0, y + 1.32, s, fontsize=10.5, va="center", color="#444")
    for n, l, c in P:
        ax.add_patch(Box((x, y), l, 1, fc=c, ec="white", lw=2)); ax.text(x + l / 2, y + .5, n, ha="center", va="center", fontsize=11, color="white" if c in (RED, BLUE, GREEN, GREY) else "#222"); x += l
    if w: ax.plot([w[0], w[0] + w[1]], [y - .22] * 2, color="#222", lw=2); ax.text(w[0] + w[1] / 2, y - .5, w[2], ha="center", va="center", fontsize=11)
    if k == 3:
        for m in (1.5, 44, 94, 98.8): ax.plot([m], [y - .25], marker="^", color="#222", ms=8)
ax.set_xlim(-1, 101); ax.set_ylim(-9.6, 2.3); ax.axis("off"); f.savefig("figures/lobster_middle_proof.png", dpi=150, bbox_inches="tight", facecolor="white")
