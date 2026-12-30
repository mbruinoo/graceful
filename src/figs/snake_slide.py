"""Sethuraman and Murugan 2016 in the notebook's picture: number a long caterpillar, then slide one edge. Own drawing.
python3 src/figs/snake_slide.py"""
import sys; sys.path.insert(0,'src/lit')
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Arc
from recursive_attachment import label,is_alpha,full
order=['u','x','y','w']; leaves=dict(u=1,x=1,y=1,w=2)          # u, w the two spine nodes; x, y the ends of the two equal arms
f,a=label(order,leaves); cat=full([('u','x'),('x','y'),('y','w')],leaves); tree=full([('u','x'),('u','w'),('w','y')],leaves)
assert is_alpha(cat,f,a) and is_alpha(tree,f,a); ln=lambda e:abs(f[e[0]]-f[e[1]])
old,new=('x','y'),('u','w'); assert ln(old)==ln(new)
g,o,k='#5B9BD5','#F0A93B','#9AA5B1'; col={v:(g if v[0] in ('u','w') else '#7BB662') for v in f}
P1={'u':(0,0),'x':(1.2,0),'y':(2.4,0),'w':(3.6,0),('u',0):(0,-1),('x',0):(1.2,-1),('y',0):(2.4,-1),('w',0):(3.3,-1),('w',1):(3.9,-1)}
P2={'u':(0,0),'w':(2,0),'x':(0,1),'y':(2,1),('x',0):(0,2),('y',0):(2,2),('u',0):(0,-1),('w',0):(1.7,-1),('w',1):(2.3,-1)}
fig,ax=plt.subplots(1,3,figsize=(14,4.3),dpi=110,gridspec_kw=dict(width_ratios=[1.25,.8,2]))
def num(A,e,x,y,c): A.text(x,y,str(ln(e)),ha='center',va='center',fontsize=9,zorder=2,bbox=dict(boxstyle='round,pad=.13',fc='white',ec=c,lw=1.1))
def dots(A,P):
    for v,(x,y) in P.items(): A.scatter(x,y,s=300,color=col[v],edgecolor='black',zorder=3); A.text(x,y,str(f[v]),ha='center',va='center',fontsize=11,weight='bold',zorder=4)
for A,P,E in((ax[0],P1,cat),(ax[1],P2,tree)):
    for e in E:
        (x,y),(p,q)=P[e[0]],P[e[1]]; c=o if e in(old,new) else k; A.plot([x,p],[y,q],color=c,lw=4,zorder=1); num(A,e,(x+p)/2,(y+q)/2,c)
    dots(A,P); A.set_aspect('equal'); A.axis('off')
ax[0].set_xlim(-.4,4.3); ax[0].set_ylim(-1.5,2.4); ax[1].set_xlim(-.5,2.8); ax[1].set_ylim(-1.5,2.4)
ax[0].set_title('1. a caterpillar, numbered',fontsize=12); ax[1].set_title('2. the tree: one edge moved',fontsize=12)
B=ax[2]; n=len(f)
for e in tree+[old]:
    s,t=sorted((f[e[0]],f[e[1]])); c=o if e in(old,new) else k
    B.add_patch(Arc(((s+t)/2,0),t-s,(t-s)*.85,theta1=0,theta2=180,color=c,lw=3,ls='--' if e==old else '-')); num(B,e,(s+t)/2,(t-s)*.425,c)
dots(B,{v:(x,0) for v,x in f.items()}); B.set_xlim(-.5,n-.5); B.set_ylim(-.5,n*.46); B.axis('off')
B.set_title(f'the edge slides from {min(map(f.get,old))}–{max(map(f.get,old))} (dashed) to {min(map(f.get,new))}–{max(map(f.get,new))}: same length, {ln(old)}',fontsize=12)
fig.savefig('figures/snake_slide.png',bbox_inches='tight')
