"""A tail (a leg of 2 nodes on every second spine node) with its two spine ends on fixed places, 44 nodes and 52 nodes:
the same eight-arc block is used once and twice.  Labellings from src/lobster/tailall.cpp.  Writes figures/lobster_tail_repeat.png"""
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Arc
from pathlib import Path
W = [("0202020202020202020202", "4 2 1 3 3 4 6 5 5 7 10 9 9 11 14 13 13 15 19 20 17 21 21 19 20 17 18 18 16 14 15 16 12 10 11 12 8 6 7 8 2 0 0 1"),
     ("02020202020202020202020202", "4 2 1 3 3 4 6 5 5 7 10 9 9 11 14 13 13 15 18 17 17 19 23 24 21 25 25 23 24 21 22 22 20 18 19 20 16 14 15 16 12 10 11 12 8 6 7 8 2 0 0 1")]
fig, ax = plt.subplots(2, 1, figsize=(13, 11.2))
for k, (w, pl) in enumerate(W):
    pl = list(map(int, pl.split())); n = len(pl); ed = []; side = []; sp = []; x = 0
    for i, c in enumerate(w):
        s = x; sp.append(s); side.append(i % 2); x += 1
        if i: ed.append((sp[i-1], s))
        if c == "2": side += [1 - i % 2, i % 2]; ed += [(s, x), (x, x+1)]; x += 2
    lab = [p if s == 0 else n - 1 - p for p, s in zip(pl, side)]
    assert sorted(lab) == list(range(n)) and sorted(abs(lab[a]-lab[b]) for a, b in ed) == list(range(1, n))
    a = ax[k]; new = range(11, 11 + 8*(k+1))
    for u, v in ed:
        l, r = sorted((lab[u], lab[v])); s = n - 1 - (r - l); hot = s in new
        col = ("#d95f02", "#7570b3")[(s-11)//8] if hot else "#b5b5b5"
        a.add_patch(Arc(((l+r)/2, 0), r-l, (r-l)*0.62, theta1=0, theta2=180, color=col, lw=1.9 if hot else 1.0, zorder=3 if hot else 1))
    a.scatter(range(n), [0]*n, s=26, color="#333", zorder=4)
    for e in (sp[0], sp[-1]): a.scatter([lab[e]], [0], s=150, color="#1b9e77", zorder=5, edgecolor="k")
    for i in range(n): a.text(i, -0.95, str(i), ha="center", va="top", fontsize=7.5)
    a.set_xlim(-1, n); a.set_ylim(-2.4, n*0.33); a.axis("off")
    a.set_title(f"{n} nodes: {['the block of 8 arcs once (orange)', 'the same block twice (orange, then purple)'][k]}.  "
                f"The two spine ends (green) stay {lab[sp[0]]} steps from the left end and {n-1-lab[sp[-1]]} steps from the right end.", fontsize=11, loc="left")
fig.tight_layout(); out = Path(__file__).resolve().parents[2] / "figures" / "lobster_tail_repeat.png"; fig.savefig(out, dpi=110)
