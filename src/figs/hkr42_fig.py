"""The sub-case the printed proof of Huang, Kotzig, Rosa (1982) Thm 4.2 misses: a centre with three neighbours that
carry 1, m, 1 leaves (here m = 4). Output: figures/hkr42.png"""
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt, numpy as np
INK="#1f2937"; C={'c':"#b45309",1:"#1d4ed8",2:"#047857",3:"#7c3aed"}
m=4; n=m+5
arcs=[(0,1,1),(1,n-2,1),(0,n-1,2)]+[(n-1,a,2) for a in range(3,n-2)]+[(0,n,3),(n,2,3)]
fig,ax=plt.subplots(figsize=(10,5.4),dpi=150); t=np.linspace(0,np.pi,60)
for a,b,g in arcs:
    r=abs(a-b)/2; ax.plot((a+b)/2+r*np.cos(t),r*.95*np.sin(t),color=C[g],lw=2)
    ax.text((a+b)/2,r*.95+.05,str(abs(a-b)),ha='center',fontsize=10,color=C[g])
own={0:'c',1:1,n-2:1,n-1:2,n:3,2:3}
for i in range(n+1):
    ax.plot(i,0,'o',ms=20,mfc=C[own.get(i,2)],mec=INK,zorder=3); ax.text(i,0,str(i),color='white',ha='center',va='center',fontsize=11,zorder=4)
ax.set_title("Root (0) with three neighbours carrying 1, 4 and 1 leaves.\nThe number on each arc is its length: 1 to 9, each once",fontsize=12,color=INK)
ax.set_xlim(-.6,n+.6); ax.set_ylim(-.5,4.9); ax.axis('off'); ax.set_aspect('equal')
plt.tight_layout(); plt.savefig("figures/hkr42.png",facecolor="white")
