# figures/explain/10_almost_every.gif: one tree of 35 nodes, numbered gracefully in three acts (EXPLAINER.md section 10):
# small stars take the longest lengths; the other nodes follow; the last leaves, with a prepared pair that takes in one
# more leaf or not. A small drawing of the idea, not the proof's construction (notes/proofs/almost_all_B_31dec.md is for
# enormous trees). The numbers and the order are found by computer search; the labelling is checked from the definition.
import os, io, random
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Arc
from PIL import Image
here = os.path.dirname(os.path.abspath(__file__))
RED, BLUE, GREEN, PURPLE, ORANGE = "#c53030", "#2b6cb0", "#2f855a", "#7b3fb0", "#c05600"
INK, GREY, GLOW, FAINT = "#222222", "#c4c4c4", "#ffd84d", "#b4b4b4"

# the tree: a path of 9 nodes, three stars of 3 leaves below it, small branches, and 3 leaves kept for the end
pos, E, kind = {}, [], {}
def node(name, p, k, at=None):
    pos[name] = p; kind[name] = k
    if at is not None: E.append((at, name))
X = {"q0": 0, "q1": 1, "q2": 2, "c0": 3.2, "c1": 4.8, "q3": 6, "q4": 7, "q5": 8}
prev = None
for name, x0 in X.items(): node(name, (x0, 0.), "star" if name[0] == "c" else "mid", prev); prev = name
node("c2", (7, -1.05), "star", "q4")
for s, x0, y0 in ((0, 3.2, 0), (1, 4.8, 0), (2, 7, -.45)):
    for j, dx in enumerate((-.52, 0, .52)):
        node(f"s{s}{j}", (x0+dx, y0 - (2.05 if j == 1 else 1.6)), "star", f"c{s}")
for name, p, at in (("i0", (1, 1.), "q1"), ("i1", (2.45, 1.), "q2"), ("i2", (5.65, 1.), "q3"), ("i3", (7, 1.), "q4"),
                    ("i4", (7, 2.), "i3"), ("i5", (8, 1.), "q5")): node(name, p, "mid", at)
for name, p, at in (("l0", (-.45, 1.), "q0"), ("l1", (0, -1.05), "q0"), ("l2", (.6, 2.), "i0"), ("l3", (1.4, 2.), "i0"),
                    ("l4", (2.45, 2.), "i1"), ("l5", (5.65, 2.), "i2"), ("l6", (8, 2.), "i5"), ("l7", (8.55, -.95), "q5")):
    node(name, p, "last", at)
# the pair: leaves B (on q1) and C (on q3). The one more leaf: D (on q2).
node("B", (1, -1.05), "pair", "q1"); node("C", (6, -1.05), "pair", "q3"); node("D", (2, -1.05), "extra", "q2")
V = list(pos); n = len(V); N = n-1; assert n == 35 and len(E) == N

# act 1: the stars' centres take 0, 34, 1; the edge 0-34 and the stars' leaves take the ten longest lengths
fixed = {}
for s, c, lens in ((0, 0, (33, 32, 31)), (1, 34, (30, 29, 28)), (2, 1, (27, 26, 25))):
    fixed[f"c{s}"] = c
    for j, l in enumerate(lens): fixed[f"s{s}{j}"] = c+l if c+l <= N else c-l
assert len(set(fixed.values())) == 12

def search(rng):
    """numbers for the other 23 nodes: first the switch (formulae of switches_B section 1), then swaps until graceful"""
    while True:
        a, y, z, t = rng.randrange(n), rng.randrange(n), rng.randrange(4, 24), rng.choice((-1, 1))*rng.randrange(2, 24)
        if (a+y+z) % 2: continue
        a1, y2 = (a+y-z)//2, (a+y+z)//2; y1, a2 = a1-t, y-t
        six = [a, a1, a2, y, y1, y2]
        ls = [abs(a-y1), abs(a2-y), z]
        if len(set(six)) == 6 and all(0 <= v <= N and v not in fixed.values() for v in six) and len(set(ls)) == 3 \
           and max(ls) <= 24 and abs(a-y) <= 24 and abs(a-y) != z: break
    x = dict(fixed); x.update(q2=a, D=y1, q3=a2, C=y, q1=a1, B=y2)
    free = [v for v in V if v not in x]
    nums = [k for k in range(n) if k not in x.values()]; rng.shuffle(nums)
    x.update(zip(free, nums))
    inc = {v: [i for i, e in enumerate(E) if v in e] for v in V}
    ln = [abs(x[u]-x[v]) for u, v in E]; cnt = [0]*n
    for l in ln: cnt[l] += 1
    miss = sum(1 for l in range(1, n) if not cnt[l])
    tabu = {}
    for it in range(6000):
        if not miss: return x, (a, y, z, t, a1, a2, y1, y2)
        best = None
        for i, u in enumerate(free):
            for v in free[i+1:]:
                es = set(inc[u]) | set(inc[v]); old = [ln[k] for k in es]
                x[u], x[v] = x[v], x[u]
                new = [abs(x[E[k][0]]-x[E[k][1]]) for k in es]
                x[u], x[v] = x[v], x[u]
                for l in old: cnt[l] -= 1
                for l in new: cnt[l] += 1
                m = sum(1 for l in range(1, n) if not cnt[l])
                for l in new: cnt[l] -= 1
                for l in old: cnt[l] += 1
                key = (m, rng.random())
                if (tabu.get((u, v), 0) <= it or m == 0) and (best is None or key < best[0]): best = (key, u, v, es)
        (miss, _), u, v, es = best
        x[u], x[v] = x[v], x[u]; tabu[(u, v)] = it + rng.randrange(5, 25)
        for k in es:
            cnt[ln[k]] -= 1; ln[k] = abs(x[E[k][0]]-x[E[k][1]]); cnt[ln[k]] += 1
        if it > 1500 and miss > 2: return None

def clump(free, hi):
    """large when the free values sit together instead of being spread along 0 or 1 .. hi"""
    s = [-1 if hi == N else 0] + sorted(free) + [hi+1]
    return sum((b-a)**2 for a, b in zip(s, s[1:]))
def left_after_middle(sol):
    """the free numbers and lengths once all nodes of acts 1 and 2 are numbered"""
    have = [v for v in V if kind[v] in ("star", "mid")]; lab = sol[0]
    ul = {abs(lab[u]-lab[v]) for u, v in E if u in have and v in have}
    return clump(set(range(n)) - {lab[v] for v in have}, N) + clump(set(range(1, n)) - ul, N)
# of 60 labellings found, keep the one whose leftovers before the last leaves are most evenly spread
rng = random.Random(5); sols = []
while len(sols) < 60:
    sol = search(rng)
    if sol: sols.append(sol)
found = min(sols, key=left_after_middle)
x, (a, y, z, t, a1, a2, y1, y2) = found

def check(x, edges, nodes):
    """graceful, from the definition: a tree, numbers 0..n-1 once each, the edge lengths 1..n-1 once each"""
    reach = {nodes[0]}
    for _ in nodes:
        for u, v in edges:
            if u in reach or v in reach: reach |= {u, v}
    assert len(edges) == len(nodes)-1 and reach == set(nodes)
    assert sorted(x[v] for v in nodes) == list(range(len(nodes)))
    assert sorted(abs(x[u]-x[v]) for u, v in edges) == list(range(1, len(nodes)))
check(x, E, V)
# the other way: the pair keeps its own two numbers and the one more leaf gets what is left
other = dict(x, B=y1, C=y2, D=y)
lengths = lambda lab: [abs(lab[u]-lab[v]) for u, v in E]
assert sorted(other.values()) == list(range(n))
twice = abs(a-y); assert lengths(other).count(twice) == 2 and z not in lengths(other)
assert sorted(set(lengths(other))) == [l for l in range(1, n) if l != z]

# act 2: order in which the other nodes appear, chosen so that the free numbers and lengths stay spread out
def spread(have):
    used = {x[v] for v in have}; ul = {abs(x[u]-x[v]) for u, v in E if u in have and v in have}
    return clump([k for k in range(n) if k not in used], N) + clump([l for l in range(1, n) if l not in ul], N)
have = set(fixed); mid = [v for v in V if kind[v] == "mid"]; order = []
while mid:
    v = min(mid, key=lambda v: spread(have | {v})); order.append(v); mid.remove(v); have.add(v)

COL = {"star": RED, "mid": BLUE, "last": GREEN, "pair": PURPLE, "extra": ORANGE}
RANK = {"star": 0, "mid": 1, "last": 2, "pair": 3, "extra": 3}
def later(e): return max(e, key=lambda v: RANK[kind[v]])

def frame(head, sub, have, lab=x, new=(), foot="", twice=None, missing=None, glow=()):
    fig = plt.figure(figsize=(7.6, 7.2), dpi=100)
    fig.text(.5, .962, head, ha="center", fontsize=14.5, color=INK); fig.text(.5, .926, sub, ha="center", fontsize=10, color="#555")
    ax = fig.add_axes([.01, .545, .98, .365]); ax.axis("off"); ax.set_xlim(-.85, 8.95); ax.set_ylim(-2.85, 2.35)
    for u, v in E:
        done = u in have and v in have
        ax.plot(*zip(pos[u], pos[v]), color=COL[kind[later((u, v))]] if done else FAINT, lw=2.4 if done else 1.3, zorder=1)
    for v in V:
        c = COL[kind[v]]
        if v in new or v in glow: ax.scatter(*pos[v], s=470, color=GLOW, zorder=1)
        ax.scatter(*pos[v], s=260, color=c if v in have else "white", edgecolors=c if v in have or kind[v] != "mid" else "#888", linewidths=1.8, zorder=2)
        if v in have: ax.text(*pos[v], str(lab[v]), ha="center", va="center", fontsize=8.5, color="white", weight="bold", zorder=3)
    b = fig.add_axes([.01, .185, .98, .355]); b.axis("off"); b.set_xlim(-.8, n-.2); b.set_ylim(-1.2, 14)
    at = {lab[v]: v for v in have}
    for i in range(n):
        v = at.get(i)
        if v is not None and (v in new or v in glow): b.scatter(i, 0, s=300, color=GLOW, zorder=1)
        b.scatter(i, 0, s=165, color="white" if v is None else COL[kind[v]], edgecolors="#999" if v is None else COL[kind[v]], zorder=2)
        b.text(i, 0, str(i), ha="center", va="center", fontsize=7, color="#777" if v is None else "white", zorder=3)
    shown = [e for e in E if e[0] in have and e[1] in have]
    for u, v in shown:
        L = abs(lab[u]-lab[v]); fresh = u in new or v in new; bad = L == twice
        b.add_patch(Arc(((lab[u]+lab[v])/2, .6), L, L*.76, theta1=0, theta2=180,
                        color="#e00000" if bad else COL[kind[later((u, v))]], lw=3.4 if bad else 2.6 if fresh else 1.1,
                        ls=(0, (3, 1.5)) if bad else "-"))
    c = fig.add_axes([.01, .05, .98, .12]); c.axis("off"); c.set_xlim(.1-1.5, N+.8); c.set_ylim(-1.0, 1.9)
    c.text(N/2, 1.55, "the lengths 1 to 34: coloured = used, white = still free", ha="center", va="center", fontsize=9.5, color="#555")
    use = {}
    for e in shown: use.setdefault(abs(lab[e[0]]-lab[e[1]]), []).append(e)
    for k in range(1, n):
        es = use.get(k)
        fc = "white" if not es else COL[kind[later(es[-1])]]
        ec = "#999" if not es else fc
        if es and any(e[0] in new or e[1] in new for e in es): ec = GLOW
        if k == twice: fc = ec = "#e00000"
        c.scatter(k, .45, s=250, marker="s", color=fc, edgecolors=ec, linewidths=1.6 if ec == GLOW else 1)
        c.text(k, .45, str(k), ha="center", va="center", fontsize=7, color="#777" if not es else "white", weight="bold" if es else "normal")
        if k == twice: c.text(k-.5 if k > missing else k+.5, -.5, f"{k}: used twice", ha="left" if k > missing else "right", va="center", fontsize=9.5, color="#e00000", weight="bold")
        if k == missing:
            c.scatter(k, .45, s=420, marker="s", facecolors="none", edgecolors="#e00000", linewidths=2.2)
            c.text(k+.5 if k < twice else k-.5, -.5, f"{k}: not used", ha="right" if k < twice else "left", va="center", fontsize=9.5, color="#e00000", weight="bold")
    if foot: fig.text(.5, .016, foot, ha="center", fontsize=10, color=INK)
    buf = io.BytesIO(); fig.savefig(buf, format="png"); plt.close(fig); buf.seek(0)
    return Image.open(buf).convert("RGB")

F = []
def add(ms, *args, **kw): F.append((frame(*args, **kw), ms))
searched = "The numbers and the order were found by computer search (the general plan is for enormous trees)."
have = set()
add(1900, "A tree of 35 nodes", "Goal: number the nodes 0 to 34 so that the edge lengths are 1 to 34, each once.", have, foot=searched)
for s in range(3):
    group = [f"c{s}"] + [f"s{s}{j}" for j in range(3)]; have |= set(group)
    add(1000 if s < 2 else 1500, "1. Small stars take the longest lengths (red)",
        ["The first star takes 33, 32, 31.", "The second takes 30, 29, 28. The edge joining the two takes 34.", "The third takes 27, 26, 25. The ten longest are all done."][s],
        have, new=group, foot=searched)
for i in range(0, len(order), 2):
    group = order[i:i+2]; have |= set(group)
    last = i+2 >= len(order)
    add(1400 if last else 600, "2. Most other nodes take numbers (blue)",
        "What is still free (white) thins out all along both rows, not just at one end.", have, new=group, foot=searched)
leaves = [v for v in V if kind[v] == "last"]
for i in range(0, 8, 2):
    group = leaves[i:i+2]; have |= set(group)
    add(1200 if i == 6 else 550, "3. The last leaves (green)",
        "A leaf hangs on only one node, so leaves are easy to keep for the end.", have, new=group, foot=searched)
pair = ["B", "C", "D"]
add(2200, "Three leaves left, three numbers, three lengths",
    "Two form a prepared pair (purple). Can the pair take in one more leaf (orange), or not?", have, glow=pair, foot=searched)
add(3400, "Way one: the pair does not take it in",
    f"The orange leaf gets the last number. Length {twice} is used twice, {z} never.", have | set(pair), lab=other, new=pair,
    twice=twice, missing=z, foot="Something is left over: not graceful.")
add(3200, "Way two: the pair takes it in", "The purple leaves change numbers to make room. Same three numbers.",
    have | set(pair), new=pair, foot="Nothing is left over.")
add(2600, "Graceful: every length from 1 to 34, exactly once", "Proved: almost every tree has such a numbering, by a plan like this.",
    have | set(pair), foot=searched)
total = sum(d for _, d in F)/1000; assert total <= 25, total
out = here + "/../../figures/explain/10_almost_every.gif"
sheet = Image.new("RGB", (760, 1440)); sheet.paste(F[-1][0], (0, 0)); sheet.paste(F[-3][0], (0, 720))
pal = sheet.quantize(colors=128, method=Image.MEDIANCUT)
Q = [f.quantize(palette=pal, dither=Image.Dither.NONE) for f, _ in F]
Q[0].save(out, save_all=True, append_images=Q[1:], duration=[d for _, d in F], loop=0, optimize=True)
if "FRAMES" in os.environ:
    for i, (f, _) in enumerate(F): Q[i].convert("RGB").save(f"{os.environ['FRAMES']}/{i}.png")
print("frames", len(F), "seconds", total, "bytes", os.path.getsize(out), "switch a y z t", a, y, z, t, "twice", twice)
