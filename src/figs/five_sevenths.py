"""The joining step behind "at least 3n/4 different lengths": two numbered trees joined by an edge, one nested inside the other.
The program finds both small numberings by search and re-checks the joined one. Writes figures/five_sevenths.png."""
from itertools import permutations
from collections import Counter
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Arc

A = [(0,1),(1,2),(0,3),(3,4),(0,5),(5,6),(0,7)]           # centre, three paths of two nodes, one leaf (8 nodes)
B = [(0,1),(1,2),(2,3),(1,4),(1,5)]                       # 6 nodes
def colours(E):
    c={0:0}
    while len(c)<len(E)+1:
        for u,v in E:
            if u in c: c[v]=1-c[u]
            elif v in c: c[u]=1-c[v]
    return c
def best(E, low):
    c=colours(E); L=[v for v in c if c[v]==low]; H=[v for v in c if c[v]!=low]; b=(0,None)
    for p in permutations(range(len(L))):
        for q in permutations(range(len(L),len(c))):
            f=dict(zip(L,p)); f.update(zip(H,q)); s=len({abs(f[u]-f[v]) for u,v in E})
            if s>b[0]: b=(s,f)
    return b,len(L)
(sa,fa),la=best(A,0); (sb,fb),lb=best(B,1)              # join A's node 0 (low) to B's node 0 (high)
nb=len(B)+1; f={}
for v,x in fa.items(): f['a',v]=x if x<la else x+nb
for v,x in fb.items(): f['b',v]=x+la
E=[(('a',u),('a',v)) for u,v in A]+[(('b',u),('b',v)) for u,v in B]; J=(('a',0),('b',0))
n=len(f); assert sorted(f.values())==list(range(n))
cnt=Counter(abs(f[u]-f[v]) for u,v in E); ea={abs(f[u]-f[v]) for u,v in E[:len(A)]}; eb={abs(f[u]-f[v]) for u,v in E[len(A):]}
assert not ea&eb and len(ea)==sa and len(eb)==sb
tot=len({abs(f[u]-f[v]) for u,v in E+[J]}); assert 4*(sa+sb)>=3*n
print(n,sa,sb,tot,sorted(cnt.items()))
BL,OR,GR='#2a78d6','#d95f1a','#777777'
fig,(p,q)=plt.subplots(1,2,figsize=(15,5.6),gridspec_kw={'width_ratios':[1,1.7]})
P={('a',0):(1.5,2.6),('a',1):(0,1.6),('a',2):(0,.6),('a',3):(.8,1.6),('a',4):(.8,.6),('a',5):(1.6,1.6),('a',6):(1.6,.6),('a',7):(2.4,1.6),
   ('b',0):(4.3,2.6),('b',1):(4.3,1.6),('b',2):(3.5,.6),('b',3):(3.5,-.4),('b',4):(4.3,.6),('b',5):(5.1,.6)}
for u,v in E+[J]:
    c=GR if (u,v)==J else BL if u[0]=='a' else OR
    p.plot(*zip(P[u],P[v]),color=c,lw=2.5,ls='--' if (u,v)==J else '-',zorder=1)
for v,(x,y) in P.items():
    p.scatter(x,y,s=560,color=BL if v[0]=='a' else OR,zorder=2); p.text(x,y,f[v],color='w',ha='center',va='center',fontsize=12,zorder=3)
p.set_title(f"Two trees joined by one edge ({n} nodes)",fontsize=13); p.axis('off'); p.set_xlim(-.5,5.6); p.set_ylim(-.9,3.1)
for u,v in E+[J]:
    a,b=sorted((f[u],f[v])); c=GR if (u,v)==J else BL if u[0]=='a' else OR
    q.add_patch(Arc(((a+b)/2,0),b-a,(b-a)*.8,theta1=0,theta2=180,color=c,lw=2.3,ls='--' if (u,v)==J else '-'))
for v,x in f.items():
    q.scatter(x,0,s=430,color=BL if v[0]=='a' else OR,zorder=3); q.text(x,0,x,color='w',ha='center',va='center',fontsize=11,zorder=4)
q.set_xlim(-.7,n-.3); q.set_ylim(-1.9,n*.4+.5); q.axis('off')
q.set_title("The orange tree's numbers go in the middle: its lengths stay short,\nthe blue ones all grow, so no blue length equals an orange one",fontsize=13)
q.text((n-1)/2,-1.35,f"blue lengths: {', '.join(map(str,sorted(ea)))}   ({sa} different)      orange lengths: {', '.join(map(str,sorted(eb)))}   ({sb} different)",ha='center',fontsize=12)
plt.tight_layout(); plt.savefig('figures/five_sevenths.png',dpi=130)
