#!/usr/bin/env python3
"""Draws figures/w3_right_nodes.png: which leaf comes off alone (src/w3/WRITEUP.md, worked example), 9 nodes.
Usage: python3 src/figs/w3_right_nodes.py"""
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Arc
INK, HUB, YES, NO = "#1f2933", "#c2410c", "#0f766e", "#9aa5b1"
# v on 0; arm a(8)-h(2) with leaves y(4), l(5); legs b(1)-b'(6) and c(7)-c'(3)
E = [(0,8),(8,2),(2,4),(2,5),(0,1),(1,6),(0,7),(7,3)]
pos = {0:(0,0), 8:(-1.4,-1), 2:(-1.4,-2), 4:(-1.9,-3), 5:(-.9,-3), 1:(0,-1), 6:(0,-2), 7:(1.4,-1), 3:(1.4,-2)}
y = 4; new = lambda x: x-(x>y)
assert sorted(abs(a-b) for a,b in E) == list(range(1,9))
S = [(new(a),new(b)) for a,b in E if y not in (a,b)]; assert sorted(abs(a-b) for a,b in S) == list(range(1,8))
fig, ax = plt.subplots(1, 3, figsize=(15, 4.9), gridspec_kw={"width_ratios":[1,1.6,1.45]})
a = ax[0]
for p,q in E: a.plot(*zip(pos[p],pos[q]), color=INK, lw=1.6, zorder=1)
for x,(px,py) in pos.items():
    c = HUB if x==0 else YES if x in (4,5) else NO if x in (3,6) else "white"
    a.scatter([px],[py], s=560, color=c, edgecolor=INK, lw=1.6, zorder=2)
    a.text(px,py,str(x),ha="center",va="center",fontsize=13,color=INK if c=="white" else "white",zorder=3)
a.text(.35,.1,"v, on slot 0",color=HUB,fontsize=11)
a.text(-1.4,-3.75,"their node has another branch:\none comes off alone",color=YES,fontsize=11,ha="center")
a.text(.7,-2.75,"ends of legs of 2: never,\nwhile v is on slot 0",color="#5b6670",fontsize=11,ha="center")
a.set_xlim(-2.9,2.6); a.set_ylim(-4.1,.7); a.axis("off"); a.set_title("The tree, numbered by slots",fontsize=12,color=INK)
def line(a,E,top,mark,title):
    a.plot([-.4,top+.4],[0,0],color=NO,lw=1)
    for p,q in E:
        lo,hi = sorted((p,q)); d = hi-lo; col = YES if mark is not None and mark in (p,q) else INK
        a.add_patch(Arc(((lo+hi)/2,0),d,d*.95,theta1=0,theta2=180,color=col,lw=2.2 if col==YES else 1.5))
        a.text((lo+hi)/2,d*.475+.06,str(d),ha="center",va="bottom",fontsize=11,color=col)
    for s in range(top+1):
        c = HUB if s==0 else YES if s==mark else "white"
        a.scatter([s],[0],s=330,color=c,edgecolor=INK,lw=1.5,zorder=3)
        a.text(s,0,str(s),ha="center",va="center",fontsize=11,color=INK if c=="white" else "white",zorder=4)
    a.set_xlim(-.6,8.6); a.set_ylim(-1,4.5); a.set_aspect("equal"); a.axis("off"); a.set_title(title,fontsize=12,color=INK)
line(ax[1],E,8,y,"Arcs 1 to 8, each once. Every arc longer than\nthe green 2 passes over slot 4, the 1 does not")
line(ax[2],S,7,None,"Green leaf off, gap closed:\narcs 1 to 7, each once")
fig.tight_layout(); fig.savefig("figures/w3_right_nodes.png",dpi=160,bbox_inches="tight",facecolor="white")
