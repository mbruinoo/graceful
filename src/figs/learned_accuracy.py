"""figures/learned_accuracy.png: how often the learned player judges a position rightly, against its size. Numbers: src/learned/WRITEUP.md."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

w = [989, 2225, 6145, 19073, 65281, 239105, 912385, 4873729]
lines = [("trees of 10 to 16 nodes (trained on)", [86.4, 86.8, 88.1, 90.8, 92.4, 92.9, 94.1, 94.6], "#8a8a8a", "-", 67.3),
         ("17 nodes (never trained on)", [87.1, 87.4, 88.5, 89.7, 90.4, 90.7, 91.3, 91.6], "#1f6fb2", "--", 64.9),
         ("18 nodes (never trained on)", [87.2, 87.5, 88.6, 89.9, 90.6, 90.9, 91.3, 91.7], "#c2571a", "--", 64.8),
         ("19 nodes (never trained on)", [87.2, 87.5, 88.6, 89.6, 90.6, 91.0, 91.4, 91.4], "#3a8a3a", "--", 64.3)]
fig, ax = plt.subplots(figsize=(6, 7))
for name, ys, col, style, _ in lines:
    ax.plot(w, ys, style, marker="o", color=col, label=name, lw=2)
ax.axhline(65, color="black", lw=1, ls=":")
ax.text(1000, 65.8, "always saying \"can be finished\": 64 to 67%", fontsize=11)
ax.set_xscale("log")
ax.set_ylim(62, 98)
ax.set_xlabel("size of the model (number of weights)", fontsize=13)
ax.set_ylabel("positions judged rightly (%)", fontsize=13)
ax.tick_params(labelsize=12)
ax.set_title("Bigger models judge better, slowly,\nand just as well on larger unseen trees", fontsize=14)
ax.legend(frameon=False, fontsize=11.5, loc="center right")
fig.tight_layout()
fig.savefig("figures/learned_accuracy.png", dpi=170)
