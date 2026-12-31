"""figures/beyond.png: left, the graceful labelling of the path of 10 nodes whose edges are, in total square, farthest from the mirror line; right, a sweep with 1-or-3 nodes."""
import sys,os;sys.path.insert(0,os.path.join(os.path.dirname(__file__),'..','blurred'))
import matplotlib;matplotlib.use('Agg');import matplotlib.pyplot as plt
from matplotlib.patches import Arc
from beyond_sweep import sweep
def best(n):
    N=n-1;b=(-1,None);cnt=0
    def go(p,used,L):
        nonlocal b,cnt
        if len(p)==n:
            cnt+=1;s=sum((p[i]+p[i+1]-N)**2 for i in range(N));b=max(b,(s,tuple(p)));return
        for x in range(n):
            l=abs(x-p[-1])
            if x not in used and l not in L: go(p+[x],used|{x},L|{l})
    for a in range(n): go([a],{a},{0})
    return b,cnt
for n in range(4,11):
    b,c=best(n);print('path',n,'nodes:',c,'labellings, largest sum of squared offsets',b[0],'bound',n*(n-1)//2)
p=b[1];n=10;N=9;assert sorted(p)==list(range(n)) and sorted(abs(p[i]-p[i+1]) for i in range(N))==list(range(1,n))
fig,(a,c)=plt.subplots(1,2,figsize=(13,5.4),gridspec_kw={'width_ratios':[1.25,1]})
cm=plt.cm.viridis_r
for i in range(N):
    x,y=sorted(p[i:i+2]);o=abs(x+y-N);a.add_patch(Arc(((x+y)/2,0),y-x,(y-x)*.95,theta1=0,theta2=180,color=cm(o/8),lw=2.4))
    a.text((x+y)/2,(y-x)*.475+.06,str(o),ha='center',fontsize=9)
a.axvline(N/2,ls=':',c='.5');a.plot(range(n),[0]*n,'ko',ms=8)
for x in range(n): a.text(x,-.38,str(x),ha='center')
a.set_xlim(-.6,9.6);a.set_ylim(-.8,5);a.axis('off')
S=sum((p[i]+p[i+1]-N)**2 for i in range(N))
a.set_title('A graceful path of 10 nodes. On each arc: how lopsided it is,\n|sum of its two numbers − 9|. Squares add up to %d; the most allowed is 45.'%S,fontsize=11)
for q in range(20):
    r=sweep(1000,3,.15,q)
    if r[1] and r[1]<.45: break
E=sweep.edges;c.plot([0,540],[0,540],':',c='.5');c.scatter([e[0] for e in E],[e[1] for e in E],s=5,c='#1f6fb2',lw=0)
c.set_aspect('equal');c.set_xlabel('distance of the low number from the left end');c.set_ylabel('distance of the high number from the right end')
c.set_title('The 1000 longest edges in a sweep where\nfinished nodes have 1 or 3 neighbours: %d pieces.\nDotted: edges that are not lopsided at all.'%r[2],fontsize=11)
print('sweep in the picture',q,r);plt.tight_layout();plt.savefig('figures/beyond.png',dpi=140)
