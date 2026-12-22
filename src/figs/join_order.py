#!/usr/bin/env python3
"""Draws figures/join_order.png (src/join/WRITEUP.md): (a) legs first, leaves last on a 9-node tree, a new line at each step; (b) hanging a branch in the throat with v kept on 0.
Every line is checked from the definition.   Usage: python3 src/figs/join_order.py"""
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Arc
INK, HUB, NEW, GREY, LEAF = "#1f2933", "#c2410c", "#0f766e", "#9aa5b1", "#1d4ed8"
def line(a, E, new=(), top=None, title="", throat=None, h=.5, nm={}):
    n = len(E)+1; assert sorted(abs(x-y) for x,y in E) == list(range(1,n)) and {x for e in E for x in e} == set(range(n))
    a.plot([-.4,n-.6],[0,0],color=GREY,lw=1)
    for e in E:
        lo,hi = sorted(e); d = hi-lo; c = NEW if e in new else INK
        a.add_patch(Arc(((lo+hi)/2,0),d,d*2*h*.9,theta1=0,theta2=180,color=c,lw=2.3 if c==NEW else 1.3))
        a.text((lo+hi)/2,d*h*.9+.05,str(d),ha="center",va="bottom",fontsize=9,color=c)
    ns = {x for e in new for x in e}
    for s in range(n):
        c = HUB if s==0 else NEW if any(s==e[1] for e in new) else "white"
        a.scatter([s],[0],s=210,color=c,edgecolor=INK,lw=1.2,zorder=3); a.text(s,0,str(s),ha="center",va="center",fontsize=9,color=INK if c=="white" else "white",zorder=4)
        if s in nm: a.text(s,-.62,nm[s],ha="center",va="center",fontsize=9,color=INK)
    if throat is not None: a.plot([throat]*2,[-.9,(n-1)*h*.9+.5],color=HUB,ls=":",lw=1.6); a.text(throat,-1.15,"throat",ha="center",fontsize=9,color=HUB)
    a.set_xlim(-.7,(top or n-1)+.7); a.set_ylim(-1.3,(top or n-1)*h*.9+.8); a.axis("off"); a.set_title(title,fontsize=10.5,color=INK)
# tree: v; arm a-h with leaves 1,2 ; legs b-b', c-c'.   (step, lines found by w3beam, edges as (parent slot, child slot); the new edge last)
S = [([(0,2),(0,4),(0,3),(2,1)],"1. tip h on a"),
     ([(0,3),(3,1),(0,5),(0,4),(1,2)],"2. tip on h"),
     ([(0,5),(5,3),(3,2),(0,4),(0,6),(4,1)],"3. tip on b"),
     ([(0,6),(6,1),(1,5),(0,7),(7,4),(0,2),(2,3)],"4. tip on c"),
     ([(0,8),(8,6),(6,3),(0,7),(7,1),(0,5),(5,4),(6,2)],"5. last of all: second leaf on h")]
fig = plt.figure(figsize=(16,10.6)); gs = fig.add_gridspec(3,3,height_ratios=[1,1,1.15])
a = fig.add_subplot(gs[0,0]); P = {'v':(0,0),'a':(-1.3,-1),'h':(-1.3,-2),'1':(-1.8,-3),'2':(-.8,-3),'b':(0,-1),"b'":(0,-2),'c':(1.3,-1),"c'":(1.3,-2)}
for x,y,s in [('v','a',''),('v','b',''),('v','c',''),('a','h','1'),('h','1','2'),('b',"b'",'3'),('c',"c'",'4'),('h','2','5')]:
    c = LEAF if s=='5' else NEW if s else INK; a.plot(*zip(P[x],P[y]),color=c,lw=2.6 if s else 1.5,zorder=1)
    if s: a.text((P[x][0]+P[y][0])/2+.13,(P[x][1]+P[y][1])/2,s,fontsize=12,color=c,weight="bold")
for x,(p,q) in P.items(): a.scatter([p],[q],s=430,color=HUB if x=='v' else LEAF if x=='2' else "white",edgecolor=INK,lw=1.4,zorder=2); a.text(p,q,x if x not in '12' else '',ha="center",va="center",fontsize=11,color="white" if x=='v' else INK,zorder=3)
a.set_xlim(-2.6,2.3); a.set_ylim(-3.5,.5); a.axis("off"); a.set_title("Legs first (green 1 to 4), leaves last (blue 5).\nWith c' last instead: no line is ready for it",fontsize=10.5,color=INK)
for i,(E,t) in enumerate(S):
    ax = fig.add_subplot(gs[(i+1)//3,(i+1)%3]); line(ax,E,(E[-1],),8,t)
sub = gs[2,:].subgridspec(1,2,width_ratios=[1,1.55])
import sys; sys.path.insert(0,'src/join'); from brooms import Line
T = Line(1); T.broom(0,1); s = T.slots(); E = [(s[T.par[u]],s[u]) for u in range(1,len(T.par))]
line(fig.add_subplot(sub[0]),E,(),12,"Throat line, v on 0.   q = v has depth 1: one slot between it and the throat",len(T.L)-.5,.36,{0:'v = q'})
k = len(T.par); x,y = T.broom(0,3); s = T.slots(); E = [(s[T.par[u]],s[u]) for u in range(1,len(T.par))]
line(fig.add_subplot(sub[1]),E,tuple(E[k-1:]),12,"A branch q - x - y, y with 3 leaves, goes into the throat. x takes the slot with one new leaf behind it.\nOld arcs grow by 5, new arcs are 5 to 1. v stays on 0, the throat stays",len(T.L)-.5,.36,{0:'v = q',s[x]:'x',s[y]:'y'})
fig.tight_layout(); fig.savefig("figures/join_order.png",dpi=150,bbox_inches="tight",facecolor="white"); print(E,len(T.L))
