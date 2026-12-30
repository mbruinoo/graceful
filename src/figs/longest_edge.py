"""figures/longest_edge.png: one 12-node tree; the edge barred by the odd-even law, and a labelling with another edge longest (re-checked here)."""
import sys; sys.path.insert(0,'src/zeronode')
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from matplotlib.patches import Arc
from itertools import count
E=[(0,1),(0,2),(0,3),(0,4),(1,5),(1,6),(2,7),(2,8),(3,9),(3,10),(4,11)]; n=12; a={v:[] for v in range(n)}
for x,y in E: a[x].append(y); a[y].append(x)
def solve(x,y):
    o=[x,y]+[v for v in range(n) if v not in (x,y)]; o=[x,y]; 
    while len(o)<n: o.append(next(w for v in o for w in a[v] if w not in o))
    p={w:next(v for v in o[:i] if v in a[w]) for i,w in enumerate(o) if i}; f={x:0,y:n-1}
    def go(i,L):
        if i==n: return True
        for z in range(n):
            l=abs(z-f[p[o[i]]])
            if z in f.values() or l in L: continue
            f[o[i]]=z
            if go(i+1,L|{l}): return True
            del f[o[i]]
        return False
    return dict(f) if go(2,{n-1}) else None
assert solve(0,4) is None; f=solve(0,1); assert sorted(f.values())==list(range(n)) and sorted(abs(f[x]-f[y]) for x,y in E)==list(range(1,n)) and abs(f[0]-f[1])==n-1
P={0:(4.5,3),1:(1,2),2:(3.7,2),3:(6.2,2),4:(8.4,2),5:(.4,1),6:(1.6,1),7:(3.1,1),8:(4.3,1),9:(5.6,1),10:(6.8,1),11:(8.4,1)}
fig,(p,q)=plt.subplots(1,2,figsize=(14,5.6)); 
for x,y in E:
    bad=(x,y)==(0,4); top=(x,y)==(0,1); p.plot(*zip(P[x],P[y]),c='#D62728' if bad else '#2E8B57' if x==0 else '#BBB',lw=6 if top else 4,ls='--' if bad else '-',zorder=1)
for v in P:
    ev=len(a[v])%2==0; p.scatter(*P[v],s=560,c='#F9D9A8' if ev else '#BCD6EE',edgecolor='black',zorder=2); p.text(*P[v],f[v],ha='center',va='center',fontsize=12,zorder=3)
p.set_title('12 nodes. Orange: the only two nodes with an even number of edges.\nThe red edge between them can never be the longest.\nEach green edge can be; here it is the thick one.',fontsize=12); p.axis('off'); p.margins(.07)
q.axis('off'); q.set_xlim(-.7,11.7); q.set_ylim(-.8,6.2); q.set_title('The same labelling as a linear diagram',fontsize=12)
for x,y in E:
    s,t=f[x],f[y]; l=abs(s-t); c='#2E8B57' if l==11 else '#5B9BD5'; q.add_patch(Arc(((s+t)/2,0),l,l*.95,theta1=0,theta2=180,color=c,lw=4 if l==11 else 2)); q.text((s+t)/2,l*.475,l,ha='center',va='center',fontsize=9,bbox=dict(boxstyle='round,pad=.1',fc='white',ec=c))
for v in f: q.scatter(f[v],0,s=330,c='#F9D9A8' if len(a[v])%2==0 else '#BCD6EE',edgecolor='black',zorder=3); q.text(f[v],0,f[v],ha='center',va='center',fontsize=10,zorder=4)
fig.tight_layout(); fig.savefig('figures/longest_edge.png',dpi=95,facecolor='white')
