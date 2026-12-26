"""src/catpos/ALLCAT.md: a caterpillar with a long bare run, a node in the middle of the run gets 0; and the two exceptions. The labelling was found by src/catpos/request.cpp and is tested here from the definition.
usage: python3 src/figs/allcat.py    (needs src/catpos/out/request)   Output: figures/allcat.png"""
import subprocess, matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Arc
B, R, GY = "#2a6fb0", "#d1495b", "#9a9a9a"
w, v, t = "0110000000000010110", 7, 0
o = subprocess.run(["src/catpos/out/request", "2000000", "20"], input=f"{w} {v} {t} 0 0 0\n", capture_output=True, text=True).stdout
pos = list(map(int, o.split(" :")[1].split())); L = len(w); n = L + w.count("1")
def tree(w, pos):
    side = [i % 2 for i in range(len(w))]; E = [(i, i + 1) for i in range(len(w) - 1)]
    for i, c in enumerate(w):
        if c == "1": E.append((i, len(side))); side.append(1 - i % 2)
    s0 = side[v]; return E, [p if s == s0 else len(side) - 1 - p for p, s in zip(pos, side)]
E, num = tree(w, pos)
assert sorted(num) == list(range(n)) and sorted(abs(num[a] - num[b]) for a, b in E) == list(range(1, n)) and num[v] == 0
fig, ax = plt.subplots(3, 1, figsize=(13, 11), gridspec_kw=dict(height_ratios=[.5, 1.7, .95])); T, D, X = ax
def draw(ax, w, y, lab, red, x0=0):
    k = len(w)
    for i in range(len(w)):
        if i: ax.plot([x0 + i - 1, x0 + i], [y, y], color=B, lw=2, zorder=1)
    for i, c in enumerate(w):
        if c == "1":
            ax.plot([x0 + i] * 2, [y, y - 1], color=GY, lw=1.6, zorder=1); ax.plot(x0 + i, y - 1, "o", ms=17, color=GY, zorder=2)
            if lab: ax.text(x0 + i, y - 1, lab[k], color="white", ha="center", va="center", fontsize=9, weight="bold")
            k += 1
        ax.plot(x0 + i, y, "o", ms=17, color=R if i in red else B, zorder=2)
        if lab: ax.text(x0 + i, y, lab[i], color="white", ha="center", va="center", fontsize=9, weight="bold")
draw(T, w, 0, num, (v,)); T.set_xlim(-.8, L - .2); T.set_ylim(-1.5, .6); T.set_aspect("equal"); T.axis("off"); T.set_title(f"A caterpillar with {n} nodes and 11 bare spine nodes in a row. The red one gets the number 0.", fontsize=13)
for a, b in E:
    a, b = num[a], num[b]; D.add_patch(Arc(((a + b) / 2, 0), abs(a - b), abs(a - b) * .8, theta1=0, theta2=180, color=B, lw=1.4))
for i in range(n): D.plot(num[i], 0, "o", ms=15, color=R if i == v else B if i < L else GY, zorder=3); D.text(num[i], 0, num[i], color="white", ha="center", va="center", fontsize=8.5, weight="bold", zorder=4)
D.set_xlim(-1, n); D.set_ylim(-1, n * .42); D.set_aspect("equal"); D.axis("off"); D.set_title(f"The same labelling as a linear diagram: every length from 1 to {n - 1} occurs once", fontsize=13)
draw(X, "0" * 17, 0, None, (0, 16)); draw(X, "0111011110", -2.6, None, (4,), 3)
X.text(17.0, 0, "path of 17 nodes (also 21, 25, …):\nthe two ends miss one place,\nthe middle one, 4 of 0 … 8", va="center", fontsize=11); X.text(17.0, -3.1, "only one node with two neighbours:\nit takes the places 0, 2, 4, … only", va="center", fontsize=11)
X.set_xlim(-.8, 25); X.set_ylim(-4.2, .7); X.set_aspect("equal"); X.axis("off"); X.set_title("The only two kinds of exception found from 16 nodes on (red)", fontsize=13)
fig.tight_layout(); fig.savefig("figures/allcat.png", dpi=110)
