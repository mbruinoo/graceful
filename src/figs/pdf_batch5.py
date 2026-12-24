"""Two pictures for notes/pdf_batch5_24dec.md. Output: figures/pdf_batch5.png"""
import sys; sys.path.insert(0,"src/libcheck"); sys.argv=["x","0","0"]
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
from matplotlib.patches import Arc
from ttoe import build, table, verdict
from leaves_one_side import star, join, rooted, good, edges_spider
def draw(a,E,num,low,mark,title):
    n=len(num)
    for x,y in E:
        p,q=sorted((num[x],num[y])); c="#c0392b" if (x in mark and mark[x]=="held") or (y in mark and mark[y]=="held") else "#888"
        a.add_patch(Arc(((p+q)/2,0),q-p,(q-p)*.8,theta1=0,theta2=180,color=c,lw=2.4 if c!="#888" else 1.4))
    col={"v":"#f6c344","held":"#e8a39b","A":"#bcd4ee"}
    for u,p in num.items(): a.scatter([p],[0],s=330,color=col.get(mark.get(u),"white"),edgecolor="k",zorder=3); a.text(p,0,str(p),ha="center",va="center",fontsize=9,zorder=4)
    a.axvline(low-.5,ymin=.06,color="#2e8b57",ls="--",lw=1.4); a.set_xlim(-1,n); a.set_ylim(-1,n*.4+.6); a.set_aspect("equal"); a.axis("off"); a.set_title(title,fontsize=11)
f,t,i=6,1,2; s,g=table(f,t+1,i); n,U,F=build(f,t,i,s,g); assert verdict(f,t,i,n,U,F)=="alpha"
num={("U",j):x for j,x in U.items()}; num.update({("F",j,0):F[j][0] for j in F})
E=[(("U",j),("U",j+1)) for j in range(f+1)]+[(("U",j),("F",j,0)) for j in F]
fig,ax=plt.subplots(2,1,figsize=(11,9.2))
draw(ax[0],E,num,n//2,{("U",i):"v",("F",g,0):"held"},"Chung and Hwang 1981: a spine of 6 nodes with 3 edges each, second spine node on 0 (yellow).\nThe number %d was held back and given to a later leaf (red). Green: a gap with every arc above it"%s)
X=star("v",[])
for q in range(3): X=join(X,"v",rooted(str(q),q,q),f"{q}c")
Es=edges_spider("",0,[0,1,2]); assert good(X,Es)
_,p,sd=X; k=sum(1 for u in sd if sd[u]==0); m=len(p); num={u:p[u] if sd[u]==0 else m-1-p[u] for u in p}
draw(ax[1],Es,num,k,{**{f"{q}a":"A" for q in range(3)},"v":"v"},"Corollary V: a tree of 10 nodes. Hang any numbers of leaves on the yellow and blue nodes:\nthere is still a labelling with a gap with every arc above it")
plt.tight_layout(); plt.savefig("figures/pdf_batch5.png",dpi=130,facecolor="white")
