"""figures/small_power_B.png: a set with its child parts (the counting identity), and the two ways a set and its child set can lie on the line."""
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
from matplotlib.patches import Arc
path = ["s", "a", "a", "a", "s", "b", "b", "s"]; edges = [(i, i+1) for i in range(7)]+[(4, 8), (8, 9)]; lab = path+["c", "c"]
sets = [i for i, x in enumerate(lab) if x == "s"]; child = {x: [i for i, y in enumerate(lab) if y == x] for x in "abc"}
s = len(sets); e = sum(lab[u] == lab[v] == "s" for u, v in edges); c = {x: sum((lab[u] == x) != (lab[v] == x) for u, v in edges) for x in child}
assert sum(k-1 for k in c.values()) == s-1-e
fig, ax = plt.subplots(1, 2, figsize=(13, 4.2), gridspec_kw={"width_ratios": [1, 1.25]}); R, B = "#c0392b", "#2b6cb0"; pos = {i: (i, 0) for i in range(8)} | {8: (4, -1), 9: (4, -2)}
a = ax[0]
for u, v in edges: a.plot(*zip(pos[u], pos[v]), color="#777", lw=1.6, zorder=1)
for i, x in enumerate(lab): a.scatter(*pos[i], s=330, color=R if x == "s" else B, zorder=2)
for x, (px, py) in {"a": (2, .5), "b": (5.5, .5), "c": (5.3, -1.6)}.items(): a.text(px, py, f"part with {c[x]} edge{'s' if c[x] > 1 else ''}", ha="center", color=B, fontsize=11)
a.set_title(f"red: a set of s = {s} nodes, e = {e} edges inside\nextra edges to the parts: 1 + 1 + 0 = s − 1 − e = {s-1-e}", fontsize=12); a.set_xlim(-.5, 7.5); a.set_ylim(-2.5, 1.1); a.axis("off")
b = ax[1]; N = 20
for y, same in ((0, True), (-3.2, False)):
    p, t = (4, N-1-4), ((7, N-1-7) if same else (N-1-7, 7))                 # parent: two nodes of colours 0, 1 at time 8; child at time 14
    b.plot([0, N-1], [y, y], color="#999", lw=1)
    for q, r in ((p[0], t[1]), (p[1], t[0])): b.add_patch(Arc(((q+r)/2, y), abs(q-r), min(abs(q-r)*.28, 2.6), theta1=0, theta2=180, color="#555", lw=1.6))
    L = [abs(p[0]-t[1]), abs(p[1]-t[0])]; assert L[0] == L[1]; S = N-1-L[0]; assert S == ((8+14)/2 if same else 19-(14-8)/2)
    for q, k in zip(p+t, (R, R, B, B)): b.scatter(q, y, s=230, color=k, zorder=3)
    for q, z in zip(p+t, "0101"): b.text(q, y, z, color="w", ha="center", va="center", zorder=4, fontsize=10)
    b.text(9.5, y-.75, f"{'same' if same else 'other'} orientation: both edges have length {L[0]}, slot {S}", ha="center", fontsize=11)
b.set_title("two edges between a set (red) and a child set (blue); 0 and 1 are the colours", fontsize=12); b.set_xlim(-.7, N-.3); b.set_ylim(-4.4, 1.8); b.axis("off")
plt.tight_layout(); plt.savefig("figures/small_power_B.png", dpi=140, facecolor="w")
