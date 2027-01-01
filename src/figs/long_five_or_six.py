"""How many ordinary designations one repair list asks for (Folz, section 4; C. D. Long, Part A section 4.4).
Left: one path window as a tree piece, one entry already fixed and the five others coloured.
Below it the same window on the number line with example numbers (re-checked here). Right: the count for each list."""
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
from matplotlib.patches import Arc, FancyBboxPatch

M = 1000
num = {"a": 520, "x": 180, "y": 790, "b": 519}           # example only
assert num["b"] - num["a"] == int(.499*M) - int(.500*M)   # the anchor pair keeps its fixed difference
ends = [("a", "x"), ("x", "y"), ("y", "b")]
ln = [abs(num[u] - num[v]) for u, v in ends]
assert len(set(num.values())) == 4 and len(set(ln)) == 3 and all(1 <= d <= .8*M for d in ln)

FIX = "#222222"
C = ["#2a78d6", "#1baa7a", "#eda100", "#d6455d", "#7a52c7"]
pair, cx, cy, l1, l3 = C
f = plt.figure(figsize=(14, 7.6))
gs = f.add_gridspec(2, 2, width_ratios=[1.05, 1], height_ratios=[1, 1.05], wspace=.06, hspace=.05)

ax = f.add_subplot(gs[0, 0]); ax.axis("off"); ax.set_xlim(-.6, 3.6); ax.set_ylim(-1.5, 1.3)
pos = {"a": (0, .35), "x": (1, -.35), "y": (2, -.35), "b": (3, .35)}
for (u, v), col, name, off in zip(ends, [l1, FIX, l3], ["length |x-a|\ndesignation 4", "length |y-x|\nalready fixed", "length |b-y|\ndesignation 5"], [(-.42, -.28), (0, -.72), (.42, -.28)]):
    ax.plot(*zip(pos[u], pos[v]), color=col, lw=5, zorder=1)
    ax.text((pos[u][0]+pos[v][0])/2+off[0], (pos[u][1]+pos[v][1])/2+off[1], name, ha="center", va="center", fontsize=10.5, color=col)
ax.add_patch(FancyBboxPatch((-.25, .15), 3.5, .4, boxstyle="round,pad=.06", fc="none", ec=pair, lw=2, ls="--"))
ax.text(1.5, .78, "designation 1: the anchor pair (a, b), both ends as ONE entry", ha="center", color=pair, fontsize=11)
for v, col in zip("axyb", [pair, cx, cy, pair]):
    ax.scatter(*pos[v], s=800, color="white", edgecolor=col, lw=4, zorder=2); ax.text(*pos[v], v, ha="center", va="center", fontsize=14, zorder=3)
ax.text(1, -.72, "designation 2", ha="center", color=cx, fontsize=10.5); ax.text(2, -.72, "designation 3", ha="center", color=cy, fontsize=10.5)
ax.set_title("One list: repair through a fixed middle length of a path of 4 nodes", fontsize=12.5)

bx = f.add_subplot(gs[1, 0]); bx.axis("off"); bx.set_xlim(-40, 1040); bx.set_ylim(-150, 420)
bx.plot([0, M], [0, 0], color="#bbb", lw=2)
for (u, v), col, d in zip(ends, [l1, FIX, l3], ln):
    lo, hi = sorted((num[u], num[v])); h = .95*(hi-lo)
    bx.add_patch(Arc(((lo+hi)/2, 0), hi-lo, h, theta1=0, theta2=180, color=col, lw=3))
    bx.text((lo+hi)/2, h/2+14, str(d), ha="center", color=col, fontsize=11)
for v, col, dx, dy in (("x", cx, 0, -50), ("y", cy, 0, -50), ("b", pair, None, None), ("a", pair, None, None)):
    bx.scatter([num[v]], [0], s=110, color=col, zorder=3)
    if dx is not None: bx.text(num[v]+dx, dy, f"{v} = {num[v]}", ha="center", color=col, fontsize=11)
bx.text((num["a"]+num["b"])/2, -50, f"b = {num['b']}, a = {num['a']}", ha="center", color=pair, fontsize=11)
bx.text(500, -125, "the same window on the number line, example numbers with M = 1000", ha="center", fontsize=10, color="#555")

rx = f.add_subplot(gs[:, 1])
rows = [("repair step, path window", 5, "o"), ("preparing a path anchor", 5, "o"), ("repair step, leaf window or join", 2, "o"),
        ("sign correction, one piece", 2, "o"), ("parity correction", 1, "o"), ("central step, path window", 5, "p"),
        ("central step, leaf window or join", 2, "p"), ("padding, one fresh row (own argument)", 6, "b")]
sty = {"o": dict(color="#2a78d6"), "p": dict(color="#b8b8b8"), "b": dict(color="white", edgecolor="#777", hatch="///")}
for i, (name, k, t) in enumerate(rows):
    y = len(rows) - i - (0 if t == "o" else .5 if t == "p" else .9)
    rx.barh(y, k, height=.55, **sty[t]); rx.text(k+.12, y, str(k), va="center", fontsize=12)
    rx.text(0, y+.43, name, fontsize=10.5)
rx.axvline(5.55, color="#d6455d", lw=2, ls="--"); rx.text(5.65, 8.45, "a sixth ordinary one\nwould not fit the\nnumbers (row A4.5b)", color="#d6455d", fontsize=10, va="top")
rx.set_xlim(0, 7.6); rx.set_ylim(-.4, 9.0); rx.set_yticks([]); rx.set_xticks(range(7))
for s in ("top", "right", "left"): rx.spines[s].set_visible(False)
rx.set_title("Entries asked of each list", fontsize=12.5)
rx.set_xlabel("blue: ordinary designations   grey: fresh packet ports   hatched: handled by a separate box count")
f.savefig("figures/long_five_or_six.png", dpi=110, bbox_inches="tight")
print("lengths", ln)
