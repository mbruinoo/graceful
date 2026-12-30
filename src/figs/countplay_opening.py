"""figures/countplay_opening.png: the least r (lengths left to the exact search) at which half of 80 trees finish. From the
table of src/countplay/OPENING.md (data: src/countplay/results_opening.jsonl). python3 src/figs/countplay_opening.py"""
import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..")
n = [18, 25, 40, 60, 100]
fig, ax = plt.subplots(figsize=(6.5, 5))
ax.plot(n, n, color="#bbbbbb", lw=1, label="r = n (no opening at all)")
ax.plot(n[:4], [12, 18, 32, 56], "s-", color="#e34948", lw=2, ms=8, label="random opening")
ax.plot(n, [8, 10, 22, 40, 84], "o-", color="#2a78d6", lw=2, ms=8, label="opening by the model of log F")
ax.plot(n, [0.9 * x ** (2 / 3) for x in n], "k--", lw=1.2, label="helm's guess, 0.9 n^(2/3)")
ax.annotate("random at 100:\nnot reached by r = 92", xy=(100, 93), xytext=(62, 88), fontsize=10, color="#e34948", arrowprops=dict(arrowstyle="->", color="#e34948"))
ax.set_xlabel("nodes in the tree", fontsize=12)
ax.set_ylabel("r: lengths left for the exact search", fontsize=12)
ax.set_title("How much must be left to exact search for half to finish", fontsize=13)
ax.set_xticks(n)
ax.grid(alpha=.3)
ax.legend(frameon=False, fontsize=10, loc="upper left")
fig.savefig(os.path.join(ROOT, "figures", "countplay_opening.png"), dpi=140, bbox_inches="tight")
