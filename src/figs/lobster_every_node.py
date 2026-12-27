"""One lifting step of notes/proofs/lobster_every_node_27dec.md (tool B) on a small lobster: three pieces, each labelled alone
(complete search), stacked M, X+v, Y from low to high; v gets a chosen number.  Writes figures/lobster_every_node.png"""
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Arc
from pathlib import Path
def tree(w, off=0):
    ed, side, sp, letter, xy = [], [], [], [], []
    for i, c in enumerate(w):
        s = (i+off) % 2; x = len(side); sp.append(x); side.append(s); letter.append(i); xy.append((i, 0))
        if i: ed.append((sp[i-1], x))
        if int(c):
            m = len(side); side.append(1-s); letter.append(i); xy.append((i, -1)); ed.append((x, m))
            for j in range(1, int(c)): side.append(s); letter.append(i); xy.append((i+(0 if c == "2" else -.27+.54*(j-1)), -2)); ed.append((m, len(side)-1))
    return ed, side, sp, letter, xy
def label(w, off, ask):
    """alpha-labelling (places) of the piece w with the places asked for; plain search along the tree"""
    ed, side, sp, _, _ = tree(w, off); N = len(side); size = [side.count(0), side.count(1)]
    par = {b: a for a, b in ed}; pl = [-1]*N; used = [[False]*size[0], [False]*size[1]]; sums = set()
    def go(x):
        if x == N: return True
        s = side[x]
        for p in ([ask[x]] if x in ask else range(size[s])):
            if used[s][p] or (x and pl[par[x]]+p in sums): continue
            if x: sums.add(pl[par[x]]+p)
            pl[x] = p; used[s][p] = True
            if go(x+1): return True
            used[s][p] = False
            if x: sums.discard(pl[par[x]]+p)
        return False
    return (pl, side, size, sp) if go(0) else None
# word = X+v (up to and with v), M, Y; v = last spine node of the first piece, its side is R
def sizes(x, off): s = tree(x, off)[1]; return [s.count(0), s.count(1)]
def pieces(XV, M, Y):
    a = len(XV); b = a+len(M); R = (a-1) % 2; O = 1-R; sX, sM, sY = sizes(XV, 0), sizes(M, a), sizes(Y, b); nv = tree(XV)[2][-1]
    for c in range(sX[R]-2, 1, -1):
        for d in (1, 2):
            if c >= sM[O] or c == d or d+sX[O] >= sY[R]: continue
            q = tree(M, a)[2]
            l1 = label(XV, 0, {nv: c}); l2 = l1 and label(M, a, {q[0]: sM[O]-1-c, q[-1]: sM[O]-1-d}); l3 = l2 and label(Y, b, {0: d+sX[O]})
            if l3: return c, d, l1, l2, l3
XV, M, Y = "311", "211", "3110"
a = len(XV); b = a+len(M); w = XV+M+Y; R = (a-1) % 2; O = 1-R; sX, sM, sY = sizes(XV, 0), sizes(M, a), sizes(Y, b)
found = pieces(XV, M, Y); assert found, (sX, sM, sY)
c, d, l1, l2, l3 = found
ed, side, sp, letter, xy = tree(w); n = len(side)
pl = [p+sM[s] for p, s in zip(l1[0], l1[1])]+list(l2[0])+[p+sM[s]+sX[s] for p, s in zip(l3[0], l3[1])]
v = sp[a-1]; assert pl[v] == sM[R]+c
lab = [p if s == R else n-1-p for p, s in zip(pl, side)]
assert sorted(lab) == list(range(n)) and sorted(abs(lab[x]-lab[y]) for x, y in ed) == list(range(1, n))
print("word", w, "nodes", n, "v on", pl[v], "=", sM[R], "+", c, "depth of M's last", d, "side of v:", side.count(R))
part = lambda x: 0 if letter[x] < a else 1 if letter[x] < b else 2
C = ["#1b9e77", "#d95f02", "#4a6fa5"]; K = "#111"
col = lambda x, y: C[part(x)] if part(x) == part(y) else K
fig, (t, g) = plt.subplots(2, 1, figsize=(12, 8.4), gridspec_kw=dict(height_ratios=[1, 2.5]))
for x, y in ed: t.plot([xy[x][0], xy[y][0]], [xy[x][1], xy[y][1]], color=col(x, y), lw=2.2, ls="--" if col(x, y) == K else "-", zorder=1)
for x in range(n):
    t.scatter([xy[x][0]], [xy[x][1]], s=330, color="#ffe08a" if x == v else "#fff", edgecolor=C[part(x)], lw=2, zorder=2); t.text(*xy[x], lab[x], ha="center", va="center", fontsize=9.5, zorder=3)
t.text(xy[v][0], .5, "v", ha="center", fontsize=13)
t.set_xlim(-.6, len(w)-.4); t.set_ylim(-2.4, .9); t.axis("off")
t.set_title(f"A lobster with {n} nodes, cut into three pieces. The spine node v (yellow) shall get the number {lab[v]}.", loc="left", fontsize=12.5)
for x, y in ed:
    l, r = sorted((lab[x], lab[y])); k = col(x, y); g.add_patch(Arc(((l+r)/2, 0), r-l, (r-l)*.66, theta1=0, theta2=180, color=k, lw=2, ls="--" if k == K else "-"))
for x in range(n): g.scatter([lab[x]], [0], s=150 if x == v else 60, color="#ffe08a" if x == v else C[part(x)], edgecolor="#111" if x == v else C[part(x)], zorder=5); g.text(lab[x], -.55, lab[x], ha="center", va="top", fontsize=9.5)
g.text(lab[v], -1.15, "v", ha="center", va="top", fontsize=13)
g.set_xlim(-.8, n-.2); g.set_ylim(-1.9, n*.34); g.axis("off")
g.set_title(f"The linear diagram. Each piece is labelled alone. Orange has the outermost numbers, green the next, blue the middle.\nOrange holds the numbers 0 to {sM[R]-1} below v, and v is number {c} in its own piece: {sM[R]} + {c} = {lab[v]}. The dashed arcs are the two cut edges.", loc="left", fontsize=12)
fig.tight_layout(); fig.savefig(Path(__file__).resolve().parents[2] / "figures" / "lobster_every_node.png", dpi=110)
