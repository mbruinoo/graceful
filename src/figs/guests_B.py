# Picture for notes/proofs/guests_B_29dec.md: the pieces stacked, with the one run that is cut in two.
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt, os
from matplotlib.patches import Rectangle
root = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..")
fig, ax = plt.subplots(figsize=(11, 5))
# name, width, colour, what the lower end is asked for, what the upper end is asked for
pieces = [("A0", 2.6, "#9db8d9", "place p", "depth π1"), ("X1", 1.0, "#f4c27a", "", ""),
          ("b", 2.0, "#9db8d9", "place δ1", "depth 1"), ("a", 2.0, "#c9daea", "place 1", "depth π2"),
          ("X2", 1.0, "#f4c27a", "", ""), ("A2", 2.6, "#9db8d9", "place δ2", "depth e")]
x = 0
for i, (n, w, c, lo, hi) in enumerate(pieces):
    y = i * 0.62
    ax.add_patch(Rectangle((x, y), w, 0.62, color=c))
    ax.text(x + w / 2, y + 0.31, n, ha="center", va="center", fontsize=12)
    if lo: ax.text(x + 0.05, y - 0.06, lo, fontsize=9, va="top", ha="left")
    if hi: ax.text(x + w - 0.05, y + 0.68, hi, fontsize=9, va="bottom", ha="right")
    if i < len(pieces) - 1: ax.plot([x + w - 0.04, x + w + 0.04], [y + 0.45, y + 0.8], color="black", lw=1.6)
    x += w
ax.text(0, 4.35, "Each piece has its own α-labelling; stacked on the two sides, lowest first.\n"
        "An edge joining two neighbouring blocks gets the one missing sum when  depth below = place above.", fontsize=11)
ax.text(5.9, 0.35, "X1, X2: guests, u on place π, at depth δ\nb a: the run between a tight pair, cut in two", fontsize=10)
ax.set_xlim(-0.2, x + 0.3); ax.set_ylim(-0.3, 4.95); ax.axis("off")
plt.tight_layout(); plt.savefig(os.path.join(root, "figures/guests_B.png"), dpi=130)
