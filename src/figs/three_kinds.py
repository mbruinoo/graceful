"""Three kinds of tree, by the share of nodes that are leaves, each with a small graceful example (re-checked)."""
import sys, matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
sys.setrecursionlimit(10000)
def solve(n,E,root=0):
    adj=[[] for _ in range(n)]
    for a,b in E: adj[a].append(b); adj[b].append(a)
    order=[root]; par={root:None}
    for v in order:
        for w in sorted(adj[v],key=lambda w:-len(adj[w])):
            if w not in par: par[w]=v; order.append(w)
    lab={}; used=set(); L=set()
    def go(i):
        if i==n: return True
        v=order[i]
        for x in ([x for p in range(n) for x in (p,n-1-p)][:n]):
            if x in used: continue
            if i:
                d=abs(x-lab[par[v]])
                if d in L: continue
                L.add(d)
            lab[v]=x; used.add(x)
            if go(i+1): return True
            used.discard(x); del lab[v]
            if i: L.discard(d)
        return False
    assert go(0)
    assert sorted(lab.values())==list(range(n)) and sorted(abs(lab[a]-lab[b]) for a,b in E)==list(range(1,n))
    return lab
# positions, edges
A={0:(0,0)};EA=[]
k=1
for dx,dy in ((-1,.0),(.8,.75),(.8,-.75)):
    p=0
    for s in range(1,5):
        A[k]=(dx*s*.55,dy*s*.42); EA.append((p,k)); p=k; k+=1
B={i:(i*.9-1.8,0) for i in range(5)}; EB=[(i,i+1) for i in range(4)]
k=5
for i,y in ((0,1),(1,1),(2,1),(2,-1),(3,-1),(4,1),(4,-1)):
    B[k]=(i*.9-1.8,y*.75); EB.append((i,k)); k+=1
import math
C={0:(-.9,0),1:(.9,0)}; EC=[(0,1)]; k=2
for c,cx,sg in ((0,-.9,-1),(1,.9,1)):
    for j in range(6):
        a=math.radians(-85+34*j); C[k]=(cx+sg*1.05*math.cos(a),1.05*math.sin(a)); EC.append((c,k)); k+=1
fig,ax=plt.subplots(figsize=(13,6.3),dpi=150)
ax.set_xlim(0,13); ax.set_ylim(0,6.3); ax.axis('off')
col=['#2a78d6','#1f8a5b','#d9622b']
W=[(.4,2.6),(2.6,10.4),(10.4,12.6)]
ax.text(6.5,6.0,'Every large tree is one of three kinds. What counts: how many of its nodes are leaves',ha='center',fontsize=14)
for (a,b),c in zip(W,col): ax.add_patch(plt.Rectangle((a,4.75),b-a,.4,color=c,ec='white',lw=2))
ax.text(.4,5.3,'hardly any leaves',fontsize=11); ax.text(12.6,5.3,'nearly all leaves',ha='right',fontsize=11); ax.text(6.5,5.3,'plenty of both',ha='center',fontsize=11)
for (T,E,cx,t1,t2),c in zip(((A,EA,2.2,'Long bare stretches','average stretch ≥ 10^5610 edges'),(B,EB,6.5,'Leaves and other nodes','above a size given by a recipe'),(C,EC,10.8,'Big piles of leaves','≥ 10^400 nodes for each non-leaf')),col):
    lab=solve(len(T),E); cy=2.9
    for a,b in E: ax.plot([cx+T[a][0]*.9,cx+T[b][0]*.9],[cy+T[a][1]*.9,cy+T[b][1]*.9],color='#777',lw=1.6,zorder=1)
    for v,(x,y) in T.items():
        ax.scatter([cx+x*.9],[cy+y*.9],s=250,color=c,zorder=2); ax.text(cx+x*.9,cy+y*.9,str(lab[v]),color='white',ha='center',va='center',fontsize=9,zorder=3)
    ax.text(cx,1.05,t1,ha='center',fontsize=13); ax.text(cx,.65,'graceful if: '+t2,ha='center',fontsize=10.5)
ax.text(6.5,.12,'The small trees only show the shapes (each is labelled gracefully). The bar is not to scale: the two end parts are far thinner.',ha='center',fontsize=10,color='#444')
fig.savefig('figures/three_kinds.png',bbox_inches='tight',facecolor='white')
