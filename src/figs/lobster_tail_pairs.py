"""Which pairs of places (first spine end, last spine end) are settled for one tail of 51 nodes: notes/proofs/lobster_tails_26dec.md.
Writes figures/lobster_tail_pairs.png"""
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Patch
from pathlib import Path
w = "10102020202020202020202012"; size = [0, 0]
for i, c in enumerate(w):
    for j in range(1 + int(c)): size[(i + j) % 2] += 1
P, G = size[0], size[(len(w) - 1) % 2]
C = {"near": "#1b9e77", "far": "#7570b3", "corner": "#d9d9d9", "strip": "#ffffff"}
fig, ax = plt.subplots(figsize=(8.6, 7.4)); n = 0
for p in range(P):
    for q in range(G):
        a, b = P - 1 - p, G - 1 - q
        k = "corner" if max(p, q) < 4 or max(a, b) < 4 else "near" if min(p, q) <= 2 or min(a, b) <= 2 else "far" if abs(p - q) >= 14 else "strip"
        ax.add_patch(plt.Rectangle((p - .45, q - .45), .9, .9, fc=C[k], ec="#999", lw=.4))
ax.set_xlim(-1, P); ax.set_ylim(-1, G); ax.set_aspect("equal"); ax.set_xlabel("place of the first spine node"); ax.set_ylabel("place of the last spine node")
ax.set_title(f"One tail, {sum(size)} nodes: each square is a pair of places for the two spine ends", loc="left", fontsize=11)
ax.legend(handles=[Patch(fc=C["near"], ec="#999", label="theorem"), Patch(fc=C["far"], ec="#999", label="corollary (places at least 14 apart)"), Patch(fc=C["corner"], ec="#999", label="corner: not claimed"), Patch(fc=C["strip"], ec="#999", label="strip: not settled")], loc="upper left", bbox_to_anchor=(1.01, 1), frameon=False)
fig.savefig(Path(__file__).resolve().parents[2] / "figures" / "lobster_tail_pairs.png", dpi=130, bbox_inches="tight")
