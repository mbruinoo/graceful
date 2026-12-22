"""GIF: the trees with a node that cannot be labelled 0 (Van Bussel's class D').
A path u-v-w, a leaves at u, b leaves at w, optionally a bare path (a leg) hanging at v.
Examples have a+b+2 edges prime in the base tree, so the base tree fails by his divisor rule.
Run: python3 src/figs/van_bussel_family.py  ->  figures/van_bussel_family.gif"""
import math, io
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from PIL import Image

RED, OK, INK = "#d1432f", "#2f8f5b", "#33373d"
FRAMES = [(2,1,0),(3,2,0),(4,1,0),(2,1,1),(2,1,3),(3,2,2)]

def fan(cx, cy, k, direction):
    pts = []
    for i in range(k):
        ang = (i-(k-1)/2)*0.5
        pts.append((cx+direction*1.1*math.cos(ang), cy+1.1*math.sin(ang)))
    return pts

def frame(a, b, t):
    fig, ax = plt.subplots(figsize=(6.4, 4.2), dpi=110)
    u, v, w = (-1.6, 1.2), (0, 1.2), (1.6, 1.2)
    edges = [(u, v), (v, w)]
    nodes = {u: INK, w: INK}
    for p in fan(*u, a, -1): edges.append((u, p)); nodes[p] = INK
    for p in fan(*w, b, +1): edges.append((w, p)); nodes[p] = INK
    prev = v
    for i in range(1, t+1):
        p = (0, 1.2-0.85*i); edges.append((prev, p)); nodes[p] = INK; prev = p
    if t == 0: nodes[v] = RED
    else: nodes[v] = OK; nodes[prev] = RED
    for (x1,y1),(x2,y2) in edges: ax.plot([x1,x2],[y1,y2], color=INK, lw=2, zorder=1)
    for (x,y),c in nodes.items(): ax.scatter([x],[y], s=260, color=c, zorder=2, edgecolor="white", lw=1.5)
    for (x,y),lab in ((u,"u"),(v,"v"),(w,"w")): ax.text(x, y+0.33, lab, ha="center", fontsize=13, color=INK)
    n = a+b+3+t
    title = f"{n} nodes: {a} leaves at u, {b} at w" + (f", a bare path of {t} more node{'s' if t>1 else ''} at v" if t else "")
    ax.set_title(title, fontsize=13, color=INK)
    msg = "red: this node can never be 0" + ("   green: v now can" if t else "")
    ax.text(0, -1.95, msg, ha="center", fontsize=12, color=INK)
    ax.set_xlim(-3.2, 3.2); ax.set_ylim(-2.3, 2.6); ax.axis("off")
    buf = io.BytesIO(); fig.savefig(buf, format="png", facecolor="white"); plt.close(fig); buf.seek(0)
    return Image.open(buf).convert("P", palette=Image.ADAPTIVE)

ims = [frame(*f) for f in FRAMES]
ims[0].save("figures/van_bussel_family.gif", save_all=True, append_images=ims[1:], duration=1800, loop=0)
ims[4].convert("RGB").save("/tmp/claude-0/s/803099074469/scratchpad/vb_frame.png")
