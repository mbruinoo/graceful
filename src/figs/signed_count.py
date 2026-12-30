# the smallest tree (n prime) whose labellings mod n cancel: legs of 3, 2, 1 nodes, n = 7. Signs recomputed here.
import itertools, matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
p=[0,0,0,0,1,2,4]; n=7; c=[0]*n
for i in range(1,n): c[i]=1-c[p[i]]
sg=lambda a:(-1)**sum(a[i]>a[j] for i in range(len(a)) for j in range(i+1,len(a)))
out=[]
for q in itertools.permutations(range(2,n)):
    f=(0,1)+q; l=[(f[i]-f[p[i]] if c[i] else f[p[i]]-f[i])%n for i in range(1,n)]
    if len(set(l))==n-1: out.append((f,l,sg(f)*sg(l)))
assert len(out)==4 and sum(s for *_,s in out)==0
P=[(0,0),(1,0),(-1,0),(0,-1),(2,0),(-2,0),(3,0)]
fig,ax=plt.subplots(2,2,figsize=(11,5.6)); out.sort(key=lambda t:-t[2])
for a,(f,l,s) in zip(ax.flat,out):
    for i in range(1,n):
        (x,y),(u,v)=P[i],P[p[i]]; a.plot([x,u],[y,v],'k-',lw=2,zorder=1)
        a.text((x+u)/2+(.13 if x==u else 0),(y+v)/2+(0 if x==u else .16),l[i-1],color="#c04a00",ha="center",va="center",fontsize=13)
    for i in range(n):
        a.scatter(*P[i],s=620,c="#d4e2f6" if c[i] else "white",edgecolors="k",linewidths=1.8,zorder=2); a.text(*P[i],f[i],ha="center",va="center",fontsize=14,zorder=3)
    a.text(-2.7,-.85,"counts +1" if s>0 else "counts −1",fontsize=15); a.set_xlim(-2.9,3.4); a.set_ylim(-1.35,.5); a.axis("off")
fig.suptitle("All four labellings mod 7 with 0 at the centre and 1 beside it (every number once, every length 1–6 once).\nBlue nodes are upper: a length is blue minus white, mod 7. The signs add up to 0.",fontsize=12.5)
fig.tight_layout(); fig.savefig("figures/signed_count.png",dpi=130)
