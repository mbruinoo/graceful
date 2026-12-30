#!/usr/bin/env python3
"""The augmenting path of notes/proofs/klnk_B_30dec.md on one small example in Z7 (value = leaf number - neighbour's number)."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Circle
ORANGE, BLUE, GREY = "#d9730d", "#2b6cb0", "#999999"
# leaves: (name, pattern); two assignments, checked
before = {"leaf 1": (1, 4), "leaf 2": (2, None), "leaf 3": (2, None)}
after  = {"leaf 1": (1, None), "leaf 2": (2, 5), "leaf 3": (2, 4)}
assert {(y - z) % 7 for z, y in after.values() if y is not None} == {3, 2}
assert (4 - 1) % 7 == 3 and (5 - 2) % 7 == 3 and (4 - 2) % 7 == 2 and (5 - 2) % 7 not in (1, 2)
fig, axes = plt.subplots(1, 2, figsize=(10, 4))
for ax, (title, st) in zip(axes, [("stuck: number 5 and value 2 are left over,\nand no free leaf has a neighbour numbered 5 − 2 = 3", before),
                                  ("after swapping along the path 5 → 3 → 4 → 2:\nboth wishes met, leaf 1 is free again", after)]):
    ax.plot([0, 0], [0, 2], color="black", lw=1.2, zorder=1)       # the inner nodes: a path
    for row, (name, (z, y)) in enumerate(st.items()):
        h = 2 - row
        ax.plot([0, 1], [h, h], color="black", lw=1.2, zorder=1)
        ax.add_patch(Circle((0, h), 0.16, facecolor="white", edgecolor="black", lw=2, zorder=2))
        ax.text(0, h, str(z), ha="center", va="center", fontsize=13, zorder=3)
        ax.add_patch(Circle((1, h), 0.16, facecolor=BLUE if y is not None else "white", edgecolor=BLUE, lw=2, zorder=2))
        if y is not None:
            ax.text(1, h, str(y), ha="center", va="center", color="white", fontsize=13, zorder=3)
            ax.text(1.28, h, f"value {y} − {z} = {(y - z) % 7}", va="center", fontsize=11, color=ORANGE)
        ax.text(1, h + 0.23, name, ha="center", fontsize=9, color=GREY)
    ax.set_title(title, fontsize=11)
    ax.set_xlim(-0.4, 2.4); ax.set_ylim(-0.4, 2.55); ax.set_aspect("equal"); ax.axis("off")
fig.text(0.5, 0.02, "Wanted from the leaves, in Z7: numbers 4 and 5 once each, values 3 and 2 once each. "
         "The pattern of a leaf is its neighbour's number.", ha="center", fontsize=9)
fig.tight_layout(rect=(0, 0.05, 1, 1))
fig.savefig("figures/klnk_B.png", dpi=170)
