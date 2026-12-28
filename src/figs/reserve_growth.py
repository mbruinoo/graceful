# How many leaves must be set aside for one loosely numbered core to finish: reads src/reserve/tables/rate_lfg.txt.
# Run: python3 src/figs/reserve_growth.py
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt, numpy as np, collections, os
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),"..",".."))
C=collections.defaultdict(list)
for l in open("src/reserve/tables/rate_lfg.txt"):
    w=l.split(); n,r=int(w[1]),int(w[2]); d={w[i]:int(w[i+1]) for i in range(3,len(w),2)}
    C[n].append((r,d["solved"]/d["have"]))
ns=sorted(C); at=[]
for n in ns:
    v=sorted(C[n])
    for (r0,p0),(r1,p1) in zip(v,v[1:]):
        if p0<0.1<=p1: at.append((n,r0+(r1-r0)*(0.1-p0)/(p1-p0))); break
fig,ax=plt.subplots(1,2,figsize=(11,4.2))
cols=["#9ecae1","#6baed6","#4292c6","#2171b5","#084594"]
for n,c in zip(ns,cols):
    v=sorted(C[n]); ax[0].plot([r for r,p in v],[p for r,p in v],"-o",ms=4,color=c,label=f"{n} nodes")
ax[0].set_xscale("log"); ax[0].set_xticks([10,20,40,80,160],["10","20","40","80","160"]); ax[0].set_xlabel("leaves set aside")
ax[0].set_ylabel("share of loose cores that finish"); ax[0].legend(frameon=False,fontsize=9); ax[0].set_title("It switches on suddenly",fontsize=11)
x=np.array([a for a,b in at]); y=np.array([b for a,b in at]); g=np.linspace(60,1000,100)
ax[1].plot(x,y,"ko",label="1 core in 10 finishes",zorder=3)
ax[1].plot(g,0.9*g**(2/3),color="#2171b5",label="0.9 × n^(2/3)")
ax[1].plot(g,0.9*np.sqrt(g*np.log(g)),color="#2f855a",ls="--",label="0.9 × √(n log n)")
ax[1].plot(g,0.37*g,color="#c53030",ls=":",label="all the leaves (about 0.37 n)")
ax[1].set_xscale("log"); ax[1].set_yscale("log"); ax[1].set_xticks(ns,[str(n) for n in ns]); ax[1].set_yticks([10,20,50,100,200,400],["10","20","50","100","200","400"])
ax[1].set_xlabel("nodes in the tree (random trees)"); ax[1].set_ylabel("leaves needed"); ax[1].legend(frameon=False,fontsize=9); ax[1].set_title("Grows like a power of n, far below all leaves",fontsize=11)
for a in ax: a.spines[["top","right"]].set_visible(False)
plt.tight_layout(); plt.savefig("figures/reserve_growth.png",dpi=170)
print([(n,round(r,1),round(r/n,3)) for n,r in at])
