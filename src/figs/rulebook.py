"""figures/rulebook_pair.png: the same numbers placed, the same numbers owed, no shared next move (src/rulebook/check.py)."""
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Arc

trees = [("Tree A", "0-1 0-2 0-3 1-4 1-5 2-6 2-7 4-8 6-9", (6, 9), [(6, 3), (6, 5)]),
         ("Tree B", "0-1 0-2 0-3 1-4 1-5 2-6 3-7 4-8 6-9", (4, 8), [(9, 2)])]
nxt = {"Tree A": (2, 6), "Tree B": (1, 4)}   # (next star's centre, the joint it hangs on)
BLUE, RED = "#1f4e99", "#c0392b"

def layout(edges):
    g = {}
    for a, b in edges:
        g.setdefault(a, []).append(b); g.setdefault(b, []).append(a)
    pos, x = {}, [0]
    def go(v, p, d):
        kids = [w for w in g[v] if w != p]
        for w in kids:
            go(w, v, d + 1)
        if kids:
            pos[v] = (sum(pos[w][0] for w in kids) / len(kids), -d)
        else:
            pos[v] = (x[0], -d); x[0] += 1
    go(0, None, 0)
    return pos

fig, ax = plt.subplots(2, 2, figsize=(11, 6.4), gridspec_kw={"height_ratios": [1.15, 1]})
for col, (name, s, (joint, other), wins) in enumerate(trees):
    edges = [tuple(map(int, e.split("-"))) for e in s.split()]
    pos = layout(edges); a = ax[0][col]
    centre = nxt[name][0]
    leaf = [w for e in edges for v, w in (e, e[::-1]) if v == centre and sum(w in f for f in edges) == 1]
    star = {frozenset((centre, joint))} | {frozenset((centre, w)) for w in leaf}
    for u, v in edges:
        col_ = BLUE if {u, v} == {joint, other} else RED if frozenset((u, v)) in star else "#bbbbbb"
        a.plot(*zip(pos[u], pos[v]), color=col_, lw=3 if col_ != "#bbbbbb" else 1.5, zorder=1)
    for v, (px, py) in pos.items():
        a.scatter(px, py, s=300, color="white", edgecolor="black", zorder=2)
        t = {joint: "1", other: "7"}.get(v, "")
        a.text(px, py, t, ha="center", va="center", fontsize=11, fontweight="bold", color=BLUE, zorder=3)
    a.set_title(f"{name}: blue edge already placed (numbers 1 and 7); red star comes next", fontsize=10); a.axis("off")
    b = ax[1][col]
    b.plot([0, 9], [0, 0], color="black", lw=.8)
    def arc(p, q, c, ls="-"):
        b.add_patch(Arc(((p + q) / 2, 0), abs(p - q), abs(p - q) * .75, theta1=0, theta2=180, color=c, lw=2.2, ls=ls))
    arc(1, 7, BLUE)
    for i, (c, l) in enumerate(wins):
        ls = "-" if i == 0 else "--"
        arc(1, c, RED, ls); arc(c, l, RED, ls)
    for i in range(10):
        b.scatter(i, 0, s=130, color="white", edgecolor="black", zorder=3); b.text(i, -.55, str(i), ha="center", fontsize=9)
    words = " or ".join(f"centre {c}, leaf {l}" for c, l in wins)
    b.set_title(f"the only ways on that can be finished: {words}", fontsize=10, color=RED)
    b.set_xlim(-.5, 9.5); b.set_ylim(-1, 3.6); b.axis("off"); b.set_aspect("equal")
fig.suptitle("Same numbers used, same lengths owed, and no next move in common: only the part of the tree still to come differs", fontsize=12)
fig.tight_layout(); fig.savefig("figures/rulebook_pair.png", dpi=170)
