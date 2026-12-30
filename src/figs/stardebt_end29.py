"""The 29-node tree on which "length 1 or n-1 stays" fails. python3 src/figs/stardebt_end29.py"""
import math, matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
fig,ax=plt.subplots(figsize=(7,7))
def node(p,c): ax.scatter(*p,s=170,color=c,zorder=2)
def at(a,r,p=(0,0)): return (p[0]+r*math.cos(a),p[1]+r*math.sin(a))
for k,via in enumerate([0,1,1,0,1,1]):
    a=math.pi/2+k*math.pi/3; col='#2a78c4' if via else '#d1495b'
    c=at(a,3.4 if via else 2.2); chain=[(0,0)]+([at(a,1.8)] if via else [])+[c]
    ax.plot(*zip(*chain),color=col,lw=2,zorder=1)
    if via: node(chain[1],col)
    node(c,col)
    for d in (-.8,0,.8):
        l=at(a+d,1.1,c); ax.plot(*zip(c,l),color=col,lw=2,zorder=1); node(l,col)
node((0,0),'#333333')
ax.set_title('29 nodes: two stars joined to the centre (red), four through a node (blue)\nPlain Rule S works; keeping the edge of length 1 or 28 after every cut does not',fontsize=10)
ax.set_aspect('equal'); ax.axis('off'); plt.tight_layout(); plt.savefig('figures/stardebt_end29.png',dpi=160)
