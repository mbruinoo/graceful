# A 6-node tree where v cannot be given 0 in a graceful labelling, with two labellings that use one spare number:
# lengths 1..5 (b = 6) and lengths 2..6 (b = 1). The script checks both, and that no graceful labelling has v on 0.
import itertools, os
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Arc

par = {"p": "v", "q": "p", "r": "p", "s": "v", "t": "s"}          # child: parent; v is the root
pos = {"v": (2, 2), "p": (1, 1), "s": (3, 1), "q": (.5, 0), "r": (1.5, 0), "t": (3, 0)}
col = dict(zip(par, ["#1b6ca8", "#d1495b", "#edae49", "#00798c", "#8d5a97"]))
nodes = ["v"] + list(par); m = len(par)

def lengths(f): return {c: abs(f[c] - f[p]) for c, p in par.items()}
assert not any(sorted(lengths(f).values()) == list(range(1, m+1))
               for f in (dict(zip(nodes, (0,) + x)) for x in itertools.permutations(range(1, m+1))))

def find(b):
    for x in itertools.permutations(range(1, m+2)):
        f = dict(zip(nodes, (0,) + x[:m]))
        if sorted(lengths(f).values()) == [d for d in range(1, m+2) if d != b]: return f

fig, ax = plt.subplots(2, 2, figsize=(11, 6.4), gridspec_kw={"width_ratios": [1, 2]})
for row, b in enumerate((m+1, 1)):
    f = find(b); ln = lengths(f); free = (set(range(1, m+2)) - set(f.values())).pop()
    t, d = ax[row]
    for c, p in par.items():
        t.plot(*zip(pos[c], pos[p]), color=col[c], lw=3, zorder=1)
        side = -.16 if pos[c][0] < pos[p][0] else .09
        t.text((pos[c][0]+pos[p][0])/2 + side, (pos[c][1]+pos[p][1])/2, str(ln[c]), color=col[c], fontsize=12, weight="bold")
    for n, (x, y) in pos.items():
        t.scatter(x, y, s=520, color="#222" if n == "v" else "white", edgecolor="#222", zorder=2)
        t.text(x, y, str(f[n]), ha="center", va="center", color="white" if n == "v" else "#222", fontsize=13, zorder=3)
    t.text(2.18, 2.08, "v", fontsize=14, style="italic")
    t.set_xlim(0, 3.5); t.set_ylim(-.35, 2.4); t.axis("off")
    d.plot([-.3, m+1.3], [0, 0], color="#999", lw=1)
    for c, p in par.items():
        a, z = sorted((f[c], f[p])); w = z - a
        d.add_patch(Arc(((a+z)/2, 0), w, w, theta1=0, theta2=180, color=col[c], lw=3))
        d.text((a+z)/2, w/2 + .08, str(ln[c]), color=col[c], ha="center", va="bottom", fontsize=12, weight="bold")
    for x in range(m+2):
        used = x != free
        d.scatter(x, 0, s=420, color="#222" if x == 0 else "white", edgecolor="#222" if used else "#aaa",
                  linestyle="-" if used else ":", zorder=2)
        d.text(x, 0, str(x), ha="center", va="center", color="white" if x == 0 else "#222" if used else "#aaa", zorder=3)
    d.set_xlim(-.5, m+1.5); d.set_ylim(-.55, 3.6); d.set_aspect("equal"); d.axis("off")
    d.set_title(f"lengths {'1 to 5' if b == m+1 else '2 to 6'}: length {b} left out, number {free} spare", fontsize=12)
fig.suptitle("6 nodes, 5 edges. v cannot be 0 in a graceful labelling; with one spare number it can", fontsize=13)
fig.tight_layout()
fig.savefig(os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../figures/every_length_spare.png"), dpi=110)
