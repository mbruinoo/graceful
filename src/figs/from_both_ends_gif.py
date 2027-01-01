"""figures/explain/10_from_both_ends.gif: the 54-edge tree of figures/long_stretches_number.png, one edge at a time.
Blue in from the two ends (lengths 54 down to 24), orange from the middle (1 up to 18), the five grey joins last.
The tree and its numbers are read from long_stretches_number.py (the part before it draws), which checks them;
they are checked again here."""
import io, os
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
from matplotlib.patches import Arc
from PIL import Image
here = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(here, "long_stretches_number.py")).read().split("fig,ax=plt")[0]
d = {"__file__": os.path.join(here, "long_stretches_number.py")}; exec(src, d)
N, hub, E, legs, col, Bl, Or, Gy = (d[k] for k in ("N", "hub", "E", "legs", "col", "Bl", "Or", "Gy"))

# check: 55 nodes, 54 edges, connected (so a tree), lengths 1..54 once each, three legs at one node
adj = {v: [] for v in range(N+1)}
for a, b, _ in E: adj[a].append(b); adj[b].append(a)
seen, todo = {0}, [0]
while todo:
    for w in adj[todo.pop()]:
        if w not in seen: seen.add(w); todo.append(w)
assert len(E) == N == 54 and len(seen) == N+1 and sorted(abs(a-b) for a, b, _ in E) == list(range(1, N+1))
assert sorted(len(v) for v in adj.values()) == [1]*3 + [2]*51 + [3]

order = (sorted((e for e in E if e[2] == Bl), key=lambda e: -abs(e[0]-e[1]))
         + sorted((e for e in E if e[2] == Or), key=lambda e: abs(e[0]-e[1]))
         + sorted((e for e in E if e[2] == Gy), key=lambda e: abs(e[0]-e[1])))
pos = {hub: (0, 0)}
for r, p in enumerate(legs):
    for i, x in enumerate(p[1:], 1): pos[x] = (i+.3, (1-r)*1.0)

def frame(k):
    fig, (A, B) = plt.subplots(2, 1, figsize=(11, 8), dpi=100, gridspec_kw={"height_ratios": [1, 2.1]})
    done = order[:k]; used = {x for a, b, _ in done for x in (a, b)}
    for a, b, c in E:
        on = (a, b, c) in done
        A.plot(*zip(pos[a], pos[b]), color=c if on else "#dddddd", lw=2.4, ls=(0, (2, 1)) if on and c == Gy else "-", zorder=1)
    for x, (u, v) in pos.items():
        on = x in used
        A.plot(u, v, "o", ms=15, mfc=col[x] if on else "white", mec=col[x] if on else "#bbbbbb", zorder=3)
        if on: A.text(u, v, str(x), color="w", ha="center", va="center", fontsize=8, zorder=4)
    A.set_xlim(-.6, 22.4); A.set_ylim(-1.35, 1.35); A.axis("off")
    for i, (a, b, c) in enumerate(done):
        a, b = sorted((a, b)); new = i == k-1
        B.add_patch(Arc(((a+b)/2, 0), b-a, (b-a)*.72, theta1=0, theta2=180, color=c, lw=3.6 if new else 1.4, ls=(0, (2, 1)) if c == Gy else "-"))
    for x in range(N+1):
        on = x in used
        B.plot(x, 0, "o", ms=11, mfc=col[x] if on else "white", mec=col[x] if on else "#bbbbbb", zorder=3)
        B.text(x, 0, str(x), color="w" if on else "#999999", ha="center", va="center", fontsize=6, zorder=4)
    B.set_xlim(-.8, N+.8); B.set_ylim(-1, 20.5); B.axis("off")
    if k == 0: head, c = "A tree with three legs and 54 edges. Wanted: every length 1 to 54 once", "black"
    elif k == N: head, c = "Done: every number 0 to 54 once, every length 1 to 54 once", "black"
    else:
        a, b, c = order[k-1]; l = abs(a-b)
        what = {Bl: "Blue, from the two ends of the line: longest lengths first", Or: "Orange, from the middle: shortest lengths first", Gy: "Last, five joins take the lengths in between"}[c]
        head = "%s.   Length %d" % (what, l)
    fig.suptitle(head, fontsize=14, color=c, y=.975)
    fig.subplots_adjust(left=.01, right=.99, top=.93, bottom=.02, hspace=.02)
    buf = io.BytesIO(); fig.savefig(buf, format="png"); plt.close(fig)
    return Image.open(buf).convert("RGB")

frames = [frame(k) for k in range(N+1)]
pal = frames[-1].quantize(colors=64, method=Image.Quantize.MEDIANCUT)
frames = [f.quantize(palette=pal, dither=Image.Dither.NONE) for f in frames]
nb = sum(e[2] == Bl for e in E); no = sum(e[2] == Or for e in E)
dur = [1800] + [300]*N
dur[nb] = dur[nb+no] = 1500; dur[-1] = 5000
out = os.path.join(here, "../../figures/explain/10_from_both_ends.gif")
frames[0].save(out, save_all=True, append_images=frames[1:], duration=dur, loop=0, optimize=True)
print("ok", nb, no, N-nb-no, os.path.getsize(out))
