# figures/explain/10_small_power.gif: a tree of 31 nodes with a long path and a busy node, cut three times,
# then numbered one whole group at a time from both ends. The cuts are chosen by hand and re-checked here; the order of
# the groups is found by random tries (not by the timetable of notes/proofs/small_power_B_31dec.md), and the picture says so.
import os, io, random
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Arc
from PIL import Image
here = os.path.dirname(os.path.abspath(__file__))
RED, BLUE, GREEN = "#c53030", "#2b6cb0", "#2f855a"; CUT = [RED, BLUE, GREEN]; INK, GREY, GLOW = "#222222", "#c4c4c4", "#ffd84d"

# the tree: a path of 21 nodes (0..20), a busy node 14 with five short branches, two small branches elsewhere
adj = [[] for _ in range(21)]; pos = {i: (i, 0.) for i in range(21)}; E = []
def join(a, b): adj[a].append(b); adj[b].append(a); E.append((a, b))
for i in range(20): join(i, i+1)
def hang(at, *places):
    for p in places:
        v = len(adj); adj.append([]); pos[v] = p; join(at, v); at = v
hang(2, (2, -1))
hang(14, (11.6, -1.25)); hang(14, (12.8, -1.55)); hang(14, (14, -1.3), (14, -2.4)); hang(14, (15.2, -1.55))
hang(14, (16.4, -1.25), (16.9, -2.25), (17.4, -3.2))
hang(9, (9, -1))
n = len(adj); assert n == 31 and len(E) == n-1

# the three cuts
level = {v: 2 for v in range(n)}
for v in (5, 14): level[v] = 0
def parts(nodes):
    nodes = set(nodes); out = []
    while nodes:
        P = [min(nodes)]; nodes.remove(P[0])
        for x in P:
            for w in adj[x]:
                if w in nodes: nodes.remove(w); P.append(w)
        out.append(sorted(P))
    return out
first = sorted(parts([v for v in range(n) if level[v] > 0]), key=lambda P: sum(pos[v][0] for v in P)/len(P))
for v in (2, 4, 6, 9, 13, 15, 18): level[v] = 1
for P in first:
    if len(P) <= 3 or 14 in {w for v in P for w in adj[v]}:
        for v in P:
            if any(level[w] == 0 for w in adj[v]) and not 0 <= v <= 20: level[v] = 1
# every part touches the cut above it by one or two edges, and the nodes it touches it with are cut next
for d, C in [(0, P) for P in first] + [(1, P) for Q in first for P in parts([v for v in Q if level[v] > 1])]:
    touch = [v for v in C for w in adj[v] if w not in C and level[w] <= d]
    assert 1 <= len(touch) <= 2 and all(level[v] == d+1 for v in touch), (d, C, touch)
# groups: nodes cut at the same time inside one part
groups = [[v for v in range(n) if level[v] == 0]]
for C in first:
    groups.append([v for v in C if level[v] == 1])
    groups += parts([v for v in C if level[v] == 2])
assert sorted(v for g in groups for v in g) == list(range(n))

# two colours so that every edge joins both
side = {0: 0}; todo = [0]
for v in todo:
    for w in adj[v]:
        if w not in side: side[w] = 1-side[v]; todo.append(w)

def number(order, flip):
    x = {}; lo, hi = 0, n-1
    for i in order:
        for v in groups[i]:
            if side[v] == flip[i]: x[v] = lo; lo += 1
            else: x[v] = hi; hi -= 1
    return x
def cost(x):
    L = sorted(abs(x[a]-x[b]) for a, b in E); d = [abs(l-k) for k, l in enumerate(L, 1)]
    return (max(d), sum(d))
rng = random.Random(1); best = None; m = len(groups)
for start in range(60):
    order = [0] + rng.sample(range(1, m), m-1); flip = [rng.randrange(2) for _ in range(m)]; c = cost(number(order, flip))
    for it in range(1500):
        o, f = order[:], flip[:]
        if rng.random() < .5: f[rng.randrange(m)] ^= 1
        else:
            i = rng.randrange(1, m); g = o.pop(i); o.insert(rng.randrange(1, m), g)
        d = cost(number(o, f))
        if d <= c: order, flip, c = o, f, d
    if best is None or c < best[0]: best = (c, order, flip)
(off, _), order, flip = best; x = number(order, flip)
assert sorted(x.values()) == list(range(n))
length = lambda e: abs(x[e[0]]-x[e[1]])
lens = sorted(map(length, E)); assert off == max(abs(l-k) for k, l in enumerate(lens, 1))
row = {e: k for k, e in enumerate(sorted(E, key=length), 1)}
deep = lambda e: max(level[e[0]], level[e[1]])

def frame(head, sub, cuts, glow=(), done=None, foot="", rest=False):
    """cuts = how many cuts are made; done = None before the numbering, else the number of groups placed"""
    fig = plt.figure(figsize=(7.6, 7.2), dpi=100)
    fig.text(.5, .962, head, ha="center", fontsize=14.5, color=INK); fig.text(.5, .926, sub, ha="center", fontsize=10, color="#555")
    a = fig.add_axes([.01, .555, .98, .345]); a.axis("off"); a.set_xlim(-.6, 20.6); a.set_ylim(-3.6, .5)
    have = set() if done is None else {v for i in order[:done] for v in groups[i]}
    new = set(groups[order[done-1]]) if done and not rest else set()
    col = lambda v: CUT[level[v]] if level[v] < cuts else INK
    for e in E:
        u, v = e; apart = level[u] != level[v] and min(level[u], level[v]) < cuts
        c = INK if cuts == 0 else (col(u) if col(u) == col(v) else "#999999")
        a.plot(*zip(pos[u], pos[v]), color=c, lw=1.2 if apart else 2.2, ls=(0, (3, 2)) if apart else "-", zorder=1)
        if u in glow and v in glow: a.plot(*zip(pos[u], pos[v]), color=GLOW, lw=12, solid_capstyle="round", zorder=0)
    for v in range(n):
        if v in glow: a.scatter(*pos[v], s=520, color=GLOW, zorder=0)
        if v in new: a.scatter(*pos[v], s=420, color=GLOW, zorder=1)
        full = v in have or (done is None and level[v] < cuts)
        a.scatter(*pos[v], s=230, color=col(v) if full else "white", edgecolors=col(v), linewidths=1.8, zorder=2)
        if v in have: a.text(*pos[v], str(x[v]), ha="center", va="center", fontsize=8.5, color="white", weight="bold", zorder=3)
    if True:
        b = fig.add_axes([.01, .185, .98, .36]); b.axis("off"); b.set_xlim(-.8, n-.2); b.set_ylim(-1.2, 12.4)
        for i in range(n):
            v = next((v for v in have if x[v] == i), None)
            if v is not None and v in new: b.scatter(i, 0, s=330, color=GLOW, zorder=1)
            b.scatter(i, 0, s=185, color="white" if v is None else col(v), edgecolors=GREY if v is None else col(v), zorder=2)
            b.text(i, 0, str(i), ha="center", va="center", fontsize=7, color="#999" if v is None else "white", zorder=3)
        shown = [e for e in E if e[0] in have and e[1] in have]
        for e in shown:
            u, v = e; L = length(e); fresh = u in new or v in new
            b.add_patch(Arc(((x[u]+x[v])/2, .55), L, L*.76, theta1=0, theta2=180, color=CUT[deep(e)], lw=2.6 if fresh else 1.1))
        c = fig.add_axes([.01, .045, .98, .125]); c.axis("off"); c.set_xlim(-4, n-1+.7); c.set_ylim(-.75, 2.15)
        c.text(-3.9, 1.55, "wanted", va="center", fontsize=9, color="#555")
        c.text(-3.9, .95, "1, 2, 3, …", va="center", fontsize=9, color="#555")
        c.text(-3.9, 0, "our lengths", va="center", fontsize=9, color=INK)
        at = {row[e]: e for e in shown}
        for k in range(1, n):
            c.text(k, .95, str(k), ha="center", va="center", fontsize=8, color="#888")
            if k in at:
                e = at[k]; fresh = e[0] in new or e[1] in new
                c.text(k, 0, str(length(e)), ha="center", va="center", fontsize=8.5, color="white", weight="bold",
                       bbox=dict(boxstyle="round,pad=0.16", fc=CUT[deep(e)], ec=GLOW if fresh else CUT[deep(e)], lw=1.6 if fresh else 1))
            else: c.text(k, 0, "·", ha="center", va="center", fontsize=10, color=GREY)
    if foot: fig.text(.5, .016, foot, ha="center", fontsize=10, color=INK)
    buf = io.BytesIO(); fig.savefig(buf, format="png"); plt.close(fig); buf.seek(0)
    return Image.open(buf).convert("RGB")

F = [(frame(f"A tree of {n} nodes: a long path and a busy node", "Goal: number the nodes 0 to 30. An edge's length is the difference of its two numbers.", 0), 1400),
     (frame("First cut: take out a few nodes (red)", "What is left falls into parts.", 1), 800)]
for i, P in enumerate(first):
    F.append((frame("First cut: take out a few nodes (red)", "Each part touches at most two red nodes.", 1, glow=set(P)), 280 if i else 450))
F += [(frame("Second cut, inside every part (blue)", "Again, each smaller part touches at most two blue nodes.", 2), 1600),
      (frame("Third cut (green)", "After three cuts nothing is left.", 3), 1500)]
tried = "The order of the groups was found by trying many (the general plan is for enormous trees)."
F.append((frame("Now number them, one whole group at a time", "A group: nodes cut at the same time in one part.", 3, done=0, foot=tried), 1100))
for i in range(1, m+1):
    what = ["red", "blue", "green"][level[groups[order[i-1]][0]]]
    F.append((frame(f"Group {i} of {m} ({what}) goes in all at once",
                    "Its nodes take the next free numbers at the two ends. Each finished edge gives its length.", 3, done=i, foot=tried), 600 if i < 4 else 300))
last = frame(f"Shortest to longest, every length is within {off} of 1, 2, 3, …, 30",
             f"The largest distance is {off}. Graceful would be 0.", 3, done=m, foot=tried, rest=True)
# final frame: nothing highlighted
F.append((last, 3500))
out = here + "/../../figures/explain/10_small_power.gif"
sheet = Image.new("RGB", (760, 1440)); sheet.paste(F[-1][0], (0, 0)); sheet.paste(F[4][0], (0, 720))
pal = sheet.quantize(colors=128, method=Image.MEDIANCUT)
Q = [f.quantize(palette=pal, dither=Image.Dither.NONE) for f, _ in F]
Q[0].save(out, save_all=True, append_images=Q[1:], duration=[d for _, d in F], loop=0, optimize=True)
F[-1][0].save(here + "/../../figures/explain/10_small_power_last.png")
if "FRAMES" in os.environ:
    for i, (f, _) in enumerate(F): f.save(f"{os.environ['FRAMES']}/{i}.png")
print("off", off, "groups", m, "frames", len(F), "seconds", sum(d for _, d in F)/1000, "bytes", os.path.getsize(out), lens)
