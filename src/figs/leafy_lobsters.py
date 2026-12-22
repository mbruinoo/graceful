"""Pictures for src/lobster/WRITEUP.md: handing leaves over (one ring), and rings inside each other (a whole lobster). Every line is checked from the definition before it is drawn."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__)); sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "lobster"))
from gloss_lib import plt, Arc, INK, ROOT, BLUE, GREEN, AMBER, GREY
import pair, walk
OUT = os.path.join(os.path.dirname(__file__), "..", "..", "figures")
COL = {"x": ROOT, "y": BLUE, "k": "white", "l": "#bfdbfe"}
def line(ax, s, title, na=None, hot={}, colour=None):
    """s: list of (name, parent) left to right"""
    pos = {c: i for i, (c, _) in enumerate(s) if c[0] in "xy"}; n = len(s)
    E = [(pos[p], i) for i, (c, p) in enumerate(s) if p]
    assert sorted(abs(a - b) for a, b in E) == list(range(1, n)), "not graceful"
    for a, b in E:
        d = abs(a - b); c = hot.get(b, GREY if colour is None else colour(b)); w = 2.4 if b in hot else 1.2
        ax.add_patch(Arc(((a + b) / 2, 0), d, d * .9, theta1=0, theta2=180, color=c, lw=w))
        if n < 16: ax.text((a + b) / 2, d * .45 + .06, str(d), ha="center", va="bottom", fontsize=8, color=c if b in hot else INK)
    for i, (c, _) in enumerate(s):
        ax.scatter([i], [0], s=95 if n < 16 else 34, color=COL[c[0]], edgecolor=INK, zorder=3, lw=.9)
        ax.text(i, -.45, str(i), ha="center", va="top", fontsize=8 if n < 16 else 6, color=GREY)
        if c[0] in "xy" and n < 16: ax.text(i, -.95, "x" + c[1] if c[0] == "x" else "arm of x" + c[1], ha="center", va="top", fontsize=8, color=COL[c[0]])
    if na is not None: ax.axvspan(na - .72, na - .28, color="#fde68a", alpha=.8, lw=0, zorder=0)
    ax.set_xlim(-.8, n - .2); ax.set_ylim(-1.7, n * .47); ax.set_aspect("equal"); ax.axis("off"); ax.set_title(title, fontsize=10.5, loc="left", color=INK)
# ---- 1. one ring: arms of 1 and 2 leaves
_, f, h, c, own, K = walk.table((1,), (2,), ())
near, far = walk.ring([(K[0], (1,)), (K[1], (2,))]); s1 = near + far; na = len(near)
back = {"l1.0": ("k2", "x2"), "l2.0": ("k1", "x1")}
s0 = [back.get(c, (c, p)) for c, p in s1]
hot = {i: (GREEN if c == "l1.0" else AMBER) for i, (c, _) in enumerate(s1) if c[0] == "l"}
fig, ax = plt.subplots(1, 2, figsize=(12.5, 5))
line(ax[0], s0, "Start: every leaf hangs at x1 or x2.\nAll arcs pass over the yellow gap.", na, hot)
line(ax[1], s1, f"Hand three leaves to the arms.\nGreen: up by {f[0]} (once). Amber: down by {h[0]} (twice). Same set of lengths.", na, hot)
fig.tight_layout(); fig.savefig(os.path.join(OUT, "lobster_hand_over.png"), dpi=170, bbox_inches="tight"); plt.close(fig)
# ---- 2. a whole lobster: rings inside each other
from leafy import build
from checkpair import check
sp = [(1, (1,)), (2, (2,)), (3, ()), (2, (1,)), (1, (1, 1))]
E = build(sp); n = check(sp, E)
grp = [0, 0, 1, 2, 2]; pal = [GREEN, AMBER, BLUE]; own = {}; 
nb = {i: [] for i in range(n)}
for a, b in E: nb[a].append(b); nb[b].append(a)
# E lists ring by ring, and inside a ring first its own arcs, then the arc that joins it to the ring before
sizes = [sum(1 + k + sum(1 + a for a in A) for (k, A), g in zip(sp, grp) if g == q) for q in range(3)]
Ec = []; j = 0
for q, z in enumerate(sizes):
    m = z - 1 + (q > 0); Ec += [(e, INK if (q > 0 and i == m - 1) else pal[q], 2.2 if (q > 0 and i == m - 1) else 1.2) for i, e in enumerate(E[j:j + m])]; j += m
fig, (a0, a1) = plt.subplots(2, 1, figsize=(11, 8.4), gridspec_kw={"height_ratios": [1, 2.1]})
xx = 0
for (k, A), q in zip(sp, grp):
    if xx: a0.plot([xx - 3, xx], [0, 0], color=INK if grp[int(xx / 3)] != grp[int(xx / 3) - 1] else pal[q], lw=2)
    a0.scatter([xx], [0], s=110, color=ROOT, edgecolor=INK, zorder=3)
    for i in range(k): u = xx + (i - (k - 1) / 2) * .4; a0.plot([xx, u], [0, .8], color=pal[q], lw=1.2); a0.scatter([u], [.8], s=40, color="white", edgecolor=INK, zorder=3)
    for i, a in enumerate(A):
        u = xx + (i - (len(A) - 1) / 2) * .9; a0.plot([xx, u], [0, -.8], color=pal[q], lw=1.2); a0.scatter([u], [-.8], s=70, color=BLUE, edgecolor=INK, zorder=3)
        for t in range(a): w = u + (t - (a - 1) / 2) * .4; a0.plot([u, w], [-.8, -1.5], color=pal[q], lw=1.2); a0.scatter([w], [-1.5], s=40, color="#bfdbfe", edgecolor=INK, zorder=3)
    xx += 3
a0.set_aspect("equal"); a0.axis("off"); a0.set_title(f"A lobster with {n} nodes, its spine cut into three groups", fontsize=11, loc="left")
for (a, b), c, w in Ec: d = abs(a - b); a1.add_patch(Arc(((a + b) / 2, 0), d, d * .62, theta1=0, theta2=180, color=c, lw=w))
sx = {i for i in range(n) if len(nb[i]) > 1}
for i in range(n): a1.scatter([i], [0], s=40, color="white" if i not in sx else INK, edgecolor=INK, zorder=3); a1.text(i, -.6, str(i), ha="center", va="top", fontsize=8, color=GREY)
a1.set_xlim(-1, n); a1.set_ylim(-2, n * .33); a1.set_aspect("equal"); a1.axis("off")
a1.set_title(f"Each group is a ring, drawn inside the gap of the one before. Black arcs join the rings. Lengths 1 to {n - 1}, once each.", fontsize=11, loc="left")
fig.tight_layout(); fig.savefig(os.path.join(OUT, "lobster_rings.png"), dpi=170, bbox_inches="tight")
print("ok", s0, s1, n)
