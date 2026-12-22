#!/usr/bin/env python3
"""Draws figures/two_swap.png, figures/two_shells.png and figures/two_rate.png (src/two/WRITEUP.md).
Every filling drawn is made by src/two/twolegs.py and checked here from the definition; rates are read from src/two/tables.
Usage (repo root, after building src/e2e/out/fill.so and src/two/out/shells.so): python3 src/figs/two_figs.py"""
import sys,re,json; sys.path.insert(0,'src/two')
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
from matplotlib.patches import Arc
from twolegs import pattern,legs
plt.rcParams["font.family"]=["Inter","DejaVu Sans"]
INK,ROOT,GREY="#1f2933","#c2410c","#9aa5b1";SH=["#1d4ed8","#0f766e","#b45309","#7c3aed"]
def shells_of(a,b,t):
    """which shell each slot 1..M belongs to (same order of shells as shells.cpp)"""
    sh,od=pattern(a,b,t);M=a+b;lo,hi=1,M;own={}
    for j,(s,sd,lg,i,e,d) in enumerate(sh):
        f,g=(s+1)//2,s//2;lb,rb=(f,g) if sd==0 else (g,f)
        for x in list(range(lo,lo+lb))+list(range(hi-rb+1,hi+1)): own[x]=j
        lo+=lb;hi-=rb
    return own,len(sh)
def draw(ax,a,b,t,title,h=.42,PQ=None,own=None):
    P,Q=PQ or legs(a,b,t);M=a+b;own=own or shells_of(a,b,t)[0]
    E=[(0,P[0]+t),(0,Q[0]+t)]+[(x+t,y+t) for w in (P,Q) for x,y in zip(w,w[1:])]
    assert sorted(abs(x-y) for x,y in E)==list(range(1,M+1))          # the definition: lengths 1..M once each
    n=t+M+1;ax.plot([-.4,n-.6],[0,0],color=GREY,lw=1)
    for x,y in E:
        x,y=sorted((x,y));d=y-x;c=INK if x==0 else SH[own[y-t] if own[y-t]==own.get(x-t,-1) else 3]
        if x>0 and own[y-t]!=own[x-t]: c=ROOT
        ax.add_patch(Arc(((x+y)/2,0),d,d*2*h,theta1=0,theta2=180,color=c,lw=2 if c in (INK,ROOT) else 1.4,ls='--' if c==ROOT else '-'))
        ax.text((x+y)/2,d*h+.05,str(d),ha="center",va="bottom",fontsize=7.5,color=c)
    for s in range(n):
        if s==0: f,tc,lab="white",INK,"v"
        elif s<=t: f,tc,lab="#e4e7eb",GREY,""
        else:
            j=own[s-t];f,tc,lab=SH[j],"white","A" if (s-t) in P else "B"
        ax.scatter([s],[0],s=150,color=f,edgecolor=INK,lw=1,zorder=3);ax.text(s,0,lab,ha="center",va="center",fontsize=7.5,color=tc,zorder=4)
    ax.text(t/2+.2,-.75,"t = %d slots of the rest of the tree"%t if t else "",ha="center",fontsize=8.5,color=GREY)
    ax.set_xlim(-.8,n-.2);ax.set_ylim(-1.1,M*h+.9);ax.axis("off");ax.set_title(title,fontsize=10.5,color=INK)
# 1. keep and swap: two legs of 3, behind v t = 1 (both ways work) and t = 2 (only the swap)
fig,axs=plt.subplots(1,2,figsize=(11,3.4))
draw(axs[0],3,3,1,"t = 1: one leg after the other (keep)",PQ=([2,4,3],[5,1,6]),own={1:0,5:0,6:0,2:1,3:1,4:1})
draw(axs[1],3,3,2,"t = 2: one after the other cannot; swap")
fig.text(.5,.02,"black: the two arcs at v.  Blue: the outer leg, with a gap under its own arcs.  Green: the inner leg, any graceful line.\nLeft: the outer leg's arc at v is 6 and its root is on the far side.  Right: the two arcs at v trade lengths, and the outer root moves to v's side.",ha="center",fontsize=9,color=INK)
fig.savefig("figures/two_swap.png",dpi=150,bbox_inches="tight");plt.close(fig)
# 2. four shells: legs 4 and 10, t = 6 (no filling with 3 shells or fewer)
assert pattern(4,10,6,3) is None and len(pattern(4,10,6)[0])==4
fig,ax=plt.subplots(figsize=(11,4.6));draw(ax,4,10,6,"legs of 4 (A) and 10 (B) nodes, 6 slots behind v: four shells")
fig.text(.5,.02,"each colour is one shell, a piece of one leg with a gap under all its own arcs; red dashed: the arcs that join one shell to the next. "
         "Their lengths, with the two at v,\nare exactly the numbers of nodes still open before each shell: 14, 13, 8, 3, in a mixed order.",ha="center",fontsize=9,color=INK)
fig.savefig("figures/two_shells.png",dpi=150,bbox_inches="tight");plt.close(fig)
# 3. rates, from tables/e2e_*.txt
R={}
for f in ("e2e_100_base","e2e_100_two","e2e_200_base","e2e_200_two"):
    try: txt=open("src/two/tables/%s.txt"%f).read()
    except OSError: continue
    for l in txt.splitlines():
        m=re.match(r"(\w+)\s+(\d+)\s+(\d+)\s+[\d.]+\s+([\d.]+)",l)
        if m: R[f,m.group(1)]=float(m.group(4))
if R:
    K=['caterpillar','crowded','farleaf','legsonly','lobster','thin','uniform'];fig,axs=plt.subplots(1,2,figsize=(11,3.4),sharey=True)
    for ax,n in zip(axs,(100,200)):
        for i,k in enumerate(K):
            b,w=R.get(("e2e_%d_base"%n,k)),R.get(("e2e_%d_two"%n,k))
            if b is None or w is None: continue
            ax.bar(i-.2,b,.4,color=GREY);ax.bar(i+.2,w,.4,color=SH[0])
        ax.set_xticks(range(7));ax.set_xticklabels(K,rotation=30,fontsize=8.5);ax.set_title("%d nodes"%n,fontsize=10.5);ax.set_ylim(0,105)
        for s in ("top","right"): ax.spines[s].set_visible(False)
    axs[0].set_ylabel("trees built, %");axs[0].legend(["as it stood","with the last two at once"],fontsize=8.5,frameon=False,loc="lower left")
    fig.savefig("figures/two_rate.png",dpi=150,bbox_inches="tight");plt.close(fig)
print("figures written")
