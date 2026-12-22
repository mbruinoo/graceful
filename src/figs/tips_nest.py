#!/usr/bin/env python3
"""Draws figures/tips_nest.png, figures/tips_swap.png and figures/tips_b.png (src/tips/WRITEUP.md): the nest (legs of 2 put into the gap with every arc above it) and the pair swap (three nested pairs become two legs of 3).
Every line is made by src/tips/hang.py or written out here, and checked from the definition.   Usage: python3 src/figs/tips_nest.py"""
import sys; sys.path.insert(0,'src/tips')
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
from matplotlib.patches import Arc
from hang import block, hang
plt.rcParams["font.family"] = ["Inter","DejaVu Sans"]
INK,ROOT,BLUE,GREEN,AMBER,GREY = "#1f2933","#c2410c","#1d4ed8","#0f766e","#b45309","#9aa5b1"
def line(a,slot,E,col,fill,title,throat=None,names={},h=.5,top=None):
    n=len(slot); assert sorted(slot.values())==list(range(n)) and sorted(abs(slot[u]-slot[w]) for u,w in E)==list(range(1,n))
    m=(top or n-1); a.plot([-.4,n-.6],[0,0],color=GREY,lw=1)
    for e in E:
        x,y=sorted((slot[e[0]],slot[e[1]])); d=y-x; c=col.get(e,GREY)
        a.add_patch(Arc(((x+y)/2,0),d,d*2*h*.9,theta1=0,theta2=180,color=c,lw=1.3 if c==GREY else 2.2)); a.text((x+y)/2,d*h*.9+.04,str(d),ha="center",va="bottom",fontsize=9,color=INK if c==GREY else c)
    for u,s in slot.items():
        f=fill.get(u,"white"); a.scatter([s],[0],s=230,color=f,edgecolor=INK,lw=1.2,zorder=3); a.text(s,0,str(s),ha="center",va="center",fontsize=9,color=INK if f in("white","#bfdbfe","#fde68a") else "white",zorder=4)
        if u in names: a.text(s,-.62,names[u],ha="center",va="center",fontsize=10,color=INK)
    if throat is not None: a.plot([throat]*2,[-.8,m*h*.9+.4],color=ROOT,ls=":",lw=1.6); a.text(throat,-.85,"every arc is\nabove this gap",ha="center",va="top",fontsize=9,color=ROOT)
    a.set_xlim(-.7,m+.7); a.set_ylim(-1.6,m*h*.9+.8); a.axis("off"); a.set_title(title,fontsize=11,color=INK)
# 1. nest
H=[(0,1),(0,2),(0,3),(3,4)]; S={0:0,1:4,2:3,3:2,4:1}                # v with two leaves and the path v - p - q
B=block(3,0,0); E,T=hang(H,S,4,B,0)
fig,ax=plt.subplots(1,2,figsize=(15,5.4),gridspec_kw=dict(width_ratios=[1,2.1])); nm={0:'v',3:'p',4:'q'}
line(ax[0],S,H,{},{0:ROOT,4:AMBER},"The rest H: v with two leaves and a path to q.\nq stands next to the gap with every arc above it",1.5,nm,top=10)
new=[e for e in E if e not in H]; first=[e for e in new if e[0]==4]; col={e:(BLUE if e in first else GREEN) for e in new}
line(ax[1],T,E,col,{0:ROOT,4:AMBER,**{w:"#bfdbfe" for _,w in new}},"Three legs of 2 nodes on q, all put into that gap as nested pairs.\nBlue: from q, the even lengths 2, 4, 6.  Green: inside a pair, the odd lengths 1, 3, 5.  Old arcs all grew by 6",None,nm)
fig.tight_layout(); fig.savefig("figures/tips_nest.png",dpi=130); plt.close(fig)
# 2. swap, s = 9, d = 1
fig,ax=plt.subplots(1,2,figsize=(15,5.2))
def tree(legs):
    E=[];slot={0:0};k=1;own={}
    for i,l in enumerate(legs):
        p=0
        for x in l: slot[k]=x; E.append((p,k)); own[p,k]=i; p=k; k+=1
    return E,slot,own
C=[BLUE,GREEN,AMBER]
E1,S1,o1=tree([(8,1),(4,5),(6,3),(2,7)]); line(ax[0],S1,E1,{e:C[i] for e,i in o1.items() if i<3},{0:ROOT},"Before: four legs of 2 nodes, 0-8-1, 0-4-5, 0-6-3 (coloured) and 0-2-7",None,{0:'q'})
E2,S2,o2=tree([(8,1,5),(6,3,4),(2,7)]); line(ax[1],S2,E2,{e:[BLUE,AMBER][i] for e,i in o2.items() if i<2},{0:ROOT},"After: two legs of 3 nodes, 0-8-1-5 and 0-6-3-4.\nSame slots, same six lengths 8, 7, 6, 4, 3, 1; the grey leg did not move",None,{0:'q'})
fig.tight_layout(); fig.savefig("figures/tips_swap.png",dpi=130)

# 3. statement (B): v with a leaf, a leg of 2 and q; two legs of 2 hung on q; the tip of the leg on v comes off alone
from hang import block
plt.close(fig)
H=[(0,1),(0,2),(2,3),(0,4)]; S={0:0,1:3,2:2,3:1,4:4}; B=block(2,0,1); E,T=hang(H,S,1,B,1); n=len(T)
E3=[e for e in E if 3 not in e]; T3={u:x-(x>T[3]) for u,x in T.items() if u!=3}
fig,ax=plt.subplots(1,3,figsize=(20,5.2),gridspec_kw=dict(width_ratios=[1,2,1.9])); f=lambda D:{0:ROOT,1:AMBER,3:GREEN,**{w:"#bfdbfe" for w in D if w>4}}
nm={0:'v',1:'q',3:'tip'}; c=lambda E:{e:(GREEN if e==(2,3) else BLUE) for e in E if e==(2,3) or e[1]>4}
line(ax[0],S,H,c(H),f(S),"Start: v with a leaf, a leg of 2 nodes and q",1.5,nm,top=8)
line(ax[1],T,E,c(E),f(T),"Two legs of 2 nodes hung on q (blue)",None,nm)
line(ax[2],T3,E3,c(E3),f(T3),"The tip taken off and its slot closed: graceful again",None,{0:'v',1:'q'},top=8)
assert all((min(T[a],T[b])<T[3]<max(T[a],T[b]))==(abs(T[a]-T[b])>abs(T[2]-T[3])) for a,b in E if (a,b)!=(2,3))
fig.tight_layout(); fig.savefig("figures/tips_b.png",dpi=120)
