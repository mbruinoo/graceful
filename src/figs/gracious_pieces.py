# picture: a detached piece that cannot be labelled mod 4, and a bigger one that can
import os, sys, matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
def solve(k, par):  # par[i] = parent of node i+1; root 0 carries 0
    m=len(par); p=m//k; dep=[0]
    for q in par: dep.append(dep[q]+1)
    lab=[0]*(m+1); N=[p]*k; E=[p]*k
    def rec(i):
        if i>m: return True
        q=par[i-1]
        for x in range(k):
            d=(x-lab[q])%k if dep[i]%2 else (lab[q]-x)%k
            if N[x] and E[d]:
                N[x]-=1;E[d]-=1;lab[i]=x
                if rec(i+1): return True
                N[x]+=1;E[d]+=1
        return False
    return lab if rec(1) else None
assert solve(4,[0,1,0,3]) is None
par=[0,1,0,3,0,5,0,7]; lab=solve(4,par); assert lab
fig,ax=plt.subplots(1,2,figsize=(10,3.6))
def draw(a,pos,par,text,title):
    for i,q in enumerate(par,1):
        a.plot(*zip(pos[i],pos[q]),color="#444",lw=1.5,zorder=1)
        if text: 
            d=(text[i]-text[q])%4 if i%2 else (text[q]-text[i])%4
            a.text((pos[i][0]+pos[q][0])/2+.12,(pos[i][1]+pos[q][1])/2,str(d),color="#b5480f",fontsize=11)
    for i,(x,y) in pos.items():
        a.scatter([x],[y],s=420,c="#222" if i==0 else "white",edgecolors="#222",zorder=2)
        if text or i==0: a.text(x,y,str(text[i]) if text else "0",ha="center",va="center",color="white" if i==0 else "black",zorder=3)
    a.set_title(title,fontsize=10); a.axis("off"); a.margins(.08)
draw(ax[0],{0:(0,2),1:(-1,1),2:(-1,0),3:(1,1),4:(1,0)},par[:4],None,"4 edges: no labelling mod 4\n(black node stays in the tree)")
pos={0:(0,2)}
for j,x in enumerate((-3,-1,1,3)): pos[2*j+1]=(x,1); pos[2*j+2]=(x,0)
draw(ax[1],pos,par,lab,"8 edges: every remainder twice\nblack: node numbers mod 4, orange: edge lengths mod 4")
plt.tight_layout(); plt.savefig(os.path.join(os.path.dirname(__file__),"../../figures/gracious_pieces.png"),dpi=160)
