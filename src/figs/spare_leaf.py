"""figures/spare_leaf.png: the two rules with one spare leaf at the root. Counts and labellings are computed here."""
import sys; sys.path.insert(0,'src/glue')
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from matplotlib.patches import Arc
from itertools import permutations
from spare_brute import L
B,O,R,K='#1f6fb5','#d9720d','#222222','#9a9a9a'
Y=(((),()),); P=((),)
# node: (x,y,parent,colour); root first, spare leaf last
T=[(0,0,-1,R),(-.5,-1,0,B),(-.9,-2,1,B),(-.1,-2,1,B),(.55,-.8,0,K)]
S=[(0,0,-1,R),(.3,-1,0,O),(-.55,-.8,0,K)]
G=[(0,0,-1,R),(-.6,-1,0,B),(-1,-2,1,B),(-.2,-2,1,B),(.6,-1,0,O),(0,.95,0,K)]
Q=[(0,1,-1,R),(0,0,0,B),(-.0,-1,1,B),(-.4,-2,2,B),(.4,-2,2,B),(.6,.3,0,K)]
def sol(t):
    n=len(t)
    for p in permutations(range(1,n)):
        f=(0,)+p
        if sorted(abs(f[i]-f[t[i][2]]) for i in range(1,n))==list(range(1,n)): return f
def draw(ax,t,x,y,f=None):
    for a,b,p,c in t[1:]: ax.plot([x+a,x+t[p][0]],[y+b,y+t[p][1]],color=c,lw=2.5,ls='--' if c==K else '-',zorder=1)
    for i,(a,b,p,c) in enumerate(t):
        ax.scatter([x+a],[y+b],s=330,color=c,zorder=2)
        if f: ax.text(x+a,y+b,f[i],color='w',ha='center',va='center',fontsize=11,weight='bold',zorder=3)
def line(ax,t,f,x,y,w):
    n=len(t); s=w/(n-1)
    for i in range(1,n):
        a,b=sorted((f[i],f[t[i][2]])); ax.add_patch(Arc((x+s*(a+b)/2,y),s*(b-a),.85*s*(b-a),theta1=0,theta2=180,color=t[i][3],lw=2.2,ls='--' if t[i][3]==K else '-'))
    for i in range(n): ax.scatter([x+s*f[i]],[y],s=230,color=t[i][3],zorder=3); ax.text(x+s*f[i],y,f[i],color='w',ha='center',va='center',fontsize=10,weight='bold',zorder=4)
fig,ax=plt.subplots(figsize=(15,9)); tx=lambda x,y,s,z=15,**k:ax.text(x,y,s,ha='center',va='center',fontsize=z,**k)
c=[L(Y),L(P),L(tuple(sorted(Y+P))),L((Y,))]
tx(7,2.2,'Black: the root, always numbered 0.  Grey, dashed: one spare leaf at the root.  The count is the number of graceful labellings.',13)
tx(-.9,1.35,'Rule 1: glue',15,weight='bold')
draw(ax,T,1.5,0); tx(1.5,-2.7,f'{c[0]}'); tx(3,-1,'×',22); draw(ax,S,4.3,0); tx(4.3,-2.7,f'{c[1]}'); tx(5.6,-1,'is at most',14)
fg=sol(G); draw(ax,G,7.5,0,fg); tx(7.5,-2.7,f'{c[2]}'); line(ax,G,fg,9.6,-2,4.6); tx(11.9,-2.7,'one of them as a linear diagram',12)
tx(-.9,-4.1,'Rule 2: plant',15,weight='bold')
draw(ax,T,1.5,-5.2); tx(1.5,-7.9,f'{c[0]}'); tx(4.6,-6.2,'is at most   4 nodes  ×',14)
fq=sol(Q); draw(ax,Q,7.5,-5.2,fq); tx(7.5,-7.9,f'{c[3]}'); line(ax,Q,fq,9.6,-7.2,4.6); tx(11.9,-7.9,'one of them as a linear diagram',12)
assert c[2]>=c[0]*c[1] and 4*c[3]>=c[0]
ax.set_xlim(-2,15); ax.set_ylim(-8.4,2.6); ax.set_aspect('equal'); ax.axis('off'); fig.savefig('figures/spare_leaf.png',dpi=110,bbox_inches='tight'); print(c,fg,fq)
