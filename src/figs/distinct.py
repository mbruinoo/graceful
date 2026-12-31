# figures/distinct.png. Left: one piece of a random binary tree with 1,000,000 nodes, numbers as printed by
#   distinct rbinary 1000000 60 150 6 5000 .1 .2 15000 1 7      (src/blurred/distinct.cpp)
# Right: share of edges served in the runs of src/blurred/DISTINCT.md section 7.
import subprocess, os, sys, tempfile
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Arc
root = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..")
exe = os.path.join(tempfile.mkdtemp(), "distinct")
subprocess.check_call(["g++", "-O2", "-o", exe, root + "/src/blurred/distinct.cpp"])
def go(fam, a): return subprocess.run([exe, fam] + a.split(), capture_output=True, text=True).stdout.splitlines()
out = go("rbinary", "1000000 60 150 6 5000 .1 .2 15000 1 7")
head = {k: int(v) for k, v in (t.split("=") for t in out[0].split()[1:])}
nodes = [tuple(int(l.split()[i]) for i in (1, 3, 5, 7, 9)) for l in out[1:] if l.startswith("node")]
B, Z, m, K = head["B"], head["Z"], head["m"], 6
lens = [abs(l - pl) for _, _, l, pl, _ in nodes]; assert len(set(lens)) == len(lens) == 7
COL = ["#2a78d6", "#d9641e", "#12875a", "#8a4bbf"]; hub = nodes[0][1]
fig = plt.figure(figsize=(14, 7.2)); gs = fig.add_gridspec(2, 2, width_ratios=[1.75, 1], height_ratios=[1, 1.25], hspace=.12, wspace=.14)
a = fig.add_subplot(gs[0, 0]); a.axis("off")
kids = {}; 
for v, p, *_ in nodes: kids.setdefault(p, []).append(v)
pos = {}; slot = [0]
def lay(v, d):
    for w in kids.get(v, []): lay(w, d+1)
    if v in kids: x = sum(pos[w][0] for w in kids[v])/len(kids[v])
    else: x = slot[0]; slot[0] += 1
    pos[v] = (x, -d)
lay(hub, 0); num = {v: l for v, _, l, _, _ in nodes}; num[hub] = head["hub"]; dep = {v: d for v, *_, d in nodes}
for v, p, *_ in nodes: a.plot(*zip(pos[p], pos[v]), color=COL[dep[v]], lw=2, zorder=1, ls="--" if p == hub else "-")
for v in pos: a.text(*pos[v], f"{num[v]:,}", ha="center", va="center", fontsize=10.5, color="white", zorder=3, bbox=dict(boxstyle="round,pad=.35", fc="#222222" if v == hub else COL[dep[v]], ec="none"))
a.set_xlim(-.6, slot[0]-.4); a.set_ylim(-4.4, .5)
a.set_title("One piece of a tree with 1,000,000 nodes, hanging at a removed node (black)", fontsize=12, loc="left")
b = fig.add_subplot(gs[1, 0]); top = Z + m*B; b.set_xlim(0, top); 
for v, p, l, pl, d in nodes:
    b.add_patch(Arc(((l+pl)/2, 0), abs(l-pl), 2*abs(l-pl)/top, theta1=0, theta2=180, color=COL[d], lw=1.8, ls="--" if p == hub else "-"))
    if d:
        blk = (pl-Z)//B; w0 = Z+(m-1-blk-K)*B; assert w0 <= l < w0+(2*K+1)*B
        b.plot([w0, w0+(2*K+1)*B], [-.05-.045*d]*2, color=COL[d], lw=5, solid_capstyle="butt", alpha=.75)
    b.scatter([l], [0], s=60, color=COL[d], zorder=3)
b.scatter([head["hub"]], [0], s=70, color="#222222", zorder=3); b.axhline(0, color="#888888", lw=1, zorder=0)
b.plot([0, Z], [-.05]*2, color="#222222", lw=5, solid_capstyle="butt", alpha=.35); b.text(Z/2, -.10, "removed nodes", ha="center", va="top", fontsize=10)
b.set_ylim(-.24, .85); b.set_yticks([]); b.xaxis.set_major_formatter(lambda t, _: f"{int(t):,}")
for s in ("top", "left", "right"): b.spines[s].set_visible(False)
b.set_title("The same nodes on the number line. Coloured bars: the window of each\nchild (same colour), opposite its parent", fontsize=11, loc="left", y=.98)
c = fig.add_subplot(gs[:, 1]); xs = [1e5, 1e6, 4e6]; par = ["100000 40 60 3 800 .15 .25 3000 1", "1000000 60 150 6 5000 .1 .2 15000 1", "4000000 100 250 7 15000 .08 .16 30000 1"]
for (f, name), col, dy in zip([("pref", "preferential attachment"), ("hubs", "five big hubs"), ("recursive", "random recursive"), ("rbinary", "random binary")], ["#2a78d6", "#d9641e", "#12875a", "#8a4bbf"], [.4, .7, -.7, 0]):
    ys = []
    for q in par:
        l = go(f, q)[-1]; assert "ALL DIFFERENT" in l; ys.append(100*float(l.split("matched=")[1].split()[0]))
    print(f, ys); c.plot(xs, ys, "o-", color=col, lw=2, ms=7); c.text(4.6e6, ys[-1]+dy, name, color="#222222", va="center", fontsize=10)
c.set_xscale("log"); c.set_xlim(8e4, 5e7); c.set_ylim(65, 100); c.grid(axis="y", color="#dddddd"); c.set_axisbelow(True)
c.set_xticks(xs, ["100,000", "1,000,000", "4,000,000"], fontsize=9, rotation=20); c.minorticks_off(); c.set_xlabel("nodes"); c.yaxis.set_major_formatter(lambda t, _: f"{t:.0f}%")
for s in ("top", "right"): c.spines[s].set_visible(False)
c.set_title("Edges that get a length of their own\nbefore the reserve is used", fontsize=11, loc="left")
fig.savefig(root + "/figures/distinct.png", dpi=130, bbox_inches="tight")
