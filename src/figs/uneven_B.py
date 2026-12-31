"""Figure for notes/proofs/uneven_B_31dec.md: the kids of a group of hubs in one line, cut once. The cut is computed, not drawn by eye."""
import itertools, matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
hubs = [[4, 7, 5], [6, 4], [7, 5, 6, 4]]; col = ["#3b6fb6", "#d9822b", "#3a9a5b"]; m = 4                 # class 3: 4 to 7 leaves
kids = [(w, h) for h, ks in enumerate(hubs) for w in ks]; F, X = 4, 23                                   # wanted before the group: 4 kids with 23 leaves
back = min(itertools.combinations(range(len(kids)), F), key=lambda s: (abs(sum(kids[i][0] for i in s)-X), -len({kids[i][1] for i in s})))
assert abs(sum(kids[i][0] for i in back)-X) <= m; line = [kids[i] for i in back]+[k for i, k in enumerate(kids) if i not in back]; tot = sum(w for w, _ in kids)
fig, ax = plt.subplots(figsize=(10, 4.3)); x0 = tot/2; u = 0; mid = []
for w, h in line:
    ax.add_patch(plt.Rectangle((u, 0), w-.15, 1, color=col[h])); ax.text(u+w/2, .5, str(w), color="w", ha="center", va="center", fontsize=12); mid.append((u+w/2, h)); u += w
for h in range(3): ax.plot(x0-5+5*h, 3.6, "s", ms=15, color=col[h])
for x, h in mid: ax.plot([x0-5+5*h, x], [3.45, 1.03], color=col[h], lw=1.2, alpha=.8)
cut = sum(kids[i][0] for i in back); ax.plot([cut-.07]*2, [-.35, 1.35], "k--", lw=2)
ax.text(x0, 4.15, "one group: three hubs, placed at the same moment and the same end", ha="center", fontsize=12)
ax.text(cut/2, -.75, f"back part: {F} kids, {cut} leaves\nplaced in the stretch before the group", ha="center", va="top", fontsize=11)
ax.text((cut+tot)/2, -.75, f"front part: {len(kids)-F} kids, {tot-cut} leaves\nplaced in the stretch after the group", ha="center", va="top", fontsize=11)
ax.text(x0, -2.35, "Each block is a kid; its number says how many leaves it has. Any hub may have kids on both sides of the cut.", ha="center", fontsize=10, color="#444")
ax.set_xlim(-1, tot+1); ax.set_ylim(-2.6, 4.6); ax.axis("off"); plt.savefig("figures/uneven_B.png", dpi=150, bbox_inches="tight", facecolor="w")
