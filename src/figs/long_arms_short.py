# One row of the table of starts (LONG_ARMS_SHORT.md) as a linear diagram: nodes on 0..n-1, edges as arcs.
import os, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Arc
here = os.path.dirname(os.path.abspath(__file__))
rows = [l.split() for l in open(os.path.join(here, "../lobster/longarms_short/starts.txt")) if l[0] != "#"]
word, c, depth, *pl = next(r for r in rows if len(r[0]) == 4 and r[2] == "1" and set(r[0]) >= {"1", "2"})
pl = list(map(int, pl))
col, E, prev, s = [0], [], 0, 1
for ch in word:
    v = len(col); col.append(s); E.append((prev, v)); prev = v
    if ch != "0":
        m = len(col); col.append(1 - s); E.append((v, m))
        for _ in range(int(ch) - 1): E.append((m, len(col))); col.append(s)
    s ^= 1
n = len(col); pos = [p if k == 0 else n - 1 - p for k, p in zip(col, pl)]
assert sorted(pos) == list(range(n)) and sorted(abs(pos[a] - pos[b]) for a, b in E) == list(range(1, n))
fig, ax = plt.subplots(figsize=(10, 4.6))
ax.axhline(0, color="#bbb", lw=1)
for a, b in E:
    l, r = sorted((pos[a], pos[b]))
    ax.add_patch(Arc(((l + r) / 2, 0), r - l, (r - l) * .7, theta1=0, theta2=180, lw=1.6, color="#345"))
for v in range(n):
    ax.plot(pos[v], 0, "o", ms=10, color="#d55" if v == 0 else "#2a8" if v == prev else ("#222" if col[v] == 0 else "#888"))
    ax.text(pos[v], -.35, str(pos[v]), ha="center", va="top", fontsize=9)
ax.text(pos[0], -.95, "u, place 4", ha="center", color="#d55")
ax.text(pos[prev], -.95, f"x, depth {depth}", ha="center", color="#2a8")
ax.set_title(f"A short start: the node u, then the letters {' '.join(word)} of the arm, labelled on its own")
ax.set_xlim(-.7, n - .3); ax.set_ylim(-1.3, (n - 1) * .36 + .2); ax.axis("off")
fig.savefig(os.path.join(here, "../../figures/long_arms_short.png"), dpi=150, bbox_inches="tight")
