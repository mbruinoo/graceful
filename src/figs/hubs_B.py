# figures/hubs_B.png: a real tree of the hubs family and its linear diagram, numbered and re-checked by
# notes/proofs/check_hubs_B/hubs.py.
import os, sys
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Arc
here = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, here + "/../../notes/proofs/check_hubs_B")
from hubs import build
g = 3
MID = ([(0, 1), (0, 2)], 0); END = ([(0, 1), (1, 2)], 0)          # a piece joined at its middle / at its end
hubs = [[END, END, MID], [MID], [END, MID]]
keep = []; off = build(g, hubs, keep=keep)
sigma = len(hubs); k = len(keep); n = 1 + sigma + k*g
COL = ["#2a78d6", "#d9641e", "#12875a"]; ROOT = "#222222"
hubnum = [sigma-1-j for j in range(sigma)]
nodes = {n-1: ROOT}; edges = []
for j in range(sigma): nodes[hubnum[j]] = COL[j]; edges.append((n-1, hubnum[j], ROOT, "--"))
pos = {}; x = 0.0; hx = [[] for _ in hubs]
for j, pe, r, num, low in keep:
    kids = [v for v in range(1, g) if (0, v) in pe]
    local = {0: (x + (len(kids)-1)/2, -2)}
    if len(kids) == 2: local[1] = (x, -3); local[2] = (x+1, -3); x += 2.4
    else: local[1] = (x, -3); local[2] = (x, -4); x += 1.4
    for v in range(g): pos[num[v]] = local[v]; nodes[num[v]] = COL[j]
    for a, b in pe: edges.append((num[a], num[b], COL[j], "-"))
    edges.append((hubnum[j], num[r], COL[j], ":")); hx[j].append(local[0][0])
for j in range(sigma): pos[hubnum[j]] = (sum(hx[j])/len(hx[j]), -1)
pos[n-1] = (sum(pos[h][0] for h in hubnum)/sigma, 0)
assert sorted(pos) == list(range(n)) and len(edges) == n-1
lens = sorted(abs(a-b) for a, b, *_ in edges)
worstk = max(abs(l-i) for i, l in enumerate(lens, 1))
fig, ax = plt.subplots(2, 1, figsize=(12, 10), gridspec_kw={"height_ratios": [1, 1.5]})
def dot(a, p, v, c, s):
    low = v < (n-1)/2
    a.scatter(*p, s=s, color=c if low else "white", edgecolors=c, linewidths=2, zorder=2)
    a.text(*p, str(v), ha="center", va="center", fontsize=10, color="white" if low else c, zorder=3)
a = ax[0]; a.axis("off")
for u, v, c, ls in edges: a.plot(*zip(pos[u], pos[v]), color=c, ls=ls, lw=2, zorder=1)
for v, c in nodes.items(): dot(a, pos[v], v, c, 380)
a.set_title(f"A tree of {n} nodes: a root, {sigma} hubs, and at the hubs {k} pieces of {g} nodes (one colour per hub).", fontsize=12)
a.margins(.04, .1)
a = ax[1]; a.axis("off")
for u, v, c, ls in edges:
    L = abs(u-v)
    a.add_patch(Arc(((u+v)/2, .5), L, L*.62, theta1=0, theta2=180, color=c, ls=ls, lw=1.8))
for v, c in nodes.items(): dot(a, (v, 0), v, c, 300)
a.set_xlim(-.8, n-.2); a.set_ylim(-2.6, (n-1)*.31+1.4)
a.set_title("Its linear diagram, same colours. Hubs on 0, 1, 2 (last hub first), root on the last number;\n"
            "each piece takes the next free numbers at both ends.", fontsize=12)
a.text((n-1)/2, -1.5, f"lengths, shortest first: {', '.join(map(str, lens))}", ha="center", fontsize=11)
a.text((n-1)/2, -2.3, f"the k-th shortest edge has length within {worstk} of k, for every k", ha="center", fontsize=11)
plt.tight_layout(); plt.savefig(here + "/../../figures/hubs_B.png", dpi=150); print(n, lens, off, worstk)
