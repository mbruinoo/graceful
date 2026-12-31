# figures/bounded_error.png: the spider with legs of 2 nodes: low/high numberings need error (k-2)/6; crossing needs none.
import math, matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Arc
C = ["#2a78d6", "#d9641e", "#12875a"]
def diag(ax, x0, legs, title):          # spider: centre number x0, legs [(a, b)]
    ax.set_xlim(-.6, 6.6); ax.set_ylim(-1.1, 3.4); ax.axis("off"); ax.set_title(title, fontsize=10)
    for j, (a, b) in enumerate(legs):
        for u, v, st in ((x0, a, "-"), (a, b, "--")):
            L = abs(u-v); m = (u+v)/2
            ax.add_patch(Arc((m, 0), L, L, theta1=0, theta2=180, color=C[j], lw=1.8, ls=st))
            ax.text(m, L/2 + .08, str(L), ha="center", fontsize=8, color=C[j])
    ax.plot(range(7), [0]*7, "ko", ms=5)
    for i in range(7): ax.text(i, -.4, str(i), ha="center", fontsize=9)
    ax.plot([x0], [0], "o", ms=11, mfc="none", mec="k")
fig, ax = plt.subplots(1, 3, figsize=(12, 3.4), gridspec_kw={"width_ratios": [1, 1, 1.1]})
# best low/high numbering for k = 3 (found by brute force below)
import itertools
def E(ls):
    return max(abs(sum(L > t for L in ls) - (6-t)) for t in range(6))
x, a = min(((x, a) for x in range(4) for a in itertools.permutations((4, 5, 6))),
           key=lambda p: E([h-p[0] for h in p[1]] + [h-l for h, l in zip(p[1], [v for v in range(4) if v != p[0]])]))
b = [v for v in range(4) if v != x]
ls = sorted([h-x for h in a] + [h-l for h, l in zip(a, b)])
diag(ax[0], x, list(zip(a, b)), f"low/high (ends of legs and centre in 0..3)\nlengths {ls}: not 1..6")
diag(ax[1], 0, [(6, 1), (4, 3), (2, 5)], "numbers cross the middle\nlengths 1..6 once each: graceful")
ks = [13, 20, 25, 31, 50, 62, 80, 101, 200]; got = [2, 3, 4, 5, 8, 10, 13, 17, 33]
ax[2].plot(range(2, 201), [max(0, math.ceil((k-2)/6)) for k in range(2, 201)], color=C[0], lw=2, label="proved: at least ⌈(k−2)/6⌉")
ax[2].plot(ks, got, "o", color=C[1], label="best low/high found by search")
ax[2].plot([2, 200], [0, 0], color=C[2], lw=2, label="numbers crossing the middle: 0")
ax[2].set_xlabel("k = number of legs"); ax[2].set_title("least possible largest error", fontsize=10)
ax[2].legend(fontsize=8, frameon=False); ax[2].spines[["top", "right"]].set_visible(False)
plt.tight_layout(); plt.savefig("figures/bounded_error.png", dpi=170)
