"""figures/long_stretches_number.png: a graceful tree with three long stretches, made by joining two parts (k=3).
Blue: grown from the two ends of 0..54 (long edges). Orange: grown from the middle (short edges). Grey: the 2k-1=5 joins.
Found with tools/meet/referee/check_long_stretches_number_B/join_exceptions.py (its solver, k=3) and the squares with l=3."""
import os
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
from matplotlib.patches import Arc
here=os.path.dirname(os.path.abspath(__file__))
Bl,Or,Gy="#2a78d6","#d9622b","#777777"
N,hub=54,4
ends=[(0,54),(0,53),(1,53),(1,52),(2,49),(3,52),(3,51),(4,54),(4,50),(4,47),(5,49),(5,44),(6,51),(6,48),(7,47),(7,45),(8,44),(9,50),(10,45),(11,48),
      (12,46),(8,41),(17,41),(9,40),(15,40),(10,39),(13,39),(11,43),(16,43),(12,42),(14,42)]
middle=[(27,26),(28,26),(27,24),(28,23),(29,25),(30,24),(31,23),(32,25),(29,20),(30,19),(31,18),(32,22),(33,21),(34,20),(35,19),(36,18),(37,22),(38,21)]
joins=[(13,36),(14,35),(15,34),(16,38),(17,37)]
E=[(a,b,c) for L,c in ((ends,Bl),(middle,Or),(joins,Gy)) for a,b in L]
ln=lambda L:sorted(abs(a-b) for a,b in L)
# checks: graceful; a tree; the long lengths from the ends, the short ones from the middle
assert ln(E0:=[e[:2] for e in E])==list(range(1,N+1)) and ln(ends)==list(range(24,55)) and ln(middle)==list(range(1,19)) and ln(joins)==list(range(19,24))
ad={}
for a,b in E0: ad.setdefault(a,[]).append(b);ad.setdefault(b,[]).append(a)
assert sorted(ad)==list(range(N+1)) and sorted(len(v) for v in ad.values())==[1]*3+[2]*(N-3)+[3] and len(ad[hub])==3
legs=[]
for w in ad[hub]:
    p=[hub,w]
    while len(ad[p[-1]])==2: p.append([x for x in ad[p[-1]] if x!=p[-2]][0])
    legs.append(p)
legs.sort(key=len);assert [len(p)-1 for p in legs]==[15,18,21] and len({x for p in legs for x in p})==N+1
col={x:c for a,b,c in E if c!=Gy for x in (a,b)}; edge={frozenset(e[:2]):e[2] for e in E}
fig,ax=plt.subplots(2,1,figsize=(17,12.5),gridspec_kw={"height_ratios":[1,2.1]})
A=ax[0]; pos={hub:(0,0)}
for r,p in enumerate(legs):
    for i,x in enumerate(p[1:],1): pos[x]=(i+.3,(1-r)*1.0)
for a,b in E0:
    c=edge[frozenset((a,b))];A.plot(*zip(pos[a],pos[b]),color=c,lw=2.4 if c!=Gy else 3,ls="-" if c!=Gy else (0,(2,1)),zorder=1)
    (x0,y0),(x1,y1)=pos[a],pos[b];A.text((x0+x1)/2,(y0+y1)/2+.24,str(abs(a-b)),ha="center",va="center",fontsize=9.5,color=c)
for x,(u,v) in pos.items(): A.plot(u,v,"o",ms=19,color=col[x],zorder=3);A.text(u,v,str(x),color="w",ha="center",va="center",fontsize=10.5,zorder=4)
for r,p in enumerate(legs): A.text(len(p)-.1,1-r,"%d edges"%(len(p)-1),va="center",fontsize=12)
A.set_xlim(-.6,23.6);A.set_ylim(-1.5,1.6);A.axis("off")
A.set_title("The tree: one node with three legs. In the nodes: their numbers. At the edges: their lengths, 1 to 54, each once",fontsize=14)
A=ax[1]
for a,b,c in E:
    a,b=sorted((a,b));A.add_patch(Arc(((a+b)/2,0),b-a,(b-a)*.72,theta1=0,theta2=180,color=c,lw=1.7 if c!=Gy else 2.4,ls="-" if c!=Gy else (0,(2,1))))
for x in range(N+1): A.plot(x,0,"o",ms=16,color=col[x],zorder=3);A.text(x,0,str(x),color="w",ha="center",va="center",fontsize=8.5,zorder=4)
A.text(0,19,"blue: grown from the two ends,\nlengths 54 down to 24",color=Bl,fontsize=14,va="top")
A.text(54,19,"orange: grown from the middle,\nlengths 1 up to 18",color=Or,fontsize=14,va="top",ha="right")
A.text(54,15.6,"grey, dashed: the 5 joins,\nlengths 19 to 23",color=Gy,fontsize=14,va="top",ha="right")
A.set_xlim(-.8,N+.8);A.set_ylim(-1,20);A.axis("off")
A.set_title("The same tree as a linear diagram",fontsize=14)
fig.tight_layout();fig.savefig(here+"/../../figures/long_stretches_number.png",dpi=100)
print("ok: graceful, legs",[len(p)-1 for p in legs])
