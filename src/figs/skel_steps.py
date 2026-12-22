#!/usr/bin/env python3
"""Draws figures/skel_birth.png (a leaf becomes an inner node) and figures/skel_strip.png (the root end is glued on), for src/skel/WRITEUP.md.  Every line drawn is checked.
Usage, from the top folder: python3 src/figs/skel_steps.py"""
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Arc
INK, ROOT, YES, NEW, GREY, OLD = "#1f2933", "#c2410c", "#0f766e", "#1d4ed8", "#9aa5b1", "#a16207"
def good(E): return sorted({q for e in E for q in e}) == list(range(len(E)+1)) and sorted(abs(a-b) for a,b in E) == list(range(1,len(E)+1))
def off(E, y): return [(a-(a>y), b-(b>y)) for a,b in E if y not in (a,b)]
def line(a, E, name, title, col={}, fill={}, check=True):
    if check: assert good(E), E
    top = max(max(e) for e in E); a.plot([-.4,top+.4],[0,0],color=GREY,lw=1)
    for p,q in E:
        lo,hi = sorted((p,q)); d = hi-lo; c = col.get((lo,hi),INK)
        a.add_patch(Arc(((lo+hi)/2,0),d,d*.9,theta1=0,theta2=180,color=c,lw=1.3 if c==INK else 2.4)); a.text((lo+hi)/2,d*.45,str(d),ha="center",va="center",fontsize=9.5,color=c,zorder=2.5,bbox=dict(boxstyle="round,pad=.1",fc="white",ec="none"))
    for s in range(top+1):
        c = ROOT if s==0 else fill.get(s,"white"); a.scatter([s],[0],s=270,color=c,edgecolor=INK,lw=1.2,zorder=3); a.text(s,0,str(s),ha="center",va="center",fontsize=9.5,color=INK if c=="white" else "white",zorder=4)
        if s in name: a.text(s,-.72,name[s],ha="center",va="center",fontsize=11,color=INK)
    a.set_xlim(-.7,top+.7); a.set_ylim(-1.2,top*.45+.7); a.set_aspect("equal"); a.axis("off"); a.set_title(title,fontsize=11,color=INK)
# 1. birth: v with 2 leaves and p; the leaf on 4 becomes x with 2 leaves, one edge re-placed
A = [(0,4),(0,3),(0,2),(2,1)]
B = [(0,6),(0,3),(0,4),(2,4),(6,1),(6,5)]        # T' after
C = [(0,7),(0,4),(0,5),(3,5),(7,1),(7,6),(5,2)]  # with y
assert good(off(C,2)) and sorted(off(C,2)) == sorted((a,b) for a,b in B)
D = [(a-(a>1)-(a>5), b-(b>1)-(b>5)) for a,b in B if 1 not in (a,b) and 5 not in (a,b)]; same = {tuple(sorted(e)) for e in D} & {tuple(sorted(e)) for e in A}; assert len(same) == 3
f, ax = plt.subplots(1,3,figsize=(15,4.4),gridspec_kw={"width_ratios":[1,1.35,1.5]})
line(ax[0],A,{0:"v",2:"p",4:"leaf"},"Below: v with two leaves, p with one.\nThe brown edge will be re-placed",{(1,2):OLD})
line(ax[1],B,{0:"v",4:"p",6:"x"},"The leaf becomes x and gets two leaves at once (blue).\nThe edge of p moved: its leaf is now 2 away",{(1,6):NEW,(5,6):NEW,(2,4):OLD},{1:NEW,5:NEW})
line(ax[2],C,{0:"v",5:"p",7:"x",2:"y"},"Ready at p: a new leaf y goes in (green)\nand nothing else moves",{(2,5):YES},{2:YES,1:NEW,6:NEW})
f.tight_layout(); f.savefig("figures/skel_birth.png",dpi=150,bbox_inches="tight",facecolor="white")
# 2. stripping the root end: caterpillar v - c - w (zigzag) and the branch at w, glued at w
L = [(0,5),(0,4),(0,3),(3,1),(3,2)]                          # v 0, leaves 5 4, c 3, leaf 1, w 2: throat between 2 and 3
H = [(0,7),(0,3),(0,6),(6,1),(6,5),(7,4),(7,2)]; H = [(0,4),(0,7),(7,1),(7,6),(0,5),(5,3),(5,2)]   # w 0, x 7, p 5, y 2
assert good(L) and good(H) and good(off(H,2))
g = 2; m = 7; up = lambda q: q+m if q>g else q; G = [(up(a),up(b)) for a,b in L]+[(2+a,2+b) for a,b in H]; assert good(G) and good(off(G,4))
f, ax = plt.subplots(1,3,figsize=(17,5),gridspec_kw={"width_ratios":[1,1.3,2.1]}); T = lambda E,s=0: {tuple(sorted((a+s,b+s))):NEW for a,b in E}
line(ax[0],L,{0:"v",3:"c",2:"w"},"The root end: v, c and w as a zigzag.\nEvery edge passes over the gap between 2 and 3",{},{2:OLD}); ax[0].axvspan(2.35,2.65,ymin=.12,ymax=.95,color=YES,alpha=.2)
line(ax[1],H,{0:"w",7:"x",5:"p",2:"y"},"The branch at w, a smaller tree,\nw on 0, y comes off alone",{**T(H),(2,5):YES},{2:YES}); ax[1].scatter([0],[0],s=270,color=OLD,edgecolor=INK,zorder=3.5)
line(ax[2],G,{0:"v",10:"c",2:"w",9:"x",7:"p",4:"y"},"Glued at w: the branch slides into the gap. v is still on 0,\nall lengths are there once, y still comes off alone",{**T(H,2),(4,7):YES},{2:OLD,4:YES})
f.tight_layout(); f.savefig("figures/skel_strip.png",dpi=150,bbox_inches="tight",facecolor="white")
# 3. the cut rule at any depth: w has t = 1 slot between itself and the gap; b stands on slot |B| - 1 - t of B
L = [(0,4),(0,3),(1,3),(2,3)]; B = [(0,3),(1,3),(2,3)]; assert good(L) and good(B) and good(off(B,1))
G = [(0,8),(0,7),(1,7),(2,7)]+[(3+a,3+b) for a,b in B]+[(1,5)]; assert good(G) and good(off(G,4))
f, ax = plt.subplots(1,3,figsize=(15,4.8),gridspec_kw={"width_ratios":[1,.85,1.9]})
line(ax[0],L,{0:"v",1:"w"},"The rest L: v on 0. One slot (2) lies\nbetween w and the gap with every edge above it",{},{1:OLD}); ax[0].axvspan(2.35,2.65,ymin=.12,ymax=.95,color=YES,alpha=.2)
line(ax[1],B,{2:"b",3:"p",1:"y"},"The branch B: b is one slot\naway from the end",{**T(B),(1,3):YES},{1:YES}); ax[1].scatter([0],[0],s=270,color="white",edgecolor=INK,zorder=3.5); ax[1].text(0,0,"0",ha="center",va="center",fontsize=9.5,color=INK,zorder=4)
line(ax[2],G,{0:"v",1:"w",5:"b",6:"p",4:"y"},"B slides into the gap. The new edge from w to b has length 4,\nthe one length that was missing; y still comes off alone",{**T(B,3),(4,6):YES,(1,5):OLD},{1:OLD,4:YES})
f.tight_layout(); f.savefig("figures/skel_cut.png",dpi=150,bbox_inches="tight",facecolor="white")
