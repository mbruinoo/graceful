# A named leaf in a large tree is a named node in any tree: hang a long bare path at p.
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Arc
plt.rcParams['font.family']=['Inter','DejaVu Sans']
pos={'p':(0,0),'x':(1.1,.7),'y':(1.1,-.7),'z':(2.2,.7),'w':(3.3,.7),'b':(-1.1,0),'a':(-2.2,0),'v':(-3.3,0)}
small=dict(p=0,x=4,y=3,z=2,w=1); big=dict(v=0,a=7,b=1,**{k:6-g for k,g in small.items()})
Es=[('p','x'),('p','y'),('x','z'),('z','w')]; Ep=[('v','a'),('a','b'),('b','p')]
def ok(f,E): return sorted(f.values())==list(range(len(f))) and sorted(abs(f[s]-f[t]) for s,t in E)==list(range(1,len(f)))
assert ok(small,Es) and ok(big,Es+Ep)
B,O='#2a6ebb','#d9731a'
fig,ax=plt.subplots(2,2,figsize=(13,7.2),gridspec_kw=dict(width_ratios=[1,1.6],height_ratios=[1,1.35]))
for c,(f,E,t) in enumerate([(small,Es,'any tree, p on 0'),(big,Es+Ep,'a bare path hung at p: now its far end v is on 0')]):
    a=ax[0,c]; a.set_title(t,fontsize=13)
    for e in E:
        s,u=e; a.plot(*zip(pos[s],pos[u]),color=O if e in Ep else B,lw=3,zorder=1)
    for k in f:
        a.scatter(*pos[k],s=520,color='white',edgecolor='black',lw=1.5,zorder=2); a.text(*pos[k],f[k],ha='center',va='center',fontsize=12,zorder=3)
        if k in 'pv': a.text(pos[k][0],pos[k][1]+.42,k,ha='center',fontsize=13,style='italic')
    a.set_xlim(-3.9,3.9) if c else a.set_xlim(-.8,3.9); a.set_ylim(-1.2,1.3); a.set_aspect('equal'); a.axis('off')
    a=ax[1,c]; n=len(f)
    for e in E:
        i,j=sorted((f[e[0]],f[e[1]])); a.add_patch(Arc(((i+j)/2,0),j-i,(j-i)*.95,theta1=0,theta2=180,color=O if e in Ep else B,lw=2.6))
    for k,i in f.items():
        a.scatter(i,0,s=330,color='white',edgecolor='black',zorder=3); a.text(i,0,i,ha='center',va='center',fontsize=11,zorder=4)
        if k in 'pv': a.text(i,-.55,k,ha='center',fontsize=13,style='italic')
    a.set_xlim(-.6,n-.4); a.set_ylim(-.9,n*.5); a.set_aspect('equal'); a.axis('off')
plt.tight_layout(); plt.savefig('figures/leaf_is_everything.png',dpi=130)
