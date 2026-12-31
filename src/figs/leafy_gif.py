# figures/explain/10_leafy.gif (EXPLAINER.md section 10): the 40-node tree of figures/middle.png, the same numbers and
# colours, filled in the order of the plan: the longest lengths first, layer after layer, then the orange leaves.
# The tree comes from the search in src/figs/middle.py; the labelling is checked again here from the definition.
# A small drawing of the order, not the construction of notes/proofs/leafy_B_31dec.md, which is for enormous trees.
import io, os
here = os.path.dirname(os.path.abspath(__file__))
os.environ.setdefault("MPLBACKEND", "Agg")
M = {}
exec(open(here + "/middle.py").read().split("fig,(u,w)")[0], M)   # only the search and the colours, no drawing
import matplotlib.pyplot as plt
from matplotlib.patches import Arc
from PIL import Image
G, N, pos, ec, nc, BLUE, GREEN, ORANGE = M["G"], M["N"], M["nx"].kamada_kawai_layout(M["G"]), M["ec"], M["nc"], M["c0"], M["c1"], M["c2"]
E = list(G.edges()); n = N + 1

# graceful, from the definition: a tree, the numbers 0..n-1 once each (the nodes are named by their numbers),
# the edge lengths 1..n-1 once each
reach = {0}
for _ in range(n): reach |= {b for a in reach for b in G[a]}
assert len(E) == n-1 and reach == set(range(n)) and sorted(G) == list(range(n))
assert sorted(abs(a-b) for a, b in E) == list(range(1, n))

INK, GLOW, FAINT = "#222222", "#ffd84d", "#c4c4c4"
xs, ys = [p[0] for p in pos.values()], [p[1] for p in pos.values()]

def frame(head, sub, shown, new=()):
    fig = plt.figure(figsize=(7.6, 8.0), dpi=100)
    fig.text(.5, .967, head, ha="center", fontsize=14.5, color=INK); fig.text(.5, .934, sub, ha="center", fontsize=10.5, color="#444")
    have = {x for e in shown for x in e}; fresh = {x for e in new for x in e}
    old_nodes = {x for e in shown if e not in new for x in e}
    t = fig.add_axes([.01, .52, .98, .40]); t.axis("off")
    t.set_xlim(min(xs)-.07, max(xs)+.07); t.set_ylim(min(ys)-.07, max(ys)+.07)
    b = fig.add_axes([.01, .155, .98, .355]); b.axis("off"); b.set_xlim(-.8, N+.8); b.set_ylim(-2.6, N*.46+.8)
    for a, c in E:
        done = (a, c) in shown; col = ec(a, c) if done else FAINT
        if (a, c) in new: t.plot(*zip(pos[a], pos[c]), color=GLOW, lw=7, zorder=1)
        t.plot(*zip(pos[a], pos[c]), color=col, lw=(2.8 if col == ORANGE else 2) if done else 1.1, zorder=1)
        if done:
            l = abs(a-c); arc = lambda **k: b.add_patch(Arc(((a+c)/2, 0), l, l*.9, theta1=0, theta2=180, **k))
            if (a, c) in new: arc(color=GLOW, lw=5.5, zorder=1)
            arc(color=col, lw=2.4 if col == ORANGE else 1.7 if (a, c) in new else 1.2, zorder=3 if col == ORANGE else 2)
    for x in range(n):
        on = x in have; col = nc[x] if on else "white"
        if x in fresh - old_nodes: t.scatter(*pos[x], s=300, color=GLOW, zorder=2)
        t.scatter(*pos[x], s=190, color=col, edgecolors=col if on else "#999", zorder=3)
        if on: t.text(*pos[x], str(x), ha="center", va="center", color="white", fontsize=7.5, zorder=4)
        b.scatter(x, 0, s=30, color=col, edgecolors=col if on else "#999", zorder=4)
        b.text(x, -1.7, str(x), ha="center", fontsize=6.3, color="#444")
    s = fig.add_axes([.01, .048, .98, .095]); s.axis("off"); s.set_xlim(.2, 20.8); s.set_ylim(-.6, 2.4)
    s.text(10.5, 1.85, f"the lengths 1 to {N}: coloured = used, white = still free", ha="center", fontsize=9.5, color="#555")
    use = {abs(a-c): (a, c) for a, c in shown}
    for k in range(1, n):
        col, row = (k-1) % 20 + 1, 1 - (k-1)//20
        e = use.get(k); fc = ec(*e) if e else "white"
        s.scatter(col, row, s=215, marker="s", color=fc, edgecolors=GLOW if e in new and e else (fc if e else "#999"), linewidths=2 if e in new and e else 1)
        s.text(col, row, str(k), ha="center", va="center", fontsize=7, color="white" if e else "#777")
    fig.text(.5, .016, "The numbers were found by computer search; the plan itself is for enormous trees.", ha="center", fontsize=10, color=INK)
    buf = io.BytesIO(); fig.savefig(buf, format="png"); plt.close(fig); buf.seek(0)
    return Image.open(buf).convert("RGB")

F = []
def add(ms, head, sub, shown, new=()): F.append((frame(head, sub, set(shown), set(new)), ms))
add(2200, "A tree of 40 nodes", "To do: the numbers 0 to 39, so that the edge lengths are 1 to 39, each once.", [])
done = []
for hi, lo, sub in ((39, 36, "First layer: lengths 39 down to 36."), (35, 32, "Next layer: lengths 35 down to 32."),
                    (31, 28, "Next layer: lengths 31 down to 28.")):
    new = [e for e in E if lo <= abs(e[0]-e[1]) <= hi]; assert all(ec(*e) == BLUE for e in new) and len(new) == hi-lo+1
    done += new; add(1900, "1. The longest lengths first (blue)", sub, done, new)
rest = sorted((e for e in E if ec(*e) == GREEN), key=lambda e: -abs(e[0]-e[1]))
for lo, hi, sub in ((19, 27, "The last layer is by far the biggest: 27 downwards..."), (1, 18, "...all the way to the short ones.")):
    new = [e for e in rest if lo <= abs(e[0]-e[1]) <= hi]
    done += new; add(2200, "2. Then almost everything else (green)", sub, done, new)
leaves = [e for e in E if ec(*e) == ORANGE]
assert len(leaves) == 5 and all(min(G.degree(a), G.degree(b)) == 1 for a, b in leaves) and len(done) + 5 == N
add(2800, "Five leaves have been kept back", "Five numbers and five lengths are left over, and they have to fit exactly.", done)
done += leaves
add(3000, "3. The leaves take them all (orange)", "A leaf hangs on only one node, so it is easy to keep for the end.", done, leaves)
add(3600, "Graceful: every length from 1 to 39, exactly once", "Proved: every large tree with a share of leaves and no busy node has such numbers.", done)
out = here + "/../../figures/explain/10_leafy.gif"
sheet = Image.new("RGB", (760, 1600)); sheet.paste(F[-1][0], (0, 0)); sheet.paste(F[-2][0], (0, 800))
pal = sheet.quantize(colors=128, method=Image.MEDIANCUT)
Q = [f.quantize(palette=pal, dither=Image.Dither.NONE) for f, _ in F]
Q[0].save(out, save_all=True, append_images=Q[1:], duration=[d for _, d in F], loop=0, optimize=True)
if "FRAMES" in os.environ:
    for i, q in enumerate(Q): q.convert("RGB").save(f"{os.environ['FRAMES']}/{i}.png")
print("frames", len(F), "bytes", os.path.getsize(out), "leaves", sum(1 for x in G if G.degree(x) == 1), "max degree", max(d for _, d in G.degree()))
