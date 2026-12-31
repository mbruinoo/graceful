"""figures/one_plan.png: inner nodes at the two ends of the number line, leaf numbers in the middle.
Left: the scheme.  Right: a tree of 17 nodes numbered so; the script finds the numbering and re-checks it."""
import itertools, matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Arc, Rectangle
core = [0, 16, 1, 15, 2]; counts = [2, 3, 2, 3, 2]; n = 17
free = [x for x in range(n) if x not in core]
used = {abs(a-b) for a, b in zip(core, core[1:])}
def fill(h, left, lens):
    if h == len(core): return []
    for S in itertools.combinations(sorted(left), counts[h]):
        d = {abs(core[h]-b) for b in S}
        if len(d) == counts[h] and not d & lens:
            r = fill(h+1, left-set(S), lens | d)
            if r is not None: return [S]+r
for counts in (c for c in itertools.product(range(1, 5), repeat=5) if sum(c) == n-5):
    sol = fill(0, set(free), set(used))
    if sol: break
assert sol
edges = list(zip(core, core[1:])) + [(core[h], b) for h, S in enumerate(sol) for b in S]
assert sorted(abs(a-b) for a, b in edges) == list(range(1, n))
assert sorted(core+[b for S in sol for b in S]) == list(range(n))
B, O = "#2b6cb0", "#dd6b20"
fig, (a, t, l) = plt.subplots(1, 3, figsize=(15, 4.6), gridspec_kw=dict(width_ratios=[1, 1, 1.5]))
a.set_xlim(0, 10); a.set_ylim(-3, 5); a.axis("off")
for x, w, col, s in ((0, 2, B, "inner nodes\n(fixed)"), (2, 6, O, "leaf numbers\n(each leaf split,\nthen rounded)"), (8, 2, B, "inner nodes\n(fixed)")):
    a.add_patch(Rectangle((x, 0), w, .6, color=col)); a.text(x+w/2, -.3, s, ha="center", va="top", fontsize=10)
for p, q in ((.8, 9.2), (1.4, 8.4)): a.add_patch(Arc(((p+q)/2, .6), q-p, (q-p)*.9, theta1=0, theta2=180, color=B, lw=1.5))
for p, q in ((1, 4.5), (1, 6.5), (9, 3.5), (9, 5.5)): a.add_patch(Arc(((p+q)/2, .6), abs(q-p), abs(q-p)*.7, theta1=0, theta2=180, color=O, lw=1.2))
a.set_title("the plan")
pos = {core[i]: (i*2.0, 0 if i % 2 == 0 else .8) for i in range(5)}
for h, S in enumerate(sol):
    for k, b in enumerate(S): pos[b] = (h*2.0+(k-(len(S)-1)/2)*.6, -1.4 if h % 2 == 0 else 2.2)
for u, v in edges:
    t.plot(*zip(pos[u], pos[v]), color=B if u in core and v in core else O, lw=1.5, zorder=1)
for x, (px, py) in pos.items():
    t.scatter(px, py, s=330, color=B if x in core else O, zorder=2); t.text(px, py, x, color="white", ha="center", va="center", fontsize=9, zorder=3)
t.axis("off"); t.set_ylim(-2, 3); t.set_title("a tree of 17 nodes")
for u, v in edges:
    d = abs(u-v); l.add_patch(Arc(((u+v)/2, 0), d, d, theta1=0, theta2=180, color=B if u in core and v in core else O, lw=1.1))
for x in range(n):
    l.scatter(x, 0, s=230, color=B if x in core else O, zorder=2); l.text(x, 0, x, color="white", ha="center", va="center", fontsize=8, zorder=3)
l.set_xlim(-.8, 16.8); l.set_ylim(-1, 8.8); l.set_aspect("equal"); l.axis("off"); l.set_title("its linear diagram: every length 1..16 once")
plt.tight_layout(); plt.savefig("figures/one_plan.png", dpi=130)
print("checked", sol)
