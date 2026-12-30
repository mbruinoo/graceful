# Pictures for FEWLEAVES.md: the rule on a real tree, and the smallest near-equal spider with no alpha-labelling.
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt, matplotlib.patches as pat
from verify6 import side, graceful, rule
a,b,c=12,13,19
pl=side(a,b,c); n=1+a+b+c; p,q=rule(a,b,c)
f={k:(P if k[1]%2==0 else n-1-P) for k,P in pl.items()}
es=[((leg,j-1) if j>1 else (0,0),(leg,j)) for leg,L in (('a',a),('b',b),('c',c)) for j in range(1,L+1)]
assert graceful(es,{k:v for k,v in f.items()})
col={'a':'tab:red','b':'tab:green','c':'tab:blue'}
fig,ax=plt.subplots(figsize=(13,6.6))
for u,v in es:
    x,y=sorted((f[u],f[v]))
    ax.add_patch(pat.Arc(((x+y)/2,0),y-x,y-x,theta1=0,theta2=180,color=col[v[0]],lw=1.1))
for k,x in f.items():
    ax.plot(x,0,'o',color='k' if k==(0,0) else col[k[0]],ms=10 if k==(0,0) else 5)
    ax.text(x,-1.3,str(x),ha='center',va='top',fontsize=7)
ax.set_xlim(-1,n); ax.set_ylim(-4,n/2+1); ax.set_aspect('equal'); ax.axis('off')
ax.set_title("Legs of 12 (red), 13 (green) and 19 (blue) nodes; the centre (black) is on 21, the top of the lower numbers",fontsize=11)
fig.savefig('fewleaves_three_legs.png',dpi=130,bbox_inches='tight')
fig,ax=plt.subplots(figsize=(5,4))
import math
ax.plot(0,0,'ko',ms=9)
for i,ang in enumerate((90,210,330)):
    t=math.radians(ang); xs=[j*math.cos(t) for j in range(5)]; ys=[j*math.sin(t) for j in range(5)]
    ax.plot(xs,ys,'-o',color=['tab:red','tab:green','tab:blue'][i],ms=6)
ax.plot(0,0,'ko',ms=9); ax.set_aspect('equal'); ax.axis('off')
ax.set_title("Three legs of 4 nodes: no α-labelling has 0 on the centre",fontsize=10)
fig.savefig('fewleaves_444.png',dpi=130,bbox_inches='tight')
