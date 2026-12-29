# Picture for src/cubic3/ENDS11.md: the four branch shapes, and one real labelling of the word d g i j with the two
# spine ends on chosen places.  Numbers: src/cubic3/ends11/example.txt (node, parent, side, place).
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt, os
here = os.path.dirname(os.path.abspath(__file__)); root = os.path.join(here, "..", "..")
rows = [list(map(int, l.split())) for l in open(os.path.join(root, "src/cubic3/ends11/example.txt"))]
par = {r[0]: r[1] for r in rows}; side = {r[0]: r[2] for r in rows}; place = {r[0]: r[3] for r in rows}
kids = {v: [u for u in par if par[u] == v] for v in par}
SH = {"d": [1], "g": [0, 1], "i": [1, 1], "j": [1, 2]}; SIZE = {"d": 4, "g": 5, "i": 6, "j": 7}
col = ["#1f4e79", "#c0504d"]
def layout(spine, x):
    pos = {spine: (x, 0)}; rest = [u for u in kids[spine] if u != spine + SIZE_AT[spine]]
    for r in rest:
        pos[r] = (x, -1); ch = kids[r]
        for a, c in enumerate(ch):
            cx = x + (a - (len(ch) - 1) / 2) * 1.0; pos[c] = (cx, -2)
            for b, lf in enumerate(kids[c]): pos[lf] = (cx + (b - (len(kids[c]) - 1) / 2) * 0.45, -3)
    return pos
def draw(ax, word, x0, step, labels):
    o = 0; spines = []
    for k, ch in enumerate(word):
        spines.append(o); o += SIZE[ch]
    for a, s in enumerate(spines): SIZE_AT[s] = SIZE[word[a]]
    for a, s in enumerate(spines):
        pos = layout(s, x0 + a * step)
        for v, (x, y) in pos.items():
            if v != s: u = par[v]; ax.plot([x, pos[u][0]], [y, pos[u][1]], color="#555", lw=1.2, zorder=1)
        for v, (x, y) in pos.items():
            ax.scatter([x], [y], s=260 if labels else 70, color=col[side[v]] if labels else "#333", zorder=2)
            if labels: ax.text(x, y, str(place[v]), color="white", ha="center", va="center", fontsize=8.5, zorder=3)
        if a: ax.plot([x0 + (a - 1) * step, x0 + a * step], [0, 0], color="#000", lw=2.2, zorder=1)
    return spines
SIZE_AT = {}
fig, (a1, a2) = plt.subplots(2, 1, figsize=(11, 7.2), gridspec_kw={"height_ratios": [1, 1.35]})
# the four shapes, from a separate copy of the same node order
base = (dict(par), dict(kids))
for n, ch in enumerate("dgij"):
    x = n * 3.2; a1.scatter([x], [0], s=90, color="#000")
    a1.plot([x, x], [0, -1], color="#555"); a1.scatter([x], [-1], s=70, color="#333")
    ch_ = SH[ch]
    for a, lv in enumerate(ch_):
        cx = x + (a - (len(ch_) - 1) / 2) * 1.0; a1.plot([x, cx], [-1, -2], color="#555"); a1.scatter([cx], [-2], s=70, color="#333")
        for b in range(lv):
            lx = cx + (b - (lv - 1) / 2) * 0.45; a1.plot([cx, lx], [-2, -3], color="#555"); a1.scatter([lx], [-3], s=70, color="#333")
    a1.text(x, 0.45, "%s  (%d nodes)" % (ch, SIZE[ch]), ha="center", fontsize=11)
a1.set_title("The four things a spine node carries here (the spine node is the top one)", fontsize=12); a1.set_ylim(-3.4, 0.9); a1.axis("off")
spines = draw(a2, "dgij", 0, 3.2, True)
a2.set_title("One labelling of  d g i j: spine starts on place 1 and ends on place 2 (blue and red are the two sides)", fontsize=12)
a2.set_ylim(-3.4, 0.5); a2.axis("off")
plt.tight_layout(); plt.savefig(os.path.join(root, "figures/ends11.png"), dpi=130)
