#!/usr/bin/env python3
"""Draws figures/e2e_rate.png, e2e_wall.png, e2e_plan_wall.png, e2e_slotset.png, e2e_join.png, e2e_segment.png and e2e_two.png (src/e2e/WRITEUP.md).
Every line drawn is found here or by src/e2e and checked from the definition; the rates are read from src/e2e/tables.   Usage (repo root, after building src/e2e/out/fill.so and fill40.so): python3 src/figs/e2e_figs.py"""
import sys,re,itertools,ctypes; sys.path.insert(0,'src/e2e')
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
from matplotlib.patches import Arc
from e2e import parse,fill,D
plt.rcParams["font.family"]=["Inter","DejaVu Sans"]
INK,ROOT,BLUE,GREEN,AMBER,GREY="#1f2933","#c2410c","#1d4ed8","#0f766e","#b45309","#9aa5b1"
def line(a,pos,E,title,col={},fillc={},names={},gap=None,h=.5,num=True):
    n=len(pos);assert sorted(pos.values())==list(range(n)) and sorted(abs(pos[u]-pos[w]) for u,w in E)==list(range(1,n))
    a.plot([-.4,n-.6],[0,0],color=GREY,lw=1)
    for e in E:
        x,y=sorted((pos[e[0]],pos[e[1]]));d=y-x;c=col.get(e,GREY);a.add_patch(Arc(((x+y)/2,0),d,d*2*h*.9,theta1=0,theta2=180,color=c,lw=1.2 if c==GREY else 2))
        if num: a.text((x+y)/2,d*h*.9+.03,str(d),ha="center",va="bottom",fontsize=8,color=INK)
    for u,s in pos.items():
        f=fillc.get(u,"white");a.scatter([s],[0],s=170,color=f,edgecolor=INK,lw=1.1,zorder=3);a.text(s,0,str(s),ha="center",va="center",fontsize=8,color="white" if f in(ROOT,BLUE,GREEN,AMBER) else INK,zorder=4)
        if u in names: a.text(s,-.7,names[u],ha="center",va="center",fontsize=10,color=INK)
    if gap is not None: a.plot([gap-.5]*2,[-.5,(n-1)*h*.9+.2],color=ROOT,ls=":",lw=1.5)
    a.set_xlim(-.7,n-.3);a.set_ylim(-1.1,(n-1)*h*.9+.8);a.axis("off");a.set_title(title,fontsize=10.5,color=INK)
def lines(n,E,b=0):
    """all lines with one gap under every arc, b on the left side; {slot of b: line}"""
    c={b:0};st=[b]
    for u in st:
        for x,y in E:
            for p,q in((x,y),(y,x)):
                if p==u and q not in c: c[q]=1-c[p];st.append(q)
    L=[u for u in range(n) if c[u]==0];R=[u for u in range(n) if c[u]==1];o={}
    for p in itertools.permutations(L):
        for q in itertools.permutations(R):
            w={u:i for i,u in enumerate(p+q)}
            if len({abs(w[x]-w[y]) for x,y in E})==n-1: o.setdefault(w[b],w)
    return o,len(L)
def tree(a,nm,title,root='v',mark={},w=1.0,crowd=4):
    adj=parse(nm);pos={};x=[0];lab=[]
    def go(u,p,d):
        k=[c for c in adj[u] if c!=p];lv=[c for c in k if len(adj[c])==1];big=[c for c in k if len(adj[c])>1]
        if len(lv)>crowd: lab.append((u,len(lv),d));lv=lv[:1]
        ks=big+lv;xs=[]
        for c in ks: go(c,u,d+1);xs.append(pos[c][0])
        if not xs: xs=[x[0]];x[0]+=w
        pos[u]=(sum(xs)/len(xs),-d)
    go(0,-1,0);big={}
    for u,k,d in lab: big[next(c for c in adj[u] if len(adj[c])==1 and c in pos)]=k
    for u in pos:
        for c in adj[u]:
            if c in pos and c>u: a.plot([pos[u][0],pos[c][0]],[pos[u][1],pos[c][1]],color=INK,lw=1,zorder=1)
    s=max(14,min(90,2600/len(pos)))
    for u,(X,Y) in pos.items():
        a.scatter([X],[Y],s=s*(1.6 if u==0 else 1),color=ROOT if u==0 else AMBER if u in big else "white",edgecolor=INK,lw=.9,zorder=3)
        if u in big: a.text(X,Y-.45,"%d leaves"%big[u],ha="center",va="top",fontsize=9,color=INK)
    a.annotate(root,pos[0],xytext=(12,4),textcoords="offset points",fontsize=11,color=INK);a.axis("off");a.margins(.08,.08);a.set_title(title,fontsize=10.5,color=INK)
def save(f,n): f.tight_layout();f.savefig("figures/%s.png"%n,dpi=130);plt.close(f)
# 1. rates
K=["caterpillar","crowded","farleaf","legsonly","lobster","thin","uniform"];NM=["caterpillar-like","one or several crowded nodes","no leaf next to a branch","legs only","lobsters","many nodes of degree 2","uniform random"];Z=[30,50,100,200]
def read(t):
    r={}
    for z in Z:
        for l in open("src/e2e/tables/%s_%d.txt"%(t,z)):
            m=re.match(r"(\w+)\s+(\d+)\s+(\d+)\s+([\d.]+)\s+([\d.]+)",l)
            if m and m[1] in K: r[m[1],z]=float(m[5])
    return r
G,F=read("greedy"),read("final")
fig,ax=plt.subplots(1,7,figsize=(16,3.6),sharey=True)
for a,k,t in zip(ax,K,NM):
    for R,c,l in((F,BLUE,"with slot sets"),(G,AMBER,"the plan as it stood")):
        y=[R[k,z] for z in Z];a.plot(range(4),y,color=c,lw=2,marker="o",ms=7,mec="white",mew=1.5,label=l,clip_on=False);a.annotate("%.0f"%y[-1],(3,y[-1]),xytext=(8,0),textcoords="offset points",va="center",fontsize=9,color=INK,annotation_clip=False)
    a.set_xticks(range(4),Z);a.set_ylim(0,100);a.set_title(t,fontsize=9.5,color=INK);a.grid(axis="y",color="#e5e7eb",lw=.8);a.set_axisbelow(True);a.tick_params(colors="#52606d",labelsize=9,length=0)
    for s in a.spines.values(): s.set_visible(False)
ax[0].set_ylabel("trees built, %",color=INK);ax[3].set_xlabel("nodes in the tree",color=INK);h,l=ax[0].get_legend_handles_labels();fig.legend(h,l,loc="upper center",ncol=2,frameon=False,fontsize=10,bbox_to_anchor=(.5,1.08));fig.tight_layout();fig.savefig("figures/e2e_rate.png",dpi=130,bbox_inches="tight");plt.close(fig)
# 2. walls
SP='(((((((((()))))))))((((((()))))))((((()))))(((()))))'
CR=re.search(r"crowd of leaves near\n    \d+\n    \(100, '([()]+)'",open('src/e2e/tables/smallest_final.txt').read())[1]
fig,ax=plt.subplots(1,3,figsize=(16,5.6),gridspec_kw=dict(width_ratios=[1,1.35,1.8]))
tree(ax[0],SP,"1. v with several middling branches, no order fits.\nSmallest found: 26 nodes, legs of 4, 5, 7 and 9 nodes")
tree(ax[1],'(((((()())))(()()())(())(()))())',"2. A branch with no line that has a gap with every arc above it.\nSmallest that stopped a build: 16 nodes (exhaustive search: none exists)",root="root")
tree(ax[2],CR,"3. Crowds of leaves near v (one amber node stands for all of them).\nSmallest found: 100 nodes");save(fig,"e2e_wall")
fig,ax=plt.subplots(1,3,figsize=(15,4.8))
tree(ax[0],'((((())(())))((())(())(()))())',"q too deep: two legs of 2 nodes wait at a node\nthat already has a slot behind it.  15 nodes")
tree(ax[1],'((((((())))))((((()))))(((())))(((())))((())))',"v too deep: every branch put in at v\nsinks v for the next one.  23 nodes")
tree(ax[2],'(((()()))(()()()())(()()()))',"A leaf does not go back in.  14 nodes");save(fig,"e2e_plan_wall")
# 3. slot set of a branch, and Theorem J
C=[(0,1),(1,2),(1,3)];SC,fc=lines(4,C);X=[(0,1),(1,2)];SX,fx=lines(3,X);assert len(SC)==fc==3 and len(SX)==fx==2
fig,ax=plt.subplots(1,3,figsize=(11,2.9))
for s in range(3): line(ax[s],SC[s],C,"root c on slot %d"%s,fillc={0:ROOT},names={0:'c'},gap=fc)
fig.suptitle("A full branch: c, its neighbour, and two leaves.  c can stand on every slot of its side (0, 1, 2)",fontsize=11,color=INK);save(fig,"e2e_slotset")
J=[(0,1),(1,2),(0,3),(3,4),(4,5),(4,6)];SJ,fj=lines(7,J);assert sorted(SJ)==list(range(fj))==[0,1,2]
fig,ax=plt.subplots(1,3,figsize=(15,4))
for s in range(3): line(ax[s],SJ[s],J,"b on slot %d"%s,col={(0,3):ROOT,**{e:BLUE for e in J[3:]},**{e:GREEN for e in J[:2]}},fillc={0:GREEN,3:BLUE},names={0:'b',3:'c'},gap=fj)
fig.suptitle("Theorem J: a full branch C (blue, root c) hung on the root b of a full branch X (green) is full again: b reaches slots 0, 1, 2",fontsize=11,color=INK);save(fig,"e2e_join")
# 4. inside out
P=[(0,1),(1,2),(1,3),(3,4),(4,5)];SP6,fp=lines(6,P);w=next(SP6[s] for s in sorted(SP6) if s!=fp-1-s and fp-1-s>=0);W={u:(fp-1-x if x<fp else fp+5-x) for u,x in w.items()}
fig,ax=plt.subplots(1,2,figsize=(12,3.6))
for a,q,t in((ax[0],w,"A line with a gap with every arc above it.  b on slot %d, the hanging node p has %d slots to the gap"),(ax[1],W,"Each side turned round: every arc of length d now has length 6 - d.\nb on slot %d, p has %d slots to the gap")):
    s=q[5];line(a,q,P,t%(q[0],(fp-1-s) if s<fp else s-fp),fillc={0:GREEN,5:AMBER},names={0:'b',5:'p'},gap=fp)
save(fig,"e2e_segment")
# 5. two at once, on the smallest failure
L=ctypes.CDLL(D+"/out/fill40.so");I=ctypes.c_int
def put(st,ls,al):
    """hang legs ls on v (left list first entry) into the gap; al=1 keeps a gap"""
    A,B,E,n0,k0=st;par=[0]
    for l in ls:
        for i in range(l): par.append(0 if i==0 else len(par)-1)
    M=len(par)-1;t=len(A)-1;o=(I*(M+1))();r=L.fill(M,t,(I*(M+1))(*par),al,(I*(M+1))(),(I*(M+1))(),(I*16)(),25,ctypes.c_long(10**8),0,o);assert r>=0
    nm=lambda i:0 if i==0 else n0+i-1
    E=E+[(nm(par[i]),nm(i)) for i in range(1,M+1)];new=sorted((o[i],n0+i-1) for i in range(1,M+1))
    col={0:0}
    for i in range(1,M+1): col[i]=1-col[par[i]]
    k=sum(1 for i in range(1,M+1) if not col[i]);ns=[u for _,u in new]
    return (A+ns[:k],ns[k:]+B,E,n0+M,k0+[len(E)-M]) if al else (A+ns,B,E,n0+M,k0+[len(E)-M])
st=([0],[],[],1,[])
for l in(4,5): st=put(st,[l],1)
st=put(st,[7,9],0);A,B,E,n,cut=st;pos={u:i for i,u in enumerate(A+B)};col={e:GREY for e in E}
for i,e in enumerate(E[9:]): col[e]=BLUE if i<7 else GREEN
fig,a=plt.subplots(figsize=(14,7));line(a,pos,E,"The smallest failure, solved by the missing step.  Legs of 4 and 5 nodes went in one by one (grey) and left 4 slots behind v.\nThen the legs of 7 (blue) and 9 (green) went in together",col=col,fillc={0:ROOT},names={0:'v'});save(fig,"e2e_two")
print("drawn")
