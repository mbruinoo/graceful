# figures/explain/10_every_tree.gif: the 21-node tree of every_tree_B.png numbered piece by piece, lengths listed next to 1..20.
# The numbering comes from, and is re-checked by, notes/proofs/check_every_B/fill.py.
import os, io, sys
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Arc
from PIL import Image
here = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, here + "/../../notes/proofs/check_every_B")
from fill import fill, cut, pieces
COL = ["#2a78d6", "#d9641e", "#12875a", "#8a4bbf", "#b8860b", "#c2255c"]; INK, GREY = "#222222", "#c4c4c4"
par = [-1, 0]
def add(at, shape):
    b = len(par); par.extend(at if p < 0 else b+p for p in shape)
P2, P3, STAR, BROOM = [-1, 0], [-1, 0, 1], [-1, 0, 0, 0], [-1, 0, 1, 1]
for at, sh in ((0, STAR), (0, P2), (0, BROOM), (1, P3), (1, BROOM), (1, P2)): add(at, sh)
h = 4; n = len(par); x, sig = fill(par, h); inS = cut(par, h); C = pieces(par, inS)
assert n == 21 and sig == 2 and sorted(x) == list(range(n))
E = [(par[v], v) for v in range(1, n)]; length = lambda e: abs(x[e[0]]-x[e[1]])
lens = sorted(map(length, E)); off = max(abs(l-k) for k, l in enumerate(lens, 1)); assert off == 2
# row of each edge in the finished sorted list
row = {e: k for k, e in enumerate(sorted(E, key=length), 1)}
# order in which the pieces took numbers: each takes the next free ones at the two ends of what is left
rest = [c[0]+c[1] for c in C]; seq = []; lo, hi = sig, n-1
while rest:
    for p in rest:
        s = {x[v] for v in p}; a = b = 0
        while lo+a in s: a += 1
        while hi-b >= lo+a and hi-b in s: b += 1
        if a+b == len(p): break
    else: raise AssertionError("no next piece")
    seq.append(p); rest.remove(p); lo += a; hi -= b
assert hi == lo-1
own = {v: i for i, p in enumerate(seq) for v in p}
# tree layout
kids = [[] for _ in par]
for v in range(1, n): kids[par[v]].append(v)
pos = {}; slot = [0]
def lay(v, d):
    ks = [w for w in kids[v] if not (v == 0 and w == 1)]
    for w in ks: lay(w, d+1)
    if ks: X = sum(pos[w][0] for w in ks)/len(ks)
    else: X = slot[0]; slot[0] += 1
    pos[v] = (X, -d)
lay(0, 0); slot[0] += .6; lay(1, 0)

def frame(stage, done, head, sub):
    """stage 0: the tree; 1: black nodes marked and pieces coloured; 2: numbering, with `done` pieces numbered"""
    fig = plt.figure(figsize=(10, 6.6), dpi=100)
    fig.text(.5, .955, head, ha="center", fontsize=17, color=INK); fig.text(.5, .912, sub, ha="center", fontsize=12, color="#555")
    a = fig.add_axes([.01, .52, .80, .36]); a.axis("off"); a.set_xlim(-.5, max(p[0] for p in pos.values())+.5); a.set_ylim(-3.4, .45)
    have = set() if stage < 2 else {0, 1} | {v for p in seq[:done] for v in p}
    new = set() if stage < 2 else set(seq[done-1]) if done else {0, 1}
    def colour(v):
        if stage == 0: return INK
        if inS[v]: return INK
        return COL[own[v]]
    for e in E:
        u, v = e; inside = not (inS[u] or inS[v])
        a.plot(*zip(pos[u], pos[v]), color=INK if stage == 0 else colour(v if not inS[v] else u), lw=2.2,
               ls="-" if stage == 0 or inside else (0, (3, 2)), zorder=1)
    for v in range(n):
        c = colour(v); got = v in have
        a.scatter(*pos[v], s=330, color=c if stage and (got or stage == 1) else "white", edgecolors=c, linewidths=2, zorder=2)
        if got: a.text(*pos[v], str(x[v]), ha="center", va="center", fontsize=10.5, color="white", zorder=3, weight="bold" if v in new else "normal")
        if v in new: a.scatter(*pos[v], s=620, facecolors="none", edgecolors=c, linewidths=1.5, zorder=2)
    b = fig.add_axes([.015, .03, .79, .46]); b.axis("off"); b.set_xlim(-.7, n-.3); b.set_ylim(-1.5, 8.3)
    taken = {x[v] for v in have}
    for i in range(n):
        v = x.index(i)
        if i in taken:
            b.scatter(i, 0, s=270, color=colour(v), zorder=2); b.text(i, 0, str(i), ha="center", va="center", fontsize=9, color="white", zorder=3)
        else:
            b.scatter(i, 0, s=270, color="white", edgecolors=GREY, zorder=2); b.text(i, 0, str(i), ha="center", va="center", fontsize=9, color="#999", zorder=3)
    shown = [e for e in E if e[0] in have and e[1] in have]
    for e in shown:
        u, v = e; L = length(e); inside = not (inS[u] or inS[v]); fresh = u in new or v in new
        b.add_patch(Arc(((x[u]+x[v])/2, .42), L, L*.75, theta1=0, theta2=180, color=colour(v if not inS[v] else u), lw=3 if fresh else 1.4, ls="-" if inside else (0, (4, 2))))
    b.text((n-1)/2, -1.15, "the line: each arc is an edge, its length is the difference of its two numbers", ha="center", fontsize=10, color="#555")
    c = fig.add_axes([.82, .03, .17, .85]); c.axis("off"); c.set_xlim(0, 2); c.set_ylim(n+.2, -1.2)
    c.text(.55, -.3, "wanted", ha="center", fontsize=11, color="#555"); c.text(1.45, -.3, "we have", ha="center", fontsize=11, color=INK)
    at = {row[e]: e for e in shown}
    for k in range(1, n):
        c.text(.55, k, str(k), ha="center", va="center", fontsize=11, color="#777")
        if k in at:
            u, v = at[k]; col = colour(v if not inS[v] else u); fresh = u in new or v in new
            c.text(1.45, k, str(length(at[k])), ha="center", va="center", fontsize=12 if fresh else 11, color="white", weight="bold",
                   bbox=dict(boxstyle="round,pad=0.12", fc=col, ec=col))
        else: c.text(1.45, k, "·", ha="center", va="center", fontsize=11, color=GREY)
    buf = io.BytesIO(); fig.savefig(buf, format="png"); plt.close(fig); buf.seek(0)
    return Image.open(buf).convert("RGB")

F = [(frame(0, 0, f"A tree of {n} nodes", "Number the nodes 0 to 20, each once. An edge's length is the difference of its two numbers."), 2600),
     (frame(1, 0, "Take out a few nodes (black)", "What is left falls into small pieces, one colour each."), 2800),
     (frame(2, 0, "The black nodes get the first numbers, 0 and 1", "Their edge has length 1. It goes in its place in the list on the right."), 2600)]
words = ["first", "second", "third", "fourth", "fifth", "sixth"]
for i in range(1, len(seq)+1):
    sub = "It takes the next free numbers at both ends of the line. Its arcs appear; their lengths go in the list." if i < 3 else "Still from both ends inwards, so the arcs get shorter as we go."
    F.append((frame(2, i, f"The {words[i-1]} piece", sub), 2400))
F.append((frame(2, len(seq), f"Sorted, the lengths are never more than {off} away from 1, 2, 3, …, 20",
                "Proved for every tree: never more than 4√n away, where n is the number of nodes. Graceful would be 0 away."), 6000))
out = here + "/../../figures/explain/10_every_tree.gif"
pal = F[-1][0].quantize(colors=128, method=Image.MEDIANCUT)
Q = [f.quantize(palette=pal, dither=Image.Dither.NONE) for f, _ in F]
Q[0].save(out, save_all=True, append_images=Q[1:], duration=[d for _, d in F], loop=0, optimize=True)
if "FRAMES" in os.environ:
    for i, (f, _) in enumerate(F): f.save(f"{os.environ['FRAMES']}/{i}.png")
print(lens, off, len(F), os.path.getsize(out))
