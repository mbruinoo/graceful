"""figures/learned_choices.png: in a winnable position, what share of the choices keeps it winnable, move by move.
Numbers from src/learned/choices.py (600 games at 14 nodes, 100 at 18)."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

# (which waiting node, from move 2), (what to hang and where, from move 1)
data = {14: ([71, 68, 69, 63, 56, 49, 45, 44, 42, 44, 50], [98, 97, 97, 95, 87, 81, 75, 66, 58, 56, 51, 50]),
        18: ([77, 72, 69, 65, 62, 56, 48, 45, 39, 37, 39, 38, 40, 44, 50], [97, 99, 97, 93, 93, 92, 85, 80, 70, 69, 70, 52, 58, 54, 49, 50])}
fig, axes = plt.subplots(2, 1, figsize=(6, 7.5), sharex=True)
for ax, which, title in ((axes[0], 0, "Which waiting node gets the next edge"), (axes[1], 1, "What to hang there, and at which end")):
    for n, col in ((14, "#1f6fb2"), (18, "#c2571a")):
        ys = data[n][which]
        first = 2 if which == 0 else 1
        ax.plot(range(first, first + len(ys)), ys, "o-", color=col, label=f"trees of {n} nodes", lw=2)
    ax.set_title(title, fontsize=13)
    ax.set_ylim(0, 105)
    ax.set_ylabel("choices that still win (%)", fontsize=11)
    ax.legend(frameon=False, fontsize=11, loc="lower left")
axes[1].set_xlabel("move number (move 1 places the longest edge)", fontsize=12)
fig.suptitle("In a winnable position, the choice narrows\nfrom the middle of the game and stays narrow", fontsize=14)
fig.tight_layout()
fig.savefig("figures/learned_choices.png", dpi=170)
