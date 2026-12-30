"""The parity gadget of notes/proofs/constant_B_30dec.md: one example in Z_8."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Arc

fig, axs = plt.subplots(2, 1, figsize=(8, 6.2))
def draw(ax, nums, lens, title):
    names = ["v", "u1", "m", "u2", "w"]
    for i in range(5):
        top = i in (1, 3)
        ax.scatter([i], [0], s=620, color="#e8743b" if top else "#3b6ea8", zorder=3)
        ax.text(i, 0, str(nums[i]), ha="center", va="center", color="white", fontsize=14, zorder=4)
        ax.text(i, -0.42, names[i], ha="center", fontsize=12)
    for i, l in enumerate(lens):
        ax.plot([i, i + 1], [0, 0], color="#444", zorder=1)
        ax.text(i + .5, 0.14, str(l), ha="center", fontsize=13)
    ax.set_title(title, fontsize=11.5)
    ax.set_xlim(-.5, 4.5); ax.set_ylim(-.6, .5); ax.axis("off")
z, h, l1, l2 = 1, 3, 5, 6
y1, y2 = (z + l1) % 8, (z + l2) % 8
def L(a, b): return (a - b) % 8
a = [z, y1, z, y2, z]
draw(axs[0], a, [L(y1, z), L(y1, z), L(y2, z), L(y2, z)], "h = 0: m carries the same number as v and w, so each length comes twice (5, 5, 6, 6)")
m = (z + h) % 8
draw(axs[1], [z, y1, m, y2, z], [L(y1, z), L(y1, m), L(y2, m), L(y2, z)], "h = 3: only m changes; the lengths are now 5, 2, 3, 6, and no other edge of the tree moves")
fig.suptitle("Numbers on nodes, lengths on edges (orange minus blue, mod 8)", fontsize=12)
fig.tight_layout()
fig.savefig("figures/constant_B_gadget.png", dpi=170)
